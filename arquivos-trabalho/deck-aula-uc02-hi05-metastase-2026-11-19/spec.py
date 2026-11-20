# Especificação — 05 Interação epitélio-conjuntivo: metástase (UC02 P1, Histologia; aula sem lâminas, resumo da fala em 6 páginas). Pipeline v20.
# A UC03 já tem o deck "75 Biologia e crescimento dos tumores" com boa parte do tema: o que ele cobre entra por associação (cópia viva),
# e o autoral só cobre o que a aula ensina e nenhum card vivo diz (MMP do estroma, EMT e MET, β-catenina, nicho pré-metastático, plaquetas).
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, acervo

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
_MOT_AK = "formatação tirada de dentro da lacuna ou crédito de figura retirado (regras de forma e de imagem); conteúdo igual"
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-hi05-20261119a"
SHORT = "hi05"
LESSON = "2026-uc02-histologia-05-metastase"
DECK = "NEBLI::UC02::P1::Histologia::05 Interação epitélio-conjuntivo e metástase"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 19/11/2026"
IMGS = ("hi05-tumor-epitelial.png",)
MEDIA = {n: f"img/{n}" for n in IMGS}
FIG = lambda n: f'<img src="{n}" style="width:100%;max-width:850px;height:auto"><br>'
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
BUSCA = ("Caminhos (19/11/2026): seções de recurso do AnKing (busca/secoes: FirstAid 04_Pathology::03_Neoplasia, progressão, nomenclatura, hallmarks, disseminação); "
         "palavra-chave em AnKing e Referências Externas (busca/anking.txt); NEBLI vivo lido inteiro no deck UC03 75 Biologia e crescimento dos tumores e nas aulas 01 e 02 de histologia. "
         "significado em todos os acervos, inclusive NEBLI-vivo (busca/semantica.jsonl, 14 consultas). ")
EXCLUIDOS = []
FORA_DO_RECORTE = ["Estadiamento TNM, rastreamento e conduta: clínica (UC03 75).", "Graduação de displasia e nomenclatura de tumores por órgão: patologia da UC03.",
                   "Microbiota tumoral e fronteiras de pesquisa: perspectivas sem fato fixo na aula."]
L = LESSON


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    c = acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
    if not c.get("itens"):
        c["itens"] = list(kw.get("itens", []))
    return c


def S(nid, cor, bloco, alvo, slide, motivo, itens):
    return sh(nid, cor, bloco, alvo, slide, motivo + "; cópia NEBLI viva de outra aula, entra por associação", itens=list(itens))


def LAC(t):
    return (f'busquei {t} por palavra-chave no AnKing e nas Referências Externas (busca/anking.txt), por significado em todos os acervos (busca/semantica.jsonl) e li o deck vivo UC03 75 Biologia e crescimento dos tumores '
            'e as aulas 01 e 02 de histologia: nenhum card curto diz a relação deste item')


