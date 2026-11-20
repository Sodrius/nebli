# Especificação — 07 Tecido muscular (UC02 P1, Histologia; 59 lâminas teóricas + 19 da aula prática). Pipeline v20.
# Morfologia: toda estrutura tem IO do Kenhub (módulo Tecido muscular) ou figura da lâmina; a janela C (Anatomia 13) e a UC01
# (Biologia Celular 10, Fisiologia) já têm cards vivos de bainhas, sarcômero e unidade motora: entram por associação.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar, acervo, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {f"ak{n}": {"Text": "formatação tirada de dentro das lacunas (regra de forma); conteúdo igual"} for n in (1497375563385, 1497374236198, 1497374547981, 1497371847593)}
_MOT_AK = "formatação tirada de dentro da lacuna ou crédito de figura retirado (regras de forma e de imagem); conteúdo igual"
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-hi07-20261119a"
SHORT = "hi07"
LESSON = "2026-uc02-histologia-07-muscular"
DECK = "NEBLI::UC02::P1::Histologia::07 Tecido muscular"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 19/11/2026"
IMGS = ("hi07-placa-motora.png", "hi07-orgao-tendinoso.png", "hi07-pratica-esqueletico.png", "hi07-satelite-me.png", "hi07-satelite.png", "hi07-musculo-tendao.png", "hi07-triade.png", "hi07-fuso.png", "hi07-liso-longitudinal.png")
MEDIA = {n: f"img/{n}" for n in IMGS}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: f'<img src="{n}" style="width:100%;max-width:850px;height:auto"><br>'
BUSCA = ("Caminhos (19/11/2026): seções de recurso do AnKing (busca/secoes e consulta direta às tags FirstAid Musculoskeletal 14_Motoneuron_action_potential (Histology e Muscle_Contraction), 15 fibras, 17 liso, 18 proprioceptores); "
         "palavra-chave em AnKing e Referências Externas, inclusive Kenhub (busca/anking.txt); significado em todos os acervos (busca/semantica.jsonl); NEBLI vivo lido nos decks UC02 Anatomia 13, UC01 Biologia Celular 10 e Fisiologia. ")
EXCLUIDOS = [
 (1792603707178, "IO 'ventre muscular': anatomia macroscópica (janela C)"), (1792603707189, "IO 'gordura perimuscular': não dada na aula"),
 (1792603707192, "IO 'adipócito': estrutura de outra aula"), (1792603707197, "IO 'tecido conjuntivo' genérico na lâmina do liso: sem ganho"),
 (1792603707200, "IO 'plexo mioentérico': tecido nervoso do intestino, outra aula"), (1792603707209, "IO 'arteríola intramuscular': vasos, outra aula"),
 (1792603707211, "IO 'capilares intramusculares': vasos, outra aula"), (1792603707205, "IO 'fascículo de músculo cardíaco': repete fibra cardíaca"),
 (1792603707182, "IO 'miofilamento': repete miofibrila e sarcômero, que entram"),
]
FORA_DO_RECORTE = ["Reflexos e neurônios motores superior e inferior: neurofisiologia (UC07).", "Distrofias e miastenia: clínica.", "Contração do liso intestinal em detalhe (ondas lentas, Cajal): fisiologia da UC08."]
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
    return (f'busquei {t} por palavra-chave no AnKing e nas Referências Externas, inclusive Kenhub (busca/anking.txt), por significado (busca/semantica.jsonl) '
            'e li os decks vivos UC02 Anatomia 13 e UC01 Biologia Celular 10 e Fisiologia: nenhum card curto diz a relação deste item')