CARDS = [
 # ───────── B1 · resposta adaptativa, hiperplasia e neoplasia (p. 1) ─────────
 au("neoplasia-autonoma", "Hyperplasia regresses when its trigger ends, but a <b>neoplasm</b> keeps growing {{c1::autonomously}}, because mutations freed it from growth control",
    "V-pilar", "B1", "critério da neoplasia", 1, "critério que a fala enfatiza e que separa neoplasia de hiperplasia e reparo",
    extra="Wound repair also has a start and an end signal, often ending in fibrosis<br>Genetic and epigenetic changes rewire the brakes and accelerators of the cell cycle and of apoptosis",
    itens=["L1b", "L1c", "L1d", "L1e", "L1f", "F38p81"], lacuna=LAC('"neoplasia persists after stimulus removed autonomous"')),
 S(1794420110608, "azul", "B1", "tumor, neoplasia e câncer", 1, "A-aula: termos tumor, neoplasia (autônoma) e câncer", ["L1d", "F38p81"]),
 K(1496110201793, "A-aula", "B1", "neoplasia × hiperplasia e reparo", 1, "três características da neoplasia", itens=["L1c", "L1e", "L1f"]),
 K(1496110605566, "A-aula", "B1", "monoclonal × policlonal", 1, "hiperplasia × neoplasia", itens=["L1f"]),
 S(1792240568918, "azul", "B1", "hiperplasia", 1, "A-aula: hiperplasia é aumento do número de células", ["L1f", "L1b"]),

 # ───────── B2 · benigna × maligna, metástase, carcinoma e membrana basal (p. 2) ─────────
 S(1794420118303, "azul", "B2", "benigno × maligno", 2, "A-aula: o que separa benigno de maligno (invasão e metástase)", ["L2a"]),
 K(1518402560522, "V-pilar", "B2", "invasão da membrana basal", 2, "benigno não invade, maligno invade", itens=["L2a", "L2e"]),
 S(1794420133328, "azul", "B2", "invasão como sinal de malignidade", 2, "A-aula: invasão local, marco de malignidade", ["L2a", "L2e"]),
 au("metastase-nome", "From the Greek meta, beyond, and stasis, settling, metastasis names tumor cells that settle far away from the {{c1::primary tumor}}",
    "R-detalhe", "B2", "etimologia de metástase", 2, "etimologia dada na fala",
    extra="The implant is discontinuous with the primary, unlike invasion of a neighboring organ.",
    itens=["L2b"], lacuna=LAC('"metastasis etymology meta stasis"')),
 S(1794420135880, "azul", "B2", "metástase descontínua", 2, "A-aula: metástase é implante à distância, separado do primário", ["L2b"]),
 au("leucemia-sistemica", "A carcinoma must cross its basement membrane and enter a vessel to spread, whereas a {{c1::leukemia}} starts in marrow and blood and is systemic from the outset",
    "R-detalhe", "B2", "leucemia e metástase", 2, "observação da fala: nas leucemias o raciocínio de metástase é diferente",
    extra="Leukemic cells already circulate, so they need no invasion or intravasation<br>Many solid cancers are also treated as systemic before metastases are seen",
    itens=["L2c"], lacuna=LAC('"leukemia systemic metastasis concept"')),
 S(1794896556388, "verde", "B2", "epitélio com pouca matriz", 2, "V-pilar: epitélio de células justapostas e pouca matriz, oposto ao conjuntivo (aula 01)", ["L2d"]),
 S(1794896556639, "azul", "B2", "vasos no conjuntivo", 2, "A-aula: epitélio sem vasos, nutrido pelos capilares do conjuntivo abaixo da membrana basal (aula 01)", ["L2d"]),
 S(1794896555557, "azul", "B2", "membrana basal na imagem", 2, "A-aula: IO do Kenhub da membrana basal entre epitélio e conjuntivo (aula 01)", ["L2d", "F38p87"]),
 au("carcinoma-invasao", "A carcinoma becomes invasive when its cells lose their orderly arrangement and cross the {{c1::basement membrane}} into the connective tissue, where the vessels run",
    "V-pilar", "B2", "invasão do carcinoma", 2, "exemplo do cólon na fala e questão da P2 sobre invasão local",
    extra="Above it, the cells are contained and cannot reach blood or lymphatic vessels<br>Below it, they meet the vessels and can metastasize",
    itens=["L2e", "L2d", "L4e", "F38p87"], lacuna=LAC('"carcinoma crosses basement membrane invades connective tissue vessels"')),
 S(1795115396793, "azul", "B2", "passos da invasão local", 2, "A-aula: organizador da invasão local (perda de E-caderina, proteólise, adesão, migração)", ["L2e", "L5a"]),
 au("id-tumor-maligno", FIG("hi05-tumor-epitelial.png") + "This hematoxylin and eosin section of a malignant epithelial tumor shows {{c1::many mitoses}} and nuclei of very different {{c1::size and shape}}",
    "A-aula", "B2", "reconhecer tumor maligno epitelial", 2, "figura 3.22 do Junqueira (epitelioma), única figura de tumor nas fontes da aula",
    extra="Junqueira's epithelioma, a malignant tumor of epithelial origin<br>Benign tumors show few mitoses and uniform nuclei",
    itens=["F38p81", "L2a"], lacuna=LAC('"malignant tumor histology mitoses pleomorphism image"')),
 K(1496164875478, "A-aula", "B2", "mitoses no maligno", 2, "atividade mitótica (figura do Junqueira)", itens=["F38p81"]),
 K(1496164677268, "A-aula", "B2", "núcleos pleomórficos", 2, "pleomorfismo nuclear (figura do Junqueira)", itens=["F38p81"]),
 K(1496164741405, "A-aula", "B2", "relação núcleo-citoplasma", 2, "núcleos grandes na figura do Junqueira", itens=["F38p81"]),
 K(1496164634302, "A-aula", "B2", "crescimento desorganizado", 2, "perda da organização citada na fala", itens=["L2e"]),
 K(1496164062309, "A-aula", "B2", "polaridade do epitélio normal", 2, "a organização que o carcinoma perde", itens=["L2e", "L2d"]),
 K(1496164365674, "A-aula", "B2", "diferenciação", 2, "benigno diferenciado, maligno pouco diferenciado (Junqueira: carcinomas diferenciados lembram a célula de origem)", itens=["F38p106"]),
 S(1792150761309, "azul", "B2", "hematoxilina e eosina", 2, "A-aula: hematoxilina cora o núcleo, eosina o citoplasma", ["L2f"]),
 K(1517720363511, "A-aula", "B2", "carcinoma × sarcoma", 2, "nomenclatura do Junqueira", itens=["F38p106"]),
 K(1496110867291, "A-aula", "B2", "adenocarcinoma", 2, "tumor de epitélio glandular, o mais comum em adultos (Junqueira)", itens=["F38p106"]),
 K(1496165216576, "A-aula", "B2", "queratina na imuno-histoquímica", 2, "queratina identifica carcinoma indiferenciado (Junqueira)", itens=["F38p106"]),

 # ───────── B3 · genética, tempo, heterogeneidade e seleção (p. 3) ─────────
 S(1794420132029, "azul", "B3", "dano genético não letal", 3, "A-aula: câncer como doença genética herdada pelas células-filhas", ["L3a"]),
 S(1794420125876, "azul", "B3", "silenciamento epigenético", 3, "A-aula: mudança epigenética (metilação) além da mutação", ["L3a"]),
 au("hereditarios", "Most cancers come from mutations that somatic cells acquire during life, so only about {{c1::5 to 10}}% of cancers are hereditary",
    "A-aula", "B3", "câncer hereditário é minoria", 3, "regra prática destacada na fala",
    extra="Hereditary cancers start from a germline mutation present in every cell.",
    itens=["L3b"], lacuna=LAC('"hereditary cancer percentage 5 10"')),
 au("decadas", "In adults, the first mutation and a clinically detectable cancer can lie {{c1::decades}} apart, the time a clone needs to accumulate and select further changes",
    "A-aula", "B3", "tempo de desenvolvimento", 3, "fala: de 2 a 14 décadas conforme o tecido",
    extra="One change is not enough, so cancer incidence rises with age.",
    itens=["L3c"], lacuna=LAC('"time from first mutation to clinical cancer decades"')),
 S(1794420143378, "azul", "B3", "incidência sobe com a idade", 3, "A-aula: mutações somáticas se acumulam ao longo da vida", ["L3c"]),
 S(1794420128377, "verde", "B3", "subclones e heterogeneidade", 3, "V-pilar: expansão clonal e subclones tornam o tumor heterogêneo", ["L3d"]),
 S(1794420128731, "azul", "B3", "metástase de subclone", 3, "A-aula: metástase sem o alvo do primário, droga-alvo funciona em parte", ["L3d"]),
 au("reparo-dna-clones", ORG("Forces that <b>select tumor clones</b>:<br><br>Intrinsic, setting how fast new mutations and diversity arise: efficiency of {{c1::DNA repair}}<br>Extrinsic, removing aberrant clones and declining with age: {{c1::immune surveillance}}"),
    "A-aula", "B3", "forças que selecionam clones", 3, "as duas forças que a fala destaca", organizador=True,
    extra="Immunotherapy tries to reawaken immune surveillance<br>DNA is deoxyribonucleic acid",
    itens=["L3e"], lacuna=LAC('"DNA repair efficiency mutation rate clonal diversity immune surveillance"')),
 S(1795115396787, "azul", "B3", "instabilidade genômica", 3, "A-aula: instabilidade do genoma cria variantes para a seleção", ["L3e"]),
 K(1496163225363, "A-aula", "B3", "escape imune", 3, "como o clone escapa da vigilância", itens=["L3e"]),
 K(1496163155030, "A-aula", "B3", "proteína anormal no MHC I", 3, "como o imune vê o clone aberrante", itens=["L3e"]),

 # ───────── B4 · cascata, anoikis e vias (p. 3–4) ─────────
 au("cascata-org", ORG("<b>Metastatic cascade</b>, in order:<br><br>1 Growth in the original tissue<br>2 Invasion of connective tissue up to the vessels<br>3 {{c1::Intravasation}}<br>4 Surviving the {{c1::circulation}}<br>5 {{c1::Extravasation}}<br>6 Colonization of the new microenvironment"),
    "V-pilar", "B4", "cascata metastática", 3, "seis etapas listadas na fala", organizador=True,
    extra="Each step is a barrier, so most cells that break away never form a metastasis<br>In the circulation they face high mechanical stress",
    itens=["L3f", "L6c"], lacuna=LAC('"metastatic cascade intravasation extravasation colonization"')),
 K(1518220197497, "A-aula", "B4", "vias da intravasão", 3, "linfático ou sanguíneo", itens=["L3f"]),
 S(1795115396795, "azul", "B4", "sair do vaso e crescer", 3, "A-aula: extravasar e colonizar formam o depósito metastático", ["L3f"]),
 au("anoikis", "Normal epithelial cells placed directly on connective tissue matrix, away from their basal lamina, often die by detachment, so to live in stroma, blood and a distant organ a carcinoma cell must resist {{c1::anoikis}}",
    "V-prova", "B4", "anoikis", 4, "conceito da fala e alternativas corretas da questão da P2",
    extra="Anoikis is death by losing contact with the right matrix<br>The cell senses that loss through its integrins",
    itens=["L4a", "F8p5b", "F8p5d"], lacuna=LAC('"anoikis metastasis resistance detachment"')),
 S(1794547838231, "azul", "B4", "anoikis por perda de integrina", 4, "A-aula: definição de anoikis (sinalização celular)", ["L4a"]),
 au("integrina-reconhece", "A cell recognizes which tissue it is in partly through signals from its occupied {{c1::integrins}}, the receptors that bind matrix molecules",
    "V-prova", "B4", "integrinas reconhecem o tecido", 4, "alternativa correta da questão da P2 e Junqueira",
    extra="Integrins bind collagen, fibronectin and laminin with low affinity, so they can let go and rebind<br>Without the right integrin signal an epithelial cell undergoes anoikis",
    itens=["F8p5c", "F38p130"], lacuna=LAC('"integrin signaling cell senses tissue matrix"')),
 S(1795108631531, "azul", "B4", "integrina e fibronectina", 4, "A-aula: integrina liga fibronectina fora e actina dentro (aula 02)", ["F38p130"]),
 S(1794896555059, "azul", "B4", "colágeno da lâmina basal", 4, "A-aula: colágeno IV na lâmina basal e VII nas fibrilas de ancoragem (aula 01)", ["F38p87"]),
 S(1794896552986, "azul", "B4", "integrina do hemidesmossomo", 4, "A-aula: integrina liga laminina, fibronectina e colágeno da membrana basal (aula 01)", ["F38p130"]),
 K(1518219881077, "A-aula", "B4", "laminina na invasão", 4, "célula tumoral se liga à lâmina basal pela laminina", itens=["F38p87"]),
 K(1518219949937, "A-aula", "B4", "fibronectina na invasão", 4, "adesão à matriz depois da membrana basal", itens=["F38p130"]),
 au("migracao-coletiva", "Tumor cells invade as {{c1::collective}} groups or as {{c1::individual}} cells, so blocking one mode lets the tumor escape by the other",
    "A-aula", "B4", "dois modos de migração", 4, "ponto cego da fala: por que bloquear metástase é difícil",
    extra="This is one reason blocking metastasis still fails.",
    itens=["L4b"], lacuna=LAC('"collective versus single cell migration invasion"')),
 K(1463105909117, "A-aula", "B4", "E6 e p53", 4, "gene viral desregulador do ciclo", itens=["L4c"]),
 K(1463105915437, "A-aula", "B4", "E7 e Rb", 4, "gene viral desregulador do ciclo", itens=["L4c"]),
 au("hpv-integrado", "A cell with an integrated human papillomavirus genome makes no new viral particles, so it reaches distant sites by {{c1::metastasis}} of the transformed cell, not by infection",
    "A-aula", "B4", "HPV: transmissão ≠ metástase", 4, "fala: HPV e câncer",
    extra="The viral genes E6 and E7 deregulate the cell cycle by inactivating p53 and the retinoblastoma protein (Rb).",
    itens=["L4c"], lacuna=LAC('"integrated HPV genome no viral particles transformed cell"')),
 K(1496164110071, "V-pilar", "B4", "linfática nos carcinomas", 4, "via principal de disseminação dos carcinomas", itens=["L4d"]),
 K(1518241346893, "A-aula", "B4", "linfonodos regionais", 4, "por isso os linfonodos são centrais no estadiamento", itens=["L4d"]),
 K(1518219030992, "A-aula", "B5", "carcinoma in situ não atravessa", 4, "células contidas acima da lâmina basal", itens=["L4e"]),
 au("microinvasao", "When the basal lamina under a carcinoma stops being continuous and the cells push projections through it into the connective tissue, this first breach is called {{c1::microinvasion}}",
    "A-aula", "B5", "microinvasão", 5, "primeiro salto histológico descrito na fala",
    extra="It is the first step of crossing the basement membrane<br>Until then the cells were contained above the lamina",
    itens=["L4e"], lacuna=LAC('"microinvasion basal lamina discontinuous"')),

 # ───────── B5 · MMP do estroma, microambiente, EMT, caderinas (p. 5) ─────────
 K(1518219442201, "A-aula", "B5", "metaloproteinases", 5, "enzimas que degradam a membrana basal", itens=["L5a"]),
 au("mmp-estroma", "In many carcinomas the matrix metalloproteinases that open the way, such as stromelysin-3, are made mainly by {{c1::fibroblasts}} of the surrounding stroma rather than by the tumor cells",
    "V-prova", "B5", "quem produz as MMP", 5, "pergunta-chave da fala e alternativa INCORRETA da P2 (só o carcinoma produziria MMP)",
    extra="Stromelysin-3 is MMP-11<br>The tumor cell induces the stroma to work for it, and stroma nearer the tumor reacts more",
    itens=["L5b", "F8p5a", "F9p6", "L5a"], lacuna=LAC('"stromelysin-3 MMP-11 stromal fibroblasts"')),
 au("estroma-alvo", "Fibroblasts, macrophages and vessels around a tumor do not share its mutations, so drugs aimed at this stroma face a target that is {{c1::genetically more stable}}",
    "A-aula", "B5", "câncer como doença do microambiente", 5, "conceito ampliado da fala",
    extra="The tumor microenvironment includes fibroblasts, macrophages, vessels, matrix and immune cells.",
    itens=["L5c"], lacuna=LAC('"tumor microenvironment stroma therapeutic target genetically stable"')),
 au("emt", "To survive and move through connective tissue, a carcinoma cell loses its junctions and polarity and behaves like a migrating fibroblast, a change called the {{c1::epithelial-mesenchymal}} transition",
    "V-pilar", "B5", "EMT", 5, "adaptação central da fala para sobreviver e migrar no conjuntivo",
    extra="Its abbreviation is EMT.",
    itens=["L5d"], lacuna=LAC('"epithelial-mesenchymal transition carcinoma invasion"')),
 au("met", "In the distant organ, the reverse switch, the mesenchymal-epithelial transition, helps tumor cells colonize because they regain their {{c1::junctions}} and polarity",
    "A-aula", "B5", "MET", 5, "plasticidade descrita na fala",
    extra="This plasticity helps the metastasis colonize and grow<br>The junctions regained are cadherin-based adherens junctions",
    itens=["L5e"], lacuna=LAC('"mesenchymal-epithelial transition metastatic site"')),
 S(1794896551312, "azul", "B5", "junção aderente com caderinas", 5, "A-aula: cinto de actina ligado por caderinas (aula 01)", ["L5f"]),
 K(1488502365775, "A-aula", "B5", "caderina depende de cálcio", 5, "caderina das junções do epitélio", itens=["L5f"]),
 K(1518219637289, "V-pilar", "B5", "perda da E-caderina", 5, "perda das junções no carcinoma invasivo", itens=["L5f", "L5g", "L2e"]),
 au("beta-catenina", "When cadherin-based adherens junctions are lost, {{c1::β-catenin}} is no longer held at the membrane and moves to the nucleus to switch on genes for migration and invasion",
    "A-aula", "B5", "β-catenina", 5, "ligação entre perda de adesão e migração na fala",
    extra="Wnt signaling also stabilizes β-catenin and favors its nuclear activity.",
    itens=["L5g"], lacuna=LAC('"beta-catenin nucleus loss of adherens junction"')),
 K(1517957951509, "A-aula", "B5", "APC degrada β-catenina", 5, "via Wnt e β-catenina", itens=["L5g"], duplicacao_ok="ganho: o AnKing cobra a degradação da β-catenina pelo APC na via Wnt; o autoral cobra a ida ao núcleo quando a adesão se perde", fields_override={"Text": "<div>The<b> APC</b> tumor suppressor regulates the <b>Wnt signaling pathway</b> by destroying {{c1::β-catenin}} in the <u>absence</u> of a Wnt receptor-ligand interaction</div>"}),
 au("macrofagos-tumor", "Tumor cells recruit and activate {{c1::macrophages}}, immune cells of the stroma that secrete factors driving tumor-cell migration and entry into vessels",
    "A-aula", "B6", "macrófagos e intravasão", 5, "diálogo bidirecional descrito na fala",
    extra="The dialogue is two-way, and this is how the stroma helps intravasation.",
    itens=["L5h"], lacuna=LAC('"tumor-associated macrophages intravasation"')),

 # ───────── B6 · angiogênese, circulação, nicho (p. 6) ─────────
 K(1496163125083, "A-aula", "B6", "fatores angiogênicos", 6, "VEGF e FGF", itens=["L6a"]),
 au("vegf", "The main factor a tumor releases to induce new vessels, angiogenesis, is {{c1::VEGF}}, helped by fibroblast and platelet-derived growth factors",
    "A-aula", "B6", "VEGF", 6, "fator principal citado na fala",
    extra="VEGF is vascular endothelial growth factor<br>A growing tumor needs new vessels for supply and they also give it a route to spread",
    itens=["L6a"], lacuna=LAC('"VEGF main angiogenic factor tumor"')),
 S(1795115396796, "azul", "B6", "angiogênese e disseminação", 6, "A-aula: vasos novos nutrem e dão rota hematogênica", ["L6a"]),
 au("vasos-tumorais", "Abnormal, disorganized vessels inside a tumor raise the {{c1::pressure}} of the interstitial fluid, the fluid between cells, so oxygen, drugs and immune cells reach the tumor poorly",
    "A-aula", "B6", "vascularização anômala", 6, "observação da fala",
    extra="The solid stress of the growing mass adds to it.",
    itens=["L6b"], lacuna=LAC('"tumor vessels interstitial pressure drug delivery"')),
 au("ctc-morte", "Most tumor cells that reach the blood die within {{c1::24 to 48}} hours, from mechanical stress and immune attack",
    "R-detalhe", "B6", "células tumorais circulantes morrem", 6, "dado da fala",
    extra="This is why intact tumor cells in blood are rare.",
    itens=["L6c"], lacuna=LAC('"circulating tumor cells die 24 48 hours"')),
 au("clusters-plaquetas", "Circulating tumor cells that travel in clusters and are coated with {{c1::platelets}} metastasize more often, since the coat shields them from leukocytes and helps them stick to endothelium and exit",
    "A-aula", "B6", "grupos revestidos por plaquetas", 6, "condição de maior chance de metástase na fala",
    extra="Single circulating cells mostly die within 48 hours.",
    itens=["L6d"], lacuna=LAC('"circulating tumor cell clusters platelets"')),
 S(1795115396794, "azul", "B6", "plaquetas protegem", 6, "A-aula: revestimento de plaquetas protege do ataque imune", ["L6d"]),
 au("nicho-premetastatico", "To form the premetastatic niche, vesicles and other signals from the primary tumor recruit {{c1::bone marrow-derived}} myeloid cells that remodel the target organ before tumor cells arrive",
    "V-pilar", "B6", "nicho pré-metastático", 6, "conceito central do fim da fala",
    extra="In experiments with labeled cells the marrow cells arrive first<br>The soil is prepared before the seed lands",
    itens=["L6e"], lacuna=LAC('"premetastatic niche bone marrow myeloid cells vesicles"')),
 K(1518220389435, "A-aula", "B6", "semente e solo", 6, "a semente é o êmbolo tumoral", itens=["L6e"]),
 S(1794420138778, "azul", "B6", "solo favorável", 6, "A-aula: metástase prefere órgão cujo microambiente sustenta a célula", ["L6e"]),
 au("biopsia-liquida", "Because intact tumor cells are rare in blood, a {{c1::liquid biopsy}} looks for fragments of tumor nucleic acids in blood, saliva or urine",
    "R-detalhe", "B6", "biópsia líquida", 6, "fronteira de pesquisa citada na fala com mecanismo explicado",
    extra="The fragments are DNA (deoxyribonucleic acid) and RNA (ribonucleic acid)<br>They are far more common than whole cells",
    itens=["L6f"], lacuna=LAC('"liquid biopsy circulating tumor DNA"')),
]

BOLD = {"leucemia-sistemica": "marrow and blood", "carcinoma-invasao": "orderly arrangement", "id-tumor-maligno": "malignant epithelial tumor",
        "hereditarios": "acquire during life", "decadas": "accumulate and select", 
        "anoikis": "connective tissue matrix", "integrina-reconhece": "which tissue", "hpv-integrado": "no new viral particles",
        "microinvasao": "stops being continuous", "mmp-estroma": "stromelysin-3", "estroma-alvo": "share its mutations", "emt": "migrating fibroblast",
        "met": "reverse switch", "beta-catenina": "adherens junctions", "macrofagos-tumor": "entry into vessels", "vasos-tumorais": "disorganized vessels",
        "ctc-morte": "die", "clusters-plaquetas": "travel in clusters", "nicho-premetastatico": "premetastatic niche", "metastase-nome": "stasis, settling", "vegf": "new vessels", "migracao-coletiva": "blocking one mode", "biopsia-liquida": "rare"}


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
            _c["motivo"] += " (cobrado na prova)"

for _c in CARDS:
    if _c["kind"] not in ("autoral", "compartilhado") and _c["key"].startswith("ak"):
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).setdefault("Extra", _MOT_AK)
        REESCRITA_MOTIVOS[_c["key"]].setdefault("Text", _MOT_AK)