CARDS = [
 # ───────── B1 · tipos e nomenclatura ─────────
 S(1794828600701, "verde", "B1", "três tipos de músculo", 2, "V-pilar: esquelético, cardíaco e liso pelos três critérios (Anatomia 13)", ["L2", "F5p1"]),
 au("contracao-tipos-org", ORG("<b>Muscle types</b> by the contraction they make:<br><br>Fast, discontinuous and voluntary: {{c1::skeletal}}<br>Strong, continuous and involuntary: {{c1::cardiac}}<br>Weak, slow and involuntary: {{c1::smooth}}"),
    "V-pilar", "B1", "contração de cada tipo", 5, "lâmina 5 e Junqueira", organizador=True,
    extra="All three use actin, myosin, ATP and calcium, and all come from mesoderm.",
    itens=["L5", "L2", "F42p198", "F22p122"], lacuna=LAC('"skeletal cardiac smooth contraction fast slow voluntary"')),
 au("nomes-sarco-org", ORG("<b>Special names</b> in muscle cells:<br><br>Plasma membrane: {{c1::sarcolemma}}<br>Cytoplasm: {{c1::sarcoplasm}}<br>Smooth endoplasmic reticulum: {{c1::sarcoplasmic reticulum}}"),
    "A-aula", "B1", "nomenclatura", 6, "lâmina 6, Junqueira e mapa mental", organizador=True,
    extra="The mitochondrion is the sarcosome, and the prefix sarco- means flesh.",
    itens=["L6", "F42p198", "F5p1"], lacuna=LAC('"sarcolemma sarcoplasm sarcoplasmic reticulum"')),
 KH("sarcolema", 1792603707190, "A-aula", "B1", "sarcolema", 6, "IO do Kenhub", ["L6"]),
 KH("sarcoplasma", 1792603707191, "R-detalhe", "B1", "sarcoplasma", 6, "IO do Kenhub", ["L6"]),

 # ───────── B2 · bainhas e fibra ─────────
 S(1794828607223, "verde", "B2", "bainhas do esquelético", 7, "V-pilar: epimísio, perimísio e endomísio (Anatomia 13)", ["L7", "F3p7", "F15p3d", "F22p125"]),
 S(1794879331385, "azul", "B2", "músculo a sarcômero", 7, "A-aula: hierarquia do músculo ao sarcômero (Anatomia 13)", ["L7", "F5p1", "F22p123"]),
 au("endomisio-composicao", "The endomysium around each skeletal fiber is the fiber's basal lamina plus a delicate net of {{c1::reticular}} fibers",
    "A-aula", "B2", "composição do endomísio", 7, "lâmina 7, Junqueira e Liao",
    extra="Connective sheaths tie the fibers together so each fiber's pull reaches the tendon.",
    itens=["L7", "F42p199", "F22p125"], lacuna=LAC('"endomysium basal lamina reticular fibers"')),
 au("bainhas-vasos", "Blood vessels and nerves reach the skeletal fibers by running inside the connective {{c1::sheaths}} of the muscle",
    "A-aula", "B2", "vasos pelas bainhas", 8, "lâmina 8 e Junqueira",
    extra="Capillaries form a dense network between the fibers.",
    itens=["L8", "F42p199"], lacuna=LAC('"vessels nerves reach muscle through connective sheaths"')),
 KH("epimisio", 1792603707175, "V-pilar", "B2", "epimísio", 7, "IO do Kenhub", ["L7", "F3p7", "F21p5"]),
 KH("perimisio", 1792603707176, "V-pilar", "B2", "perimísio", 7, "IO do Kenhub", ["L7", "F3p7", "F21p5"]),
 KH("endomisio", 1792603707177, "V-pilar", "B2", "endomísio", 7, "IO do Kenhub", ["L7", "F3p7", "F21p5"]),
 KH("fasciculo", 1792603707179, "A-aula", "B2", "fascículo", 7, "IO do Kenhub", ["L7"]),
 KH("fibra-muscular", 1792603707180, "A-aula", "B2", "fibra muscular", 9, "IO do Kenhub", ["L9", "F21p4"]),
 KH("miofibrila", 1792603707181, "A-aula", "B2", "miofibrila", 9, "IO do Kenhub", ["L9", "L10"]),
 KH("nucleo-miocito", 1792603707193, "V-pilar", "B2", "núcleo periférico do miócito", 9, "IO do Kenhub", ["L9", "F3p3", "F21p5", "L28", "L30"]),
 KH("nucleo-fibroblasto", 1792603707194, "A-aula", "B2", "núcleo de fibroblasto", 9, "IO do Kenhub", ["F3p5"]),

 # ───────── B3 · sarcômero e filamentos ─────────
 au("sarcomero-unidade", "Myofibrils are chains of repeating units, each bounded by two dense transverse discs, the {{c1::sarcomeres}}, which are the basic units of contraction",
    "V-pilar", "B3", "sarcômero", 10, "lâmina 10, Junqueira e Liao",
    extra="Each sarcomere is about 2.5 µm long, and their alignment across myofibrils makes the striations.",
    itens=["L10", "L19", "F42p199", "F22p126"], lacuna=LAC('"sarcomere basic unit between Z discs"')),
 S(1794532781359, "verde", "B3", "banda I e banda A", 19, "V-pilar: só actina na banda I, miosina na A (Biologia Celular 10)", ["L19", "F42p202"]),
 au("zona-h", "The pale center of the A band, where only thick myosin filaments lie and which narrows in contraction, is the {{c1::H zone}} (H = hell, German for bright)",
    "A-aula", "B3", "zona H", 12, "lâmina 12, Junqueira e Liao",
    extra="The M line crosses its middle.",
    itens=["L12", "F42p202", "F22p126"], lacuna=LAC('"H zone only thick filaments M line"')),
 au("alfa-actinina", "At the disc that bounds each sarcomere, {{c1::α-actinin}} anchors the thin actin filaments of neighboring sarcomeres",
    "A-aula", "B3", "disco Z", 12, "lâmina 12",
    extra="The M line holds the thick filaments together with creatine kinase, which refills ATP.",
    itens=["L12", "F42p203"], lacuna=LAC('"alpha-actinin Z disc anchors actin"')),
 au("filamento-fino-org", ORG("<b>Thin filament</b> proteins:<br><br>Double helix of globular units with myosin-binding sites: {{c1::actin}}<br>Long rod lying in the groove and covering those sites: {{c1::tropomyosin}}<br>Three-subunit complex that binds calcium: {{c1::troponin}}"),
    "V-pilar", "B3", "filamento fino", 11, "lâmina 11, Junqueira e Liao", organizador=True,
    extra="Troponin has subunits T (binds tropomyosin), C (binds calcium) and I (covers the active site).",
    itens=["L11", "F42p202", "F42p203", "F22p127"], lacuna=LAC('"thin filament actin tropomyosin troponin"')),
 au("miosina-cabeca", "Myosin molecules pack tail to tail into bipolar thick filaments, and their globular {{c1::heads}}, which split ATP, bind actin",
    "A-aula", "B3", "miosina", 13, "lâmina 13, Junqueira e Liao",
    extra="The heads form the cross-bridges seen by electron microscopy.",
    itens=["L13", "F42p203", "F22p128"], lacuna=LAC('"myosin head ATPase binds actin bipolar filament"')),
 au("titina-nebulina", "A giant protein running from the sarcomere border to its center line keeps the thick filaments centered and springs back after stretch, the {{c1::titin}}",
    "R-detalhe", "B3", "titina e nebulina", 14, "lâmina 14",
    extra="Nebulin runs along each thin filament and sets its length.",
    itens=["L14"], lacuna=LAC('"titin Z disc to M line nebulin thin filament length"')),
 au("calcio-troponina", "At rest tropomyosin covers the myosin sites on actin, and calcium binding to the calcium-binding subunit of {{c1::troponin}} shifts it into the groove, exposing them",
    "V-pilar", "B3", "cálcio na troponina", 15, "lâmina 15, Junqueira, Liao e P3",
    extra="That is why troponin is called the trigger of contraction.",
    itens=["L15", "F42p206", "F22p131", "F15p3b"], lacuna=LAC('"calcium troponin C tropomyosin exposes actin sites"')),
 K(1497375563385, "V-pilar", "B3", "bandas na contração", 16, "H e I encurtam, A não muda", itens=["L16", "F42p209", "F22p129"], fields_override={"Text": 'During <b>muscle contraction</b>:<br><br><div>- The {{c1::H}} and {{c1::I}}<b> bands</b>, and distance between Z bands, are shortened</div><div>- The {{c2::A}}<b> band</b> remains the same length</div>'}),
 S(1794532781834, "verde", "B3", "filamentos deslizam", 16, "V-pilar: o sarcômero encurta e os filamentos mantêm o comprimento (Biologia Celular 10)", ["L16", "F22p130", "F42p206"]),
 KH("sarcomero", 1792603707183, "V-pilar", "B3", "sarcômero", 10, "IO do Kenhub", ["L10", "L19"]),
 KH("linha-z", 1792603707184, "A-aula", "B3", "linha Z", 12, "IO do Kenhub", ["L12"]),
 KH("banda-i", 1792603707185, "A-aula", "B3", "banda I", 19, "IO do Kenhub", ["L19"]),
 KH("banda-a", 1792603707186, "A-aula", "B3", "banda A", 19, "IO do Kenhub", ["L19"]),
 KH("zona-h", 1792603707187, "A-aula", "B3", "zona H", 12, "IO do Kenhub", ["L12"]),
 KH("linha-m", 1792603707188, "A-aula", "B3", "linha M", 12, "IO do Kenhub", ["L12"]),
 KH("estrias", 1792603707195, "A-aula", "B3", "estrias", 19, "IO do Kenhub", ["L19", "F3p3", "F21p5", "L29", "L31"]),

 # ───────── B4 · túbulos T, tríade, acoplamento, unidade motora ─────────
 au("triade", FIG("hi07-triade.png") + "One transverse (T) tubule flanked by two terminal cisternae of the sarcoplasmic reticulum, at each A-I junction of skeletal muscle, forms a {{c1::triad}}",
    "V-pilar", "B4", "tríade", 18, "lâminas 18 e 23, Junqueira, Liao e P3 (túbulos T conduzem o potencial)",
    extra="T tubules are invaginations of the sarcolemma that carry the impulse deep into the fiber, so all myofibrils contract together.",
    itens=["L18", "L23", "F42p206", "F22p132", "F15p3e"], lacuna=LAC('"triad T tubule two terminal cisternae A-I junction"')),
 au("placa-motora", FIG("hi07-placa-motora.png") + "Where a motor axon terminal full of vesicles sits on a fiber whose sarcolemma forms <b>deep folds</b>, the junction is the motor {{c1::end plate}}",
    "A-aula", "B4", "placa motora", 25, "lâminas 25 e 26 e Junqueira",
    extra="VS marks synaptic vesicles, PJ junctional folds, FS the cleft, M mitochondria and Sa sarcoplasm<br>Acetylcholine released here depolarizes the sarcolemma",
    itens=["L26", "F42p209", "F22p133"], lacuna=LAC('"motor end plate junctional folds electron micrograph"')),
 au("rigor-mortis", "Myosin lets go of actin only when a new <b>ATP</b> (adenosine triphosphate) binds its head, so after death, with no ATP, the bridges stay locked and the muscle stiffens in {{c1::rigor mortis}}",
    "A-aula", "B3", "ATP solta a miosina", 16, "Junqueira e Liao",
    extra="Each contraction is thousands of cycles of binding, pulling and ATP-driven release.",
    itens=["F42p209", "F22p129"], lacuna=LAC('"ATP releases myosin rigor mortis"')),
 au("cicr", "In cardiac muscle, a small entry of calcium from outside opens the <b>ryanodine receptors</b> of the reticulum and triggers a large release, called {{c1::calcium-induced}} calcium release",
    "A-aula", "B6", "cálcio que induz cálcio", 46, "mapa mental (o que mais cai) e lâmina 46 (retículo menos extenso, díades)",
    extra="Skeletal muscle needs no calcium entry, its T-tubule sensor opens the ryanodine receptor directly<br>The sparse cardiac reticulum and the dyads fit this design",
    itens=["F5p1", "L46"], lacuna=LAC('"calcium-induced calcium release cardiac"')),
 au("regeneracao-org", ORG("<b>Regeneration</b> of each muscle type:<br><br>Skeletal: partial, from {{c1::satellite}} cells<br>Cardiac: does not regenerate, the injury heals as a {{c1::scar}}<br>Smooth: regenerates well, since its cells can still {{c1::divide}}"),
    "V-pilar", "B5", "regeneração dos três tipos", 34, "lâmina 34, mapa mental e Junqueira",
    extra="That is why a myocardial infarct leaves fibrous tissue.",
    itens=["L34", "F5p1", "F42p198"], lacuna=LAC('"muscle regeneration skeletal cardiac smooth"')),
 au("miostatina", "The protein that acts as a <b>brake on muscle growth</b>, whose absence leads to muscle hypertrophy, is {{c1::myostatin}}",
    "R-detalhe", "B1", "miostatina", 4, "Liao e lâmina 4",
    extra="During development, myoblasts under myostatin control fuse into myotubes.",
    itens=["F22p121"], lacuna=LAC('"myostatin brake hypertrophy"')),
 au("distrofina", "The protein that links actin filaments to the sarcolemma, missing or defective in <b>Duchenne</b> muscular dystrophy, is {{c1::dystrophin}}",
    "R-detalhe", "B3", "distrofina", 23, "Junqueira",
    extra="Without that anchor the fibers are damaged by each contraction.",
    itens=["F42p201"], lacuna=LAC('"dystrophin links actin to sarcolemma Duchenne"')),
 au("hexagono", "In cross section where thick and thin filaments overlap, each thick filament is surrounded by {{c1::six}} thin filaments, forming a <b>hexagon</b>",
    "R-detalhe", "B3", "arranjo hexagonal", 19, "Junqueira",
    extra="The thin filaments reach the A band from the discs at each end of the sarcomere.",
    itens=["F42p202"], lacuna=LAC('"thick filament six thin filaments hexagon"')),
 au("anisotropica", "Under polarized light the dark band of a sarcomere is {{c1::anisotropic}}, which is why it is called the <b>A band</b>",
    "R-detalhe", "B3", "banda A anisotrópica", 19, "Junqueira",
    extra="The light band is isotropic, the I band.",
    itens=["F42p199"], lacuna=LAC('"A band anisotropic I band isotropic"')),
 au("liso-lamina-basal", "A delicate net of {{c1::reticular fibers}} and a surrounding basal lamina tie smooth muscle cells together and <b>transmit tension</b> between them",
    "A-aula", "B7", "liso unido por fibras reticulares", 52, "lâmina 52 e Junqueira",
    extra="So the pull of a few cells becomes the contraction of the whole muscle.",
    itens=["L52", "F42p213"], lacuna=LAC('"smooth muscle basal lamina reticular fibers transmit tension"')),
 K(1497374236198, "A-aula", "B4", "potencial desce pelo túbulo T", 26, "acoplamento", itens=["L26", "L18"], fields_override={"Text": 'In <b>muscle contraction</b>, after the muscle cell is <u>depolarized</u>, the action potential travels down the {{c1::T-tubule}} and to the {{c2::dihydropyridine}}<u> Ca<sup>2+</sup> receptor</u>'}),
 K(1497371909985, "A-aula", "B4", "acetilcolina na placa motora", 26, "acoplamento", itens=["L26"]),
 K(1497374547981, "V-pilar", "B4", "cálcio na troponina C", 26, "acoplamento", itens=["L26", "L15"], fields_override={"Text": 'After the {{c1::ryanodine}} receptor is opened, the <u>Ca<sup style="">2+</sup></u> that is <u>released</u> binds to {{c2::troponin C}}. This induces a <u>conformational change</u> that moves {{c3::tropomyosin}} out of the myosin-binding groove on {{c4::actin}} filaments, allowing {{c5::actin-myosin}} binding'}),
 K(1497371660910, "A-aula", "B4", "túbulos T coordenam a contração", 18, "contração uniforme da fibra", itens=["L18"]),
 K(1497371847593, "A-aula", "B4", "díade no cardíaco", 46, "1 túbulo T + 1 cisterna", itens=["L46"], fields_override={"Text": 'A(n) {{c1::dyad}} is a structure found in {{c2::cardiac}} muscle which contains <b>1</b> {{c3::T-tubule}} with <b>1</b> {{c3::terminal cisterna}}'}),
 au("sincicio", "A skeletal muscle fiber holds many nuclei at its edge because it forms in the embryo by {{c1::fusion}} of many myoblasts",
    "V-pilar", "B4", "fibra multinucleada", 23, "lâmina 23, Junqueira, Liao e mapa mental",
    extra="Myofibrils and mitochondria fill about 80% of the fiber and push the nuclei to the periphery.",
    itens=["L23", "F42p198", "F22p123", "F5p1", "F22p121"], lacuna=LAC('"skeletal fiber syncytium fusion myoblasts multinucleated"')),
 S(1794532770361, "azul", "B3", "desmina no músculo", 23, "A-aula: filamento intermediário desmina liga as miofibrilas (Biologia Celular 10)", ["F42p201"]),
 S(1794562442813, "azul", "B4", "esquelético multinucleado", 23, "A-aula: esquelético é multinucleado (Biologia Celular 10)", ["L23"]),
 au("acoplamento-org", ORG("From <b>nerve impulse</b> to contraction, in order:<br><br>Acetylcholine at the motor end plate depolarizes the {{c1::sarcolemma}}<br>The action potential runs down the {{c1::transverse tubules}} to the triads<br>The sarcoplasmic reticulum releases calcium, which binds {{c1::troponin}}"),
    "V-pilar", "B4", "acoplamento excitação-contração", 26, "lâmina 26, Junqueira e P3", organizador=True,
    extra="Calcium leaves the reticulum passively and is pumped back with energy for relaxation.",
    itens=["L26", "F42p204", "F42p209", "F42p210", "F15p3e"], lacuna=LAC('"excitation contraction coupling acetylcholine T tubule calcium troponin"')),
 au("placa-lamina-basal", "At the motor end plate the synaptic cleft between nerve terminal and fiber still contains {{c1::basal lamina}}, where cholinesterase breaks down acetylcholine",
    "V-prova", "B4", "fenda com lâmina basal", 26, "falsa da P3 (fenda sem lâmina basal) e Junqueira",
    extra="The sarcolemma there forms junctional folds full of acetylcholine receptors.",
    itens=["F15p3c", "F42p209", "F42p210", "F22p133"], lacuna=LAC('"neuromuscular junction cleft basal lamina cholinesterase"')),
 S(1794879374731, "azul", "B4", "unidade motora", 27, "A-aula: neurônio motor e suas fibras (Anatomia 13)", ["L27"]),
 au("unidade-motora-fino", "Eye muscles make very precise movements because each motor neuron supplies few fibers, so their motor {{c1::units}} are small",
    "A-aula", "B4", "controle fino", 27, "lâmina 27 e Junqueira",
    extra="A fiber contracts fully or not at all, so force is graded by how many units fire.",
    itens=["L27", "F42p210"], lacuna=LAC('"small motor units fine control eye muscles"')),

 # ───────── B5 · reconhecimento, proprioceptores, regeneração ─────────
 au("reconhecer-esqueletico", "Large acidophilic fibers with cross striations and many flattened nuclei at their periphery mark {{c1::skeletal}} muscle in hematoxylin and eosin",
    "V-prova", "B5", "reconhecer esquelético", 28, "prática p. 3, lâminas 28–31 e P3",
    extra="In cross section the fibers look polygonal with nuclei at the edge.",
    itens=["F3p3", "L28", "L29", "L30", "L31", "F21p4"], lacuna=LAC('"recognize skeletal muscle peripheral nuclei striations"')),
 au("fuso", FIG("hi07-fuso.png") + "This capsule of connective tissue enclosing a few thin, modified fibers among ordinary skeletal fibers is a muscle {{c1::spindle}}, which senses stretch",
    "V-pilar", "B5", "fuso neuromuscular", 32, "lâmina 32, prática p. 8, Junqueira e Liao",
    extra="The fibers inside are intrafusal, and its sensory nerves report changes in muscle length to the spinal cord.",
    itens=["L32", "F3p8", "F42p210", "F22p135"], lacuna=LAC('"muscle spindle capsule intrafusal fibers stretch"')),
 au("orgao-tendinoso", "Encapsulated collagen bundles near the muscle insertion, entered by sensory nerve fibers, form the Golgi {{c1::tendon}} organ, which senses tension",
    "A-aula", "B5", "órgão tendinoso de Golgi", 33, "lâmina 33, Junqueira e Liao",
    extra="The spindle reports length, the tendon organ reports force.",
    itens=["L33", "F42p211", "F22p135"], lacuna=LAC('"Golgi tendon organ tension"')),
 S(1794828610676, "azul", "B5", "órgão tendinoso e tensão", 33, "A-aula: Golgi tendon organ monitora a tensão (Anatomia 13)", ["L33"]),
 au("satelite", FIG("hi07-satelite-me.png") + "The flat cells lying between a skeletal fiber's sarcolemma and its basal lamina, which divide and fuse with damaged fibers, are {{c1::satellite}} cells",
    "V-pilar", "B5", "célula satélite", 34, "lâminas 23, 34 e 35, Liao e mapa mental",
    extra="Skeletal fibers cannot divide, so regeneration is only partial.",
    itens=["L34", "L35", "L23", "F22p136", "F5p1", "F22p124"], lacuna=LAC('"satellite cells regeneration skeletal muscle"')),
 au("satelite-lm", FIG("hi07-satelite.png") + "In this longitudinal skeletal muscle, the black arrow points to a small dense nucleus pressed against a fiber, a {{c1::satellite}} cell, unlike the fiber nuclei marked in yellow",
    "A-aula", "B5", "reconhecer célula satélite", 34, "prática p. 4",
    extra="Fibroblast nuclei instead lie in the endomysium between fibers.",
    itens=["F3p4", "F3p5"], lacuna=LAC('"satellite cell nucleus light microscopy"')),
 au("hipertrofia", "Exercise enlarges skeletal muscle by adding myofibrils to existing fibers, which is {{c1::hypertrophy}}, because these fibers do not divide",
    "V-pilar", "B5", "hipertrofia sem mitose", 36, "lâmina 36, Junqueira e Liao",
    extra="Fiber diameter also varies with sex, age and nutrition<br>Smooth muscle, unlike skeletal and cardiac, can also grow by hyperplasia",
    itens=["L36", "F42p198", "F22p136"], lacuna=LAC('"skeletal muscle hypertrophy no mitosis exercise"')),
 au("rabdomiolise", "Rapid breakdown of skeletal muscle, called rhabdomyolysis, releases {{c1::myoglobin}} into the blood, which harms the kidneys",
    "R-detalhe", "B5", "rabdomiólise", 38, "lâmina 38",
    extra="Creatine kinase from the fibers also rises in the blood.",
    itens=["L38"], lacuna=LAC('"rhabdomyolysis myoglobin kidney creatine kinase"')),
 au("musculo-tendao", FIG("hi07-musculo-tendao.png") + "Where muscle meets tendon, collagen fibers of the tendon insert into deep {{c1::folds}} of the sarcolemma, so the pull passes without tearing",
    "A-aula", "B5", "junção músculo-tendão", 40, "lâmina 40, Junqueira e Liao",
    extra="Here the tendon collagen is pink and the muscle fibers are yellowish.",
    itens=["L40", "F42p199", "F22p137"], lacuna=LAC('"myotendinous junction sarcolemma folds collagen"')),
 K(1497375956453, "A-aula", "B5", "tipo I lenta", 36, "fibras lentas", itens=["F42p211", "F22p134"]),
 K(1497376040736, "A-aula", "B5", "lenta oxidativa", 36, "mais mitocôndrias", itens=["F42p211", "F22p134"]),
 K(1497375984494, "A-aula", "B5", "fibra lenta vermelha", 36, "mioglobina", itens=["F42p211", "F22p134"]),
 K(1497376022921, "A-aula", "B5", "fibra rápida branca", 36, "pouca mioglobina", itens=["F42p211", "F22p134"]),

 # ───────── B6 · cardíaco ─────────
 S(1794828601700, "verde", "B6", "discos intercalares", 42, "V-pilar: cardiócitos unidos por discos intercalares (Anatomia 13)", ["L42"]),
 au("disco-intercalar-org", ORG("<b>Intercalated disc</b> junctions by job:<br><br>Anchor the actin of the last sarcomeres: {{c1::adherens}} junctions<br>Hold the cells together against pulling: {{c1::desmosomes}}<br>Let ions pass so cells beat as one: {{c1::gap}} junctions"),
    "V-pilar", "B6", "junções do disco", 42, "lâminas 42–45, Junqueira e Liao", organizador=True,
    extra="Adherens and desmosomes lie in the transverse part, gap junctions in the lateral part where pull is weak.",
    itens=["L42", "L45", "F42p215", "F22p138"], lacuna=LAC('"intercalated disc adherens desmosome gap junction"')),
 au("cardiaco-nucleo", "Cardiac cells are branched, with one or two {{c1::central}} nuclei, unlike skeletal fibers",
    "V-prova", "B6", "núcleo central do cardiócito", 44, "lâminas 44 e 46, prática p. 12, P3 e Liao",
    extra="Cardiac fibers are shorter and their striations are like those of skeletal muscle.",
    itens=["L44", "L46", "F3p12", "F15p3a", "F22p139", "F42p211"], lacuna=LAC('"cardiac muscle central nuclei branched"')),
 au("cardiaco-mitocondrias", "Mitochondria fill about 40% of a cardiac cell, against about 2% in skeletal muscle, reflecting the heart's continuous {{c1::aerobic}} metabolism",
    "A-aula", "B6", "mitocôndrias no cardíaco", 46, "lâmina 46 e Junqueira",
    extra="The heart burns mostly fatty acids stored in lipid droplets.",
    itens=["L46", "L44", "F42p213"], lacuna=LAC('"cardiac mitochondria 40 percent aerobic"')),
 au("cardiaco-tubulo-t", "Cardiac transverse (T) tubules are larger and lie at the discs bounding the sarcomeres, pairing with a single cisterna of the sparse sarcoplasmic reticulum to form {{c1::dyads}}",
    "A-aula", "B6", "túbulos T e díades", 46, "lâmina 46, Junqueira e Liao",
    extra="Skeletal muscle has two triads per sarcomere at the A-I junctions.",
    itens=["L46", "F42p213", "F22p138"], lacuna=LAC('"cardiac T tubules Z disc dyads"')),
 au("natriuretico", "Atrial cardiac cells hold granules of a hormone that makes the kidney excrete sodium and water and lowers blood pressure, the {{c1::natriuretic}} peptide",
    "R-detalhe", "B6", "hormônio natriurético", 46, "lâmina 46 e Junqueira",
    extra="Its action opposes that of aldosterone.",
    itens=["L46", "F42p213"], lacuna=LAC('"atrial natriuretic peptide granules"')),
 au("purkinje", "In the heart, large pale cells packed with glycogen and few myofibrils, specialized to conduct the impulse quickly, are {{c1::Purkinje}} fibers",
    "A-aula", "B6", "fibras de Purkinje", 49, "lâmina 49, prática p. 15 e Liao",
    extra="They are modified cardiac muscle cells, not neurons.",
    itens=["L49", "F3p15", "F22p140"], lacuna=LAC('"Purkinje fibers conduction pale cells"')),
 KH("cardiomiocito-ramificado", 1792603707203, "V-pilar", "B6", "cardiomiócito ramificado", 47, "IO do Kenhub", ["L47", "F21p5"]),
 KH("discos-intercalares", 1792603707208, "V-pilar", "B6", "discos intercalares", 47, "IO do Kenhub", ["L47", "F3p13", "F3p14", "F21p5"]),
 KH("purkinje", 1792603707204, "A-aula", "B6", "fibras de Purkinje", 49, "IO do Kenhub", ["L49", "F3p15"]),
 KH("nucleos-cardiomiocitos", 1792603707210, "V-pilar", "B6", "núcleos centrais", 48, "IO do Kenhub", ["L48", "F3p12"]),
 KH("fibra-cardiaca", 1792603707206, "A-aula", "B6", "fibra muscular cardíaca", 48, "IO do Kenhub", ["L48"]),
 KH("cardiomiocito", 1792603707207, "A-aula", "B6", "cardiomiócito", 44, "IO do Kenhub", ["L44"]),

 # ───────── B7 · liso ─────────
 S(1794828601951, "verde", "B7", "célula lisa", 51, "V-pilar: fusiforme, núcleo central, contração lenta (Anatomia 13)", ["L51"]),
 au("liso-calmodulina", "Smooth muscle has no troponin, so incoming calcium binds {{c1::calmodulin}}, which activates myosin light-chain kinase and starts contraction",
    "V-prova", "B7", "calmodulina no liso", 52, "lâmina 52, Junqueira, mapa mental e falsa da P3 (liso não usa troponina)",
    extra="Here the calcium comes mainly from outside the cell, through membrane channels.",
    itens=["L52", "F15p3b", "F42p216", "F5p1"], lacuna=LAC('"smooth muscle calmodulin no troponin"')),
 K(1497378477763, "A-aula", "B7", "MLCK", 52, "quinase da cadeia leve da miosina", itens=["L52"]),
 au("caveolas", "Smooth muscle cells lack transverse tubules, and the many membrane pits called {{c1::caveolae}} take their place in bringing calcium in",
    "A-aula", "B7", "cavéolas", 52, "lâmina 52 e Junqueira",
    extra="Gap junctions between neighboring cells pass the stimulus along.",
    itens=["L52", "F42p213"], lacuna=LAC('"smooth muscle caveolae T tubules calcium"')),
 au("corpos-densos", "In smooth muscle, actin and myosin II attach through desmin and vimentin to {{c1::dense}} bodies rich in α-actinin, which play the role of the discs bounding sarcomeres",
    "V-pilar", "B7", "corpos densos", 53, "lâmina 53, Junqueira e Liao",
    extra="With no sarcomeres there are no striations, and the cell shortens as a whole.",
    itens=["L53", "F42p217", "F22p141"], lacuna=LAC('"smooth muscle dense bodies alpha-actinin Z disc"')),
 au("liso-saca-rolhas", FIG("hi07-liso-longitudinal.png") + "Spindle cells with one central nucleus and no striations, the nucleus wavy like a {{c1::corkscrew}} when the cell contracts, mark smooth muscle",
    "V-prova", "B7", "reconhecer liso", 54, "lâmina 54, prática p. 17 e Liao",
    extra="In cross section the cells look small and polygonal, many cut without their nucleus.",
    itens=["L54", "L55", "F3p17", "F21p6", "F22p141"], lacuna=LAC('"smooth muscle corkscrew nucleus contracted"')),
 au("liso-sintese", "Besides contracting, smooth muscle cells can make type {{c1::III}} collagen, elastic fibers and proteoglycans",
    "R-detalhe", "B7", "liso sintetiza matriz", 53, "Junqueira",
    extra="In vessel walls they build the reticular and elastic fibers of the media.",
    itens=["F42p217"], lacuna=LAC('"smooth muscle synthesizes collagen III elastin"')),
 S(1791023270891, "azul", "B7", "liso sem troponina", 52, "A-aula: liso não tem troponina (UC08)", ["L52", "F15p3b"]),
 S(1791023270450, "azul", "B7", "junções comunicantes no liso", 52, "A-aula: excitação passa por junções comunicantes (UC08)", ["L52"]),
 KH("celula-lisa", 1792603707199, "V-pilar", "B7", "célula muscular lisa", 51, "IO do Kenhub", ["L51", "L55", "F3p17", "F21p6"]),
 KH("nucleo-liso", 1792603707196, "A-aula", "B7", "núcleo da célula lisa", 51, "IO do Kenhub", ["L51", "F3p17"]),
 KH("musculo-circular", 1792603707198, "A-aula", "B7", "camada circular", 55, "IO do Kenhub", ["F3p19"]),
 KH("musculo-longitudinal", 1792603707201, "A-aula", "B7", "camada longitudinal", 55, "IO do Kenhub", ["F3p19"]),
 KH("fasciculo-liso", 1792603707202, "R-detalhe", "B7", "fascículo de músculo liso", 55, "IO do Kenhub", ["L55"]),
 au("pratica-org", ORG("<b>Recognizing muscle</b> in hematoxylin and eosin:<br><br>Striations, many nuclei at the edge of large fibers: {{c1::skeletal}}<br>Striations, one or two central nuclei, intercalated discs: {{c1::cardiac}}<br>No striations, spindle cells with one central nucleus: {{c1::smooth}}"),
    "V-pilar", "B8", "reconhecer os três", 59, "lâmina 59, prática e laminário", organizador=True,
    extra="Cardiac fibers also branch and look irregular in cross section.",
    itens=["L59", "F3p12", "F3p17", "F21p4", "F21p5", "F21p6"], lacuna=LAC('"recognize skeletal cardiac smooth muscle histology"')),
]