finalizar(CARDS, HERE, BUSCA)
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + "Para este card: " + c.get("lacuna", "")

VERSO = {}
DUPLICACAO = {
    "anoikis": "ganho: o card vivo define anoikis pela perda da integrina; este cobra que a célula do carcinoma precisa resistir a ela, com a consequência da P2 na frente",
    "vegf": "ganho: o AnKing associado oculta angiogenic com FGF e VEGF visíveis; este oculta o VEGF como fator principal, que a fala destaca, ao lado do PDGF",
    "beta-catenina": "ganho: o AnKing cobra a degradação pelo APC na via Wnt; este cobra a ida ao núcleo quando a adesão se perde",
    "integrina-reconhece": "ganho: os cards vivos dizem o que a integrina liga; este cobra que a integrina ocupada informa à célula em que tecido ela está (P2)",
    "carcinoma-invasao": "ganho: os cards vivos dizem que o maligno invade a membrana basal; este explica por que atravessá-la importa (os vasos estão no conjuntivo)",
}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "hi05-tumor-epitelial.png": "Junqueira, figura 3.22 (pdf 81): corte em hematoxilina-eosina de tumor maligno epitelial (epitelioma) com mitoses e núcleos de tamanho e forma variados, recortada na metade direita (metáfase no centro e núcleos de tamanhos diferentes), sem a legenda, posta na frente",
}
REVISAO = {}
ESCOPO = {"objetivo": "Neoplasia × resposta adaptativa; benigna × maligna; invasão do carcinoma pela membrana basal; câncer como doença genética com heterogeneidade e seleção; cascata metastática, anoikis, MMP do estroma, EMT e MET, caderinas e β-catenina, macrófagos, angiogênese, plaquetas e nicho pré-metastático.",
          "centrais": [["neoplasia", "neoplasia-autonoma", "carcinoma-invasao"], ["cascata", "cascata-org", "anoikis", "mmp-estroma", "emt", "nicho-premetastatico"]],
          "exemplos": ["epitélio do cólon e invasão", "HPV integrado"], "outras_aulas": ["tecido epitelial e conjuntivo (aulas 01 e 02)", "patologia dos tumores (UC03 75)"]}
ESCOPO["centrais"].append(["núcleo verde: características e reconhecimento cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