BOLD = {"endomisio-composicao": "basal lamina", "bainhas-vasos": "nerves", "sarcomero-unidade": "dense transverse discs", "zona-h": "only thick", "alfa-actinina": "bounds each sarcomere",
        "miosina-cabeca": "split ATP", "titina-nebulina": "giant protein", "calcio-troponina": "At rest", "sincicio": "many nuclei", "placa-lamina-basal": "synaptic cleft",
        "unidade-motora-fino": "very precise", "reconhecer-esqueletico": "many flattened nuclei", "fuso": "capsule", "orgao-tendinoso": "senses tension",
        "satelite": "between", "satelite-lm": "black arrow", "hipertrofia": "do not divide", "rabdomiolise": "Rapid breakdown", "musculo-tendao": "collagen fibers",
        "cardiaco-nucleo": "branched", "cardiaco-mitocondrias": "40%", "cardiaco-tubulo-t": "larger", "natriuretico": "excrete sodium", "purkinje": "conduct the impulse",
        "liso-calmodulina": "no troponin", "caveolas": "lack transverse tubules", "corpos-densos": "role of the discs", "liso-saca-rolhas": "no striations", "liso-sintese": "Besides contracting",
        "triade": "A-I junction"}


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
            _c["motivo"] += " (cobrado na prova ou na aula prática)"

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
DUPLICACAO = {"liso-lamina-basal": "ganho: na placa motora a lâmina basal fica na fenda; aqui ela une as células lisas e transmite a tensão", "calcio-troponina": "ganho: o AnKing cobra a sequência do receptor de rianodina; este cobra que a tropomiosina cobre o sítio em repouso e o cálcio a desloca", "satelite-lm": "ganho: o outro card mostra a eletromicrografia e a função; este reconhece a célula satélite ao microscópio de luz, como na aula prática", "pratica-org": "ganho: o outro organizador cobra o tipo de contração; este cobra o reconhecimento na lâmina (aula prática)"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "hi07-satelite-me.png": "lâmina 35: eletromicrografia de célula satélite entre a lâmina basal e a fibra, recortada sem a legenda do livro",
 "hi07-satelite.png": "aula prática p. 4: esquelético longitudinal com seta preta na célula satélite e setas amarelas em núcleos das fibras, recortado sem o texto e sem a miniatura",
 "hi07-musculo-tendao.png": "lâmina 40: junção músculo-tendão com colágeno do tendão (rosa) inserido nas fibras musculares (amareladas), recortada sem o título",
 "hi07-triade.png": "lâmina 18: esquema da fibra com túbulo T entre duas cisternas na junção A-I, rótulos de bandas e túbulo, recortado sem o texto da tríade",
 "hi07-fuso.png": "aula prática p. 8: fuso muscular com cápsula e fibras intrafusais entre fibras esqueléticas, sem os rótulos e com as linhas de chamada apagadas",
 "hi07-liso-longitudinal.png": "aula prática p. 17: liso em corte longitudinal, fibra relaxada (esquerda) e contraída com núcleo em saca-rolhas (direita), recortado sem o texto",
}
REVISAO = {}
ESCOPO = {"objetivo": "Três tecidos musculares: esquelético (bainhas, fibra, sarcômero e filamentos, túbulos T e tríade, acoplamento, unidade motora, proprioceptores, satélites), cardíaco (núcleo central, disco intercalar, díades, Purkinje) e liso (corpos densos, cavéolas, calmodulina) e como reconhecer cada um.",
          "centrais": [["esquelético", "sarcomero-unidade", "filamento-fino-org", "triade", "acoplamento-org"], ["cardíaco", "disco-intercalar-org", "cardiaco-nucleo"], ["liso", "liso-calmodulina", "corpos-densos"]],
          "exemplos": ["rabdomiólise", "músculos do olho"], "outras_aulas": ["anatomia dos músculos (janela C)", "fisiologia muscular (UC01 e UC08)", "vasos (aula de circulatório)"]}
ESCOPO["centrais"].append(["núcleo verde: características e reconhecimento cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
