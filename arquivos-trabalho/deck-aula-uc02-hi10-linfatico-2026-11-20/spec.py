# Especificação — 10 Sistema linfático (UC02 P1, Histologia; 49 lâminas). Pipeline v20.
# Morfologia: toda estrutura tem IO do Kenhub (módulos Sistemas corporais: timo, linfonodo, baço, tonsila) ou figura do simulado; a UC03 Imunologia 07 já tem os AnKing de órgãos linfoides vivos: entram por associação.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar, acervo, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
_MOT_AK = "formatação tirada de dentro da lacuna ou crédito de figura retirado (regras de forma e de imagem); conteúdo igual"
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-hi10-20261120a"
SHORT = "hi10"
LESSON = "2026-uc02-histologia-10-linfatico"
DECK = "NEBLI::UC02::P1::Histologia::10 Sistema linfático"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 20/11/2026"
IMGS = ("hi10-timo-celulas.png", "hi10-baco.png", "hi10-timo-idoso.png", "hi10-trabeculas.png")
MEDIA = {n: f"img/{n}" for n in IMGS}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: f'<img src="{n}" style="width:100%;max-width:850px;height:auto"><br>'
BUSCA = ("Caminhos (20/11/2026): seções de recurso do AnKing (busca/secoes: timo, linfonodo, baço, linfócitos, MALT, Peyer, tonsila); "
         "palavra-chave em AnKing e Referências Externas, inclusive Kenhub (busca/anking.txt); significado em todos os acervos (busca/semantica.jsonl); NEBLI vivo lido na UC03 Imunologia 07 e 67 e na UC02 Anatomia 05. "
         "As notas longas do Mescher (Cloze-AnKingMa) foram lidas só como confirmação: cada uma junta vários fatos em várias lacunas, fora da regra de forma. ")
EXCLUIDOS = [
 (1792624062663, "IO 'zona escura do centro germinativo': subdivisão não dada na aula"), (1792624062668, "IO 'zona clara do centro germinativo': idem"),
 (1792624062669, "IO 'centroblastos': não dados na aula"), (1792624062670, "IO 'centrócitos': não dados na aula"),
 (1792624062672, "IO 'células dendríticas interdigitantes': não dadas na aula"), (1792624062653, "IO 'linfonodo reacional': clínica"),
 (1792624062660, "IO 'linfonodo normal': repete córtex e medula"), (1792624062659, "IO 'córtex superficial': repete o córtex"),
 (1792624062689, "IO 'camadas da lâmina basal' do baço: detalhe não dado"), (1792624062690, "IO 'células endoteliais em bastão': detalhe não dado"),
 (1792624062691, "IO 'capilares revestidos por bainhas': detalhe não dado"), (1792624062692, "IO 'miofibroblastos' do baço: não dados"),
 (1792591018098, "IO 'polpa esplênica' genérica: as duas polpas entram"),
 (1792624062675, "IO 'células epiteliais' da tonsila: epitélio de outra aula"), (1792624062676, "IO 'tecido mole retrotonsilar': não dado"),
 (1792624062677, "IO 'glândulas salivares' da tonsila: outra aula"), (1792624062681, "IO 'glândula seromucosa': outra aula"),
 (1792624062682, "IO 'epitélio pseudoestratificado': outra aula"), (1792624062683, "IO 'ducto da glândula seromucosa': outra aula"),
]
FORA_DO_RECORTE = ["Imunoglobulinas, complemento, MHC e citocinas em detalhe: imunologia (UC03).", "Anatomia dos linfonodos regionais e do baço: janela C (Anatomia 05 e 06).", "Imunodeficiências e linfadenites: clínica."]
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
            'e li os decks vivos da UC03 Imunologia 07 e 67 e da UC02 Anatomia 05: nenhum card curto diz a relação deste item')


CARDS = [
 # ───────── B1 · defesa e linfócitos ─────────
 au("imunidade-adquirida", "Unlike innate defense, acquired immunity needs a <b>previous exposure</b> to the antigen, is highly specific and leaves immunological {{c1::memory}}",
    "V-pilar", "B1", "imunidade adquirida", 7, "lâminas 6 e 7, resumo, monitoria e Liao",
    extra="Innate defense, by macrophages, neutrophils and natural killer cells, acts at once and leaves no memory.",
    itens=["L5", "L6", "L7", "F1p2", "F24p2", "F20p166"], organizador=True, lacuna=LAC('"acquired immunity memory specific previous exposure"')),
 au("humoral-celular", ORG("<b>Acquired immunity</b> by its effector:<br><br>Antibodies from plasma cells, against extracellular pathogens: {{c1::humoral}}<br>T lymphocytes, against infected and tumor cells: {{c1::cellular}}"),
    "V-pilar", "B1", "humoral × celular", 7, "lâmina 7, resumo, monitoria e Junqueira", organizador=True,
    extra="Both usually act together against the same invader.",
    itens=["L7", "L8", "F1p2", "F24p3", "F40p273", "F20p167"], lacuna=LAC('"humoral cellular immunity B T"')),
 au("plasmocito", "Activated by an antigen, B lymphocytes proliferate and differentiate into {{c1::plasma cells}}, which secrete the <b>antibodies</b>",
    "V-pilar", "B1", "plasmócito", 8, "lâminas 8 e 11, provas e Junqueira",
    extra="Some activated B cells stay as memory cells and answer faster the next time.",
    itens=["L8", "L11", "F10p5", "F10p6", "F11p1", "F7p17", "F40p274", "F40p277", "F40p276"], lacuna=LAC('"B lymphocytes plasma cells antibodies"')),
 au("primeira-linha", "Skin and mucosae, which stop invaders physically before any immune response, are the {{c1::first line}} of <b>defense</b>",
    "A-aula", "B1", "barreiras de superfície", 6, "lâminas 5 e 6, resumo, Liao e Junqueira",
    extra="Behind them act innate and then acquired immunity, which tell self from non-self.",
    itens=["L5", "L6", "L2", "F20p166", "F40p272"], lacuna=LAC('"surface barriers first line of defense"')),
 au("mhc-org", ORG("<b>Antigen presentation</b> to T cells:<br><br>On almost every cell, shows internal antigens to cytotoxic CD8 cells: {{c1::MHC I}}<br>On antigen-presenting cells, shows external antigens to helper CD4 cells: {{c1::MHC II}}"),
    "R-detalhe", "B1", "MHC I × II", 8, "resumo, monitoria (questões 7 e 14C) e Junqueira", organizador=True,
    extra="MHC is the major histocompatibility complex.<br>Dendritic cells, macrophages and B cells are the antigen-presenting cells.<br>CD4 and CD8 (cluster of differentiation) mark helper and cytotoxic T cells.",
    itens=["L2", "F1p2", "F24p2", "F24p7", "F40p278"], lacuna=LAC('"MHC I MHC II CD8 CD4 antigen presentation"')),
 au("igm-igd", "The antibodies that B cells carry on their surface as <b>antigen receptors</b> are mainly IgM and {{c1::IgD}}",
    "R-detalhe", "B1", "IgM e IgD de superfície", 11, "lâmina 11 e Junqueira",
    extra="IgM is immunoglobulin M and IgD is immunoglobulin D.<br>In blood about 65 to 75% of lymphocytes are T cells and 5 to 10% are B cells.",
    itens=["L11", "F40p275", "F40p277"], lacuna=LAC('"B cell surface IgM IgD receptors"')),
 au("plasmocito-basofilo", "Plasma cells make large amounts of <b>antibody</b>, so their cytoplasm, full of rough ER (endoplasmic reticulum) and Golgi, stains strongly {{c1::basophilic}}",
    "A-aula", "B1", "plasmócito basófilo", 8, "resumo P2 e provas P2",
    extra="They are transient connective tissue cells from B lymphocytes, gathered where bacteria enter and in chronic inflammation.",
    itens=["F7p17", "F10p6", "F11p1"], lacuna=LAC('"plasma cell basophilic rough ER antibody"')),
 S(1792240071619, "azul", "B1", "B amadurece na medula", 9, "A-aula: medula óssea é onde o B amadurece (UC03 Imunologia 07)", ["L9", "F40p273"]),
 S(1791625422783, "verde", "B1", "T amadurece no timo", 9, "V-pilar: timo é onde o T amadurece (Anatomia 05)", ["L9", "F40p273", "F40p276"]),
 au("linfocitos-t-org", ORG("<b>T lymphocytes</b> by their job:<br><br>Destroy infected and malignant cells with perforins: {{c1::cytotoxic}}<br>Secrete interleukins that activate B cells, killer T cells and macrophages: {{c1::helper}}<br>Restrain the response and prevent autoimmunity: {{c1::regulatory}}"),
    "V-pilar", "B1", "subtipos de T", 12, "lâminas 12 e 13, resumo e monitoria (questões 8 e 11)", organizador=True,
    extra="All carry the T cell receptor (TCR), and memory T cells answer faster to the same antigen.",
    itens=["L12", "L13", "F1p2", "F24p2", "F24p6", "F40p277", "F7p18"], lacuna=LAC('"cytotoxic helper regulatory T cells"')),
 au("nk", "Lymphocytes with neither B (B, bone marrow) nor T (T, thymus) markers, 10 to 15% of blood lymphocytes, that kill tumor and virus-infected cells <b>without previous stimulation</b> are the {{c1::natural killer}} cells",
    "A-aula", "B1", "células NK", 11, "lâmina 11, resumo, monitoria e Junqueira",
    extra="They belong to innate immunity.",
    itens=["L11", "L6", "L9", "F1p2", "F24p2", "F40p277"], lacuna=LAC('"natural killer cells no previous stimulation"')),
 au("b-receptores", "B lymphocytes recognize antigens through surface immunoglobulins, mainly <b>IgM</b> and IgD, while T lymphocytes use the {{c1::T cell receptor}}",
    "R-detalhe", "B1", "receptores de B e T", 11, "lâminas 11 e 12 e Junqueira",
    extra="B and T cells look alike on a slide and are told apart only by these surface proteins.",
    itens=["L11", "L12", "L9", "F40p275", "F40p277", "F40p278"], lacuna=LAC('"B cell IgM IgD receptor T cell receptor"')),
 au("linfocito-imagem", "In a smear or section, a lymphocyte is recognized by its large, round, dark <b>nucleus</b> with only a thin rim of {{c1::cytoplasm}}",
    "A-aula", "B1", "linfócito na lâmina", 10, "lâmina 10, resumo P1 e resumo da monitoria",
    extra="That is why lymphoid organs look like a sea of dark dots.",
    itens=["L10", "L14", "L4", "F1p4"], lacuna=LAC('"lymphocyte round nucleus thin cytoplasm"')),

 # ───────── B2 · tecido linfoide ─────────
 au("tecido-linfoide", "Lymphoid tissue is a meshwork of fixed cells, with their {{c1::reticular}} fibers, and fixed macrophages, holding <b>free cells</b>: lymphocytes, macrophages and plasma cells",
    "A-aula", "B2", "componentes do tecido linfoide", 15, "lâmina 15, Liao e Junqueira",
    extra="The fibers are type III collagen.",
    itens=["L15", "L18", "F20p168", "F16p5"], lacuna=LAC('"lymphoid tissue reticular cells fibers free cells"')),
 au("arranjos-org", ORG("<b>Lymphoid tissue</b> by arrangement:<br><br>Mostly fixed meshwork, forming the sinuses: {{c1::loose}}<br>Mostly free cells, forming the cords: {{c1::dense}}<br>Packed free cells in spheres, forming the nodules: {{c1::nodular}}"),
    "V-pilar", "B2", "arranjos do tecido linfoide", 16, "lâmina 16, resumo, monitoria (questões 1 e 4) e Liao", organizador=True,
    extra="Loose tissue is also called diffuse when cells are scattered under mucosae.",
    itens=["L16", "L17", "L20", "F1p1", "F24p1", "F24p2", "F20p169"], lacuna=LAC('"loose dense nodular lymphoid tissue"')),
 au("centro-germinativo", "In a lymphoid nodule, the pale center where activated B lymphocytes proliferate is the {{c1::germinal center}}, ringed by a dark <b>mantle</b> of resting B cells",
    "V-pilar", "B2", "centro germinativo", 19, "lâmina 19, resumo, monitoria (questões 2, 3 e 14) e P4",
    extra="P4 also cobra that mitoses of B cells are seen in germinal centers.",
    itens=["L19", "F1p1", "F24p1", "F24p3", "F16p5", "F17p3", "F2p1"], lacuna=LAC('"germinal center mantle B cells proliferate"')),
 au("nodulo-temporario", "Lymphoid nodules have no {{c1::capsule}}: they are temporary and form where <b>antigens</b> stimulate the tissue",
    "A-aula", "B2", "nódulo sem cápsula", 19, "lâmina 19 e Liao",
    extra="Where antigens never stop arriving, as in the ileum and tonsils, they become permanent.",
    itens=["L19", "F20p170", "F16p15"], lacuna=LAC('"lymphoid nodule no capsule temporary"')),
 S(1794849578927, "azul", "B2", "nódulos não são linfonodos", 19, "A-aula: nódulos sem cápsula nas mucosas (Anatomia 05; P4)", ["L19", "F16p15"]),
 au("malt", "Diffuse lymphocytes and lymphoid nodules under the mucosa of the digestive, respiratory and urinary tracts form the {{c1::MALT}} (mucosa-associated lymphoid tissue), placed where <b>antigens</b> enter",
    "A-aula", "B2", "MALT", 21, "lâminas 20 e 21, resumo, Junqueira e monitoria (questão 13)",
    extra="The tonsils and the Peyer patches of the ileum are its organized parts.",
    itens=["L20", "L21", "F1p8", "F24p3", "F40p296", "F40p272"], lacuna=LAC('"MALT mucosa associated lymphoid tissue"')),
 S(1790980914855, "azul", "B2", "placas de Peyer no íleo", 21, "A-aula: placas de Peyer na lâmina própria e submucosa do íleo (Anatomia 05)", ["L21"]),
 S(1790980915172, "azul", "B2", "células M", 21, "A-aula: células M das placas de Peyer (UC03 Imunologia 07; monitoria 14L)", ["F1p8", "F24p3"]),
 S(1794313583505, "azul", "B2", "criptas da tonsila", 21, "A-aula: criptas da tonsila palatina (UC03 Imunologia 67)", ["F1p8", "F40p296"]),
 KH("peyer", 1792624062609, "A-aula", "B2", "placas de Peyer", 21, "IO do Kenhub", ["L21"]),
 KH("tonsila-difuso", 1792624062680, "R-detalhe", "B2", "tecido linfoide difuso da tonsila", 20, "IO do Kenhub", ["L20", "L17"]),
 KH("linfocito", 1792603707370, "A-aula", "B1", "linfócito", 10, "IO do Kenhub", ["L10", "L14"]),
 KH("tonsila-cripta", 1792624062679, "R-detalhe", "B2", "cripta da tonsila", 21, "IO do Kenhub", ["L21"], nome="Cripta tonsilar"),

 # ───────── B3 · órgãos e timo ─────────
 au("orgaos-org", ORG("<b>Lymphoid organs</b> by role:<br><br>Produce and educate lymphocytes, thymus and bone marrow: {{c1::primary}}<br>Host the immune response, lymph nodes, spleen and MALT: {{c1::secondary}}"),
    "V-pilar", "B3", "órgãos primários × secundários", 22, "lâminas 3 e 22, resumo e Junqueira", organizador=True,
    extra="Lymphocytes travel by blood and lymph from the primary to the secondary organs.",
    itens=["L2", "L3", "L22", "L23", "F1p3", "F1p5", "F40p273"], lacuna=LAC('"primary secondary lymphoid organs"')),
 au("timo-estroma", "Unlike other lymphoid organs, held by reticular connective tissue, the <b>thymus</b> is held by {{c1::epithelial reticular}} cells joined by desmosomes",
    "V-pilar", "B3", "células reticulares epiteliais", 27, "lâminas 27 e 28, resumo, monitoria (questão 14E) e Junqueira",
    extra="They also secrete thymic hormones and help T cells mature.",
    itens=["L27", "L28", "F1p3", "F1p4", "F24p3", "F40p281", "F20p176"], lacuna=LAC('"thymus epithelial reticular cells desmosomes"')),
 au("timo-lobulos", "Thymic septa do not reach the medulla, so the thymic lobules are {{c1::incomplete}} and their <b>medullas</b> are continuous",
    "A-aula", "B3", "lóbulos incompletos", 25, "lâmina 25, resumo e Junqueira",
    extra="The thymus has no lymphoid nodules, unlike the other lymphoid organs.",
    itens=["L24", "L25", "L26", "F1p3", "F40p281", "F20p175"], lacuna=LAC('"thymus incomplete lobules septa medulla"')),
 S(1792240070345, "verde", "B3", "córtex do timo", 26, "V-pilar: córtex denso de T imaturos (UC03 Imunologia 07)", ["L26", "F1p4", "F20p176"]),
 S(1792240070770, "verde", "B3", "medula do timo", 26, "V-pilar: medula clara com T maduros e Hassall (UC03 Imunologia 07)", ["L26", "F1p4"]),
 S(1792240071119, "verde", "B3", "corpúsculos de Hassall", 29, "V-pilar: Hassall de células reticulares epiteliais (UC03 Imunologia 07; P4)", ["L29", "F16p7", "F17p5"]),
 au("timo-celulas", FIG("hi10-timo-celulas.png") + ORG("<b>Thymic medulla</b> by number:<br><br>1, concentric eosinophilic layers of degenerated cells: {{c1::Hassall}} corpuscle<br>2, small, round, dark nucleus: {{c1::thymocyte}}<br>3, large, pale, oval nucleus: {{c1::epithelial reticular}} cell"),
    "V-pilar", "B3", "células do timo na imagem", 29, "simulado (questões 1, 14, 20 e 26), monitoria (questão 15) e P4", organizador=True,
    extra="The Hassall corpuscle, found only in the thymic medulla, identifies the organ.",
    itens=["F2p1", "F2p7", "F2p10", "F2p13", "F2p14", "F24p4", "F16p4", "F17p7", "L29", "L32"], lacuna=LAC('"Hassall thymocyte epithelial reticular image"')),
 au("barreira-hematotimica", "Only in the <b>thymic cortex</b>, capillaries with continuous endothelium, a thick basal lamina and a sheath of epithelial reticular cells form the {{c1::blood-thymus}} barrier",
    "V-pilar", "B3", "barreira hematotímica", 30, "lâmina 30, resumo, monitoria (questão 14G), P4 e Junqueira",
    extra="It keeps blood antigens away from the T cells still maturing there.",
    itens=["L30", "F1p3", "F24p3", "F16p7", "F17p5", "F40p283"], lacuna=LAC('"blood-thymus barrier cortex"')),
 au("timo-selecao", "More than 95% of the T lymphocytes formed in the thymus die by {{c1::apoptosis}}, those that fail to react and those that react to <b>self antigens</b>",
    "A-aula", "B3", "seleção no timo", 29, "resumo, Liao e Junqueira",
    extra="Those that survive leave through venules and settle in the thymus-dependent areas of other organs.",
    itens=["F1p3", "F20p175", "F40p284", "F40p285"], lacuna=LAC('"thymus T cells apoptosis self antigens selection"')),
 au("timo-involucao", FIG("hi10-timo-idoso.png") + "After puberty the thymus <b>involutes</b>, its cortex thinning first, and is largely replaced by {{c1::adipose}} tissue, though it never disappears",
    "A-aula", "B3", "involução do timo", 31, "lâmina 31, P4 e Junqueira",
    extra="Epithelial reticular cells and Hassall corpuscles resist involution longer than lymphocytes.",
    itens=["L31", "F17p2", "F16p7", "F40p284"], lacuna=LAC('"thymus involution adipose tissue"')),
 au("timo-linfaticos", "The thymus has only {{c1::efferent}} lymphatic vessels, so, unlike a <b>lymph node</b>, it does not filter lymph",
    "R-detalhe", "B3", "linfáticos do timo", 30, "resumo e Junqueira",
    extra="That too keeps antigens away from maturing T cells.",
    itens=["F1p3", "F40p283"], lacuna=LAC('"thymus only efferent lymphatics"')),
 S(1792240077395, "azul", "B4", "seios com reticulares e macrófagos", 38, "A-aula: seios medulares com células reticulares e macrófagos (UC03 Imunologia 07)", ["L38"]),
 S(1792240073219, "azul", "B5", "macrófagos da zona marginal", 44, "A-aula: macrófagos da zona marginal captam antígenos do sangue (UC03 Imunologia 07)", ["L44", "F40p294"]),
 S(1792240071869, "azul", "B3", "órgãos secundários", 22, "A-aula: nos secundários as células reagem ao antígeno (UC03 Imunologia 07)", ["L22"]),
 S(1792240071369, "azul", "B3", "medula óssea produz as células", 22, "A-aula: medula óssea produz as células imunes (UC03 Imunologia 07)", ["L22", "L9"]),
 S(1795108231953, "rosa", "B3", "linfócitos do timo são mesodérmicos", 27, "R-detalhe: linfócitos do timo vêm do mesoderma (Junqueira: origem dupla)", ["F40p281"]),
 K(1489115704079, "R-detalhe", "B3", "timo da 3ª bolsa faríngea", 27, "Junqueira: esboço epitelial da terceira e quarta bolsa faríngea", itens=["F40p281"]),
 KH("timo-lobulo", 1792624062686, "V-pilar", "B3", "lóbulo tímico", 24, "IO do Kenhub", ["L24", "F2p5", "L23"]),
 KH("timo-cortex", 1792624062684, "V-pilar", "B3", "córtex do timo", 26, "IO do Kenhub", ["L26", "F2p5", "F19p11"]),
 KH("timo-medula", 1792624062685, "V-pilar", "B3", "medula do timo", 26, "IO do Kenhub", ["L26", "F2p5", "F19p11"]),
 KH("timocitos", 1792624062687, "A-aula", "B3", "timócitos", 27, "IO do Kenhub", ["L27", "F2p7", "L28"]),
 KH("barreira", 1792624062688, "A-aula", "B3", "barreira sangue-timo", 30, "IO do Kenhub", ["L30"]),
 S(1794831638021, "azul", "B3", "timo no mediastino", 23, "A-aula: IO do timo (Anatomia 05)", ["L23"]),

 # ───────── B4 · linfonodo ─────────
 au("linfonodo-funcao", "Lymph nodes lie along lymphatic vessels and act as the {{c1::filter}} of the lymph, where antigens meet <b>lymphocytes</b>",
    "V-pilar", "B4", "linfonodo filtra a linfa", 34, "lâmina 34, resumo e Junqueira",
    extra="They also produce B lymphocytes and take part in lymphocyte recirculation.",
    itens=["L34", "L33", "F1p5", "F40p286", "F40p289", "F20p172"], lacuna=LAC('"lymph node filter of lymph"')),
 S(1792240072720, "azul", "B4", "aferentes trazem antígenos", 34, "A-aula: antígenos chegam pelos aferentes (UC03 Imunologia 07)", ["L34"]),
 au("linfonodo-hilo", "Afferent lymphatics pierce the <b>capsule</b> on the convex side of the node, while the efferent lymphatic and the blood vessels use the {{c1::hilum}}",
    "A-aula", "B4", "hilo do linfonodo", 35, "lâminas 35 e 39, resumo e Junqueira",
    extra="So lymph flows through the node in a single direction.",
    itens=["L35", "L39", "F1p5", "F40p286", "F40p287"], lacuna=LAC('"afferent convex efferent hilum lymph node"')),
 au("trabeculas", FIG("hi10-trabeculas.png") + "In this lymph node diagram, the arrow marks one of the inward partitions that the dense connective tissue capsule sends, the {{c1::trabeculae}}, which divide the parenchyma into <b>incomplete</b> compartments",
    "A-aula", "B4", "trabéculas", 35, "lâmina 35, laminário, resumo e Junqueira",
    extra="In the thymus the equivalent extensions are called septa and divide the organ into lobules.",
    itens=["L35", "F19p11", "F1p5", "F40p287"], lacuna=LAC('"lymph node capsule trabeculae"')),
 au("linfa-trajeto", ORG("<b>Lymph path</b> through a lymph node:<br><br>Under the capsule, where the afferents empty: {{c1::subcapsular}} sinus<br>Along the trabeculae into the cortex: {{c1::peritrabecular}} sinuses<br>Between the cords of the inner region, toward the hilum: {{c1::medullary}} sinuses"),
    "V-pilar", "B4", "trajeto da linfa", 36, "lâminas 36 e 38, resumo, monitoria (questões 12 e 14H), P4 e Liao", organizador=True,
    extra="These sinuses communicate, so lymph passes from one to the next.",
    itens=["L36", "L38", "L39", "F1p5", "F24p3", "F24p6", "F24p7", "F16p5", "F17p3", "F20p174", "F40p290", "F1p6"], lacuna=LAC('"lymph path subcapsular peritrabecular medullary sinus"')),
 au("seios-filtram", "The sponge-like sinuses <b>slow the lymph</b>, so their {{c1::macrophages}} can remove about 99% of foreign particles before it leaves",
    "V-pilar", "B4", "por que os seios filtram", 38, "lâmina 38 e Junqueira",
    extra="The sinuses are lined incompletely by endothelium and crossed by reticular cells.",
    itens=["L38", "F40p288", "F40p290"], lacuna=LAC('"lymph node sinuses slow lymph macrophages remove"')),
 S(1792240073969, "verde", "B4", "folículos no córtex externo", 36, "V-pilar: folículos do córtex externo (UC03 Imunologia 07)", ["L36", "F20p173"]),
 S(1792240074220, "azul", "B4", "B nos folículos", 36, "A-aula: B se localizam e proliferam nos folículos (UC03 Imunologia 07)", ["L36", "L39"]),
 S(1792240074794, "azul", "B4", "paracórtex", 37, "A-aula: paracórtex entre folículos e medula (UC03 Imunologia 07)", ["L37"]),
 S(1791625425583, "verde", "B4", "HEV no paracórtex", 37, "V-pilar: vênulas de endotélio alto no paracórtex (UC03 Imunologia 07; monitoria 14I)", ["L37", "F24p3", "F24p7"]),
 au("recirculacao", "Blood lymphocytes enter the paracortex through venules with a <b>cuboidal endothelium</b> and go back to the blood by lymph, a cycle called lymphocyte {{c1::recirculation}}",
    "A-aula", "B4", "recirculação de linfócitos", 37, "lâminas 4 e 37, Liao e Junqueira",
    extra="It lets lymphocytes stimulated in one node alert the whole immune system.",
    itens=["L37", "L4", "F20p174", "F40p290"], lacuna=LAC('"lymphocyte recirculation high endothelial venules"')),
 au("paracortex-t", "The deep cortex, or paracortex, has no nodules and holds mostly {{c1::T}} lymphocytes (T, thymus-derived), so it is <b>thymus-dependent</b>",
    "V-pilar", "B4", "paracórtex timo-dependente", 37, "lâminas 37 e 39, resumo, Liao e Junqueira",
    extra="The outer cortex, with its nodules, holds mostly B lymphocytes.",
    itens=["L37", "L39", "F1p5", "F20p172", "F20p173", "F40p285", "F40p288"], organizador=True, lacuna=LAC('"paracortex T lymphocytes thymus dependent"')),
 S(1792240076894, "azul", "B4", "medula do linfonodo", 38, "A-aula: medula com cordões e seios (UC03 Imunologia 07)", ["L38"]),
 S(1792240077144, "azul", "B4", "seios medulares e eferentes", 38, "A-aula: seios medulares comunicam com os eferentes (UC03 Imunologia 07)", ["L38"]),
 S(1792240077644, "azul", "B4", "cordões medulares", 38, "A-aula: cordões com linfócitos e plasmócitos (UC03 Imunologia 07)", ["L38", "F24p4"]),
 KH("ln-capsula", 1792624062658, "A-aula", "B4", "cápsula do linfonodo", 35, "IO do Kenhub", ["L35", "F19p11", "F24p4"]),
 KH("ln-cortex", 1792624062654, "V-pilar", "B4", "córtex do linfonodo", 35, "IO do Kenhub", ["L35", "F2p4", "F2p13", "F19p11", "F2p16"]),
 KH("ln-medula", 1792624062655, "V-pilar", "B4", "medula do linfonodo", 35, "IO do Kenhub", ["L35", "F2p4", "F2p13", "F19p11"], nome="Medula do linfonodo"),
 KH("ln-paracortex", 1792624062656, "V-pilar", "B4", "paracórtex", 37, "IO do Kenhub", ["L37", "F24p4"]),
 KH("ln-hilo", 1792624062657, "R-detalhe", "B4", "hilo do linfonodo", 35, "IO do Kenhub", ["L35"]),
 KH("seio-subcapsular", 1792624062661, "V-pilar", "B4", "seio subcapsular", 36, "IO do Kenhub", ["L36", "L40", "F2p1", "F2p3", "F19p11"]),
 KH("seio-trabecular", 1792624062662, "A-aula", "B4", "seio peritrabecular", 36, "IO do Kenhub", ["L36", "F2p2", "F2p3", "F19p11"]),
 KH("seios-medulares", 1792624062664, "A-aula", "B4", "seios medulares", 38, "IO do Kenhub", ["L38", "F24p4", "L18"]),
 KH("cordoes-medulares", 1792624062665, "A-aula", "B4", "cordões medulares", 38, "IO do Kenhub", ["L38", "F24p4"]),
 KH("aferente", 1792624062666, "A-aula", "B4", "vaso linfático aferente", 39, "IO do Kenhub", ["L39", "L33"]),
 KH("eferente", 1792624062667, "A-aula", "B4", "vasos linfáticos eferentes", 39, "IO do Kenhub", ["L39"]),
 KH("hev", 1792624062674, "V-pilar", "B4", "vênula de endotélio alto", 37, "IO do Kenhub", ["L37"], nome="Vênula de endotélio alto"),
 KH("manto", 1792624062673, "A-aula", "B4", "zona do manto", 36, "IO do Kenhub", ["L19", "F2p12"]),
 KH("dendriticas-foliculares", 1792624062671, "R-detalhe", "B4", "células dendríticas foliculares", 36, "IO do Kenhub", ["F40p287"]),

 # ───────── B5 · baço ─────────
 au("baco-funcao", "The spleen, the largest lymphoid organ and the only one placed in the <b>bloodstream</b>, filters the {{c1::blood}}, as lymph nodes filter the lymph",
    "V-pilar", "B5", "baço filtra o sangue", 42, "lâminas 42 e 43, resumo, monitoria (questão 9) e Junqueira",
    extra="It has no afferent lymphatics.",
    itens=["L42", "F1p7", "F24p2", "F24p6", "F40p290", "F20p177", "F40p292", "F20p178"], lacuna=LAC('"spleen filters blood bloodstream"')),
 S(1792240075796, "verde", "B5", "PALS", 43, "V-pilar: arteríola central envolta por PALS (UC03 Imunologia 07; monitoria 14J)", ["L43", "L44", "F24p3"]),
 S(1792240076044, "verde", "B5", "polpa branca", 43, "V-pilar: PALS e folículos formam a polpa branca (UC03 Imunologia 07)", ["L43", "F24p2"]),
 S(1792240076294, "azul", "B5", "T no PALS", 44, "A-aula: T na bainha periarteriolar (UC03 Imunologia 07)", ["L44", "F20p178"]),
 S(1792240076643, "azul", "B5", "B nos folículos do baço", 44, "A-aula: B nos folículos e zona marginal (UC03 Imunologia 07)", ["L44"]),
 S(1792240072970, "azul", "B5", "zona marginal", 44, "A-aula: zona marginal entre as polpas (UC03 Imunologia 07; simulado 23)", ["L44", "F2p12", "F40p294"]),
 S(1792240077895, "azul", "B5", "sinusoides na polpa vermelha", 45, "A-aula: sinusoides esplênicos da polpa vermelha (UC03 Imunologia 07)", ["L45", "F17p1"]),
 au("hemocaterese", "Old red blood cells, too stiff to squeeze through the slits of the <b>splenic sinusoids</b>, are eaten by macrophages of the {{c1::splenic cords}}",
    "V-pilar", "B5", "hemocaterese", 45, "lâmina 45, resumo, monitoria (questões 9, 10 e 14K) e Junqueira",
    extra="This destruction of aged red cells is hemocatheresis, and the cords are also called cords of Billroth.",
    itens=["L45", "F1p7", "F24p2", "F24p6", "F24p7", "F5p4", "F40p294", "F40p295"], lacuna=LAC('"hemocatheresis splenic cords macrophages old red cells"')),
 au("sinusoide-parede", "The wall of the splenic sinusoids is {{c1::discontinuous}}, with slits between its endothelial cells and an incomplete <b>basal lamina</b>, so only deformable red cells squeeze through",
    "V-pilar", "B5", "parede do sinusoide esplênico", 45, "P4 e Junqueira",
    extra="A continuous endothelium with a reinforced basal lamina is the wrong description of splenic sinusoids.",
    itens=["F17p1", "F16p2", "F40p294"], lacuna=LAC('"splenic sinusoid discontinuous wall incomplete basal lamina"')),
 au("circulacao-aberta", "In the human spleen, blood from the penicillar arterioles is thought to pour into the cords before entering the sinusoids, an {{c1::open}} <b>circulation</b>",
    "R-detalhe", "B5", "circulação aberta", 44, "lâminas 44 e 45, Liao e Junqueira",
    extra="If the capillaries opened straight into the sinusoids, the circulation would be closed.",
    itens=["L44", "L45", "F20p179", "F40p293"], lacuna=LAC('"spleen open closed circulation penicillar"')),
 au("baco-imagem", FIG("hi10-baco.png") + "This lymphoid nodule has a small artery in an eccentric position, the <b>central artery</b>, so the organ is the {{c1::spleen}}",
    "V-pilar", "B5", "baço na imagem", 48, "lâmina 48, simulado (questões 4, 13, 16, 19, 21 e 22) e P4",
    extra="The artery is called central even when it is off-center, and P4 says it is exclusive to the spleen.",
    itens=["L48", "F2p2", "F2p6", "F2p8", "F2p9", "F2p10", "F2p11", "F2p15", "F16p2", "F17p1", "F17p8"], organizador=True, lacuna=LAC('"spleen central artery nodule image"')),
 au("diagnostico-org", ORG("<b>Lymphoid organ</b> by its exclusive finding:<br><br>Hassall corpuscles in the medulla: {{c1::thymus}}<br>A sinus just under the capsule: {{c1::lymph node}}<br>Lymphoid nodules with a central artery: {{c1::spleen}}"),
    "V-pilar", "B5", "diagnóstico do órgão", 48, "lâminas 32, 40 e 48, simulado e P4", organizador=True,
    extra="Each slide asks first which organ it is, so look for these three findings.",
    itens=["L32", "L40", "L48", "F2p14", "F2p15", "F2p16", "F16p4", "F24p7"], lacuna=LAC('"Hassall subcapsular sinus central artery organ diagnosis"')),
 KH("polpa-vermelha", 1792591018111, "V-pilar", "B5", "polpa vermelha", 43, "IO do Kenhub", ["L43", "F2p8", "F2p9", "F19p11"]),
 KH("polpa-branca", 1792591018112, "V-pilar", "B5", "polpa branca", 43, "IO do Kenhub", ["L43", "F2p8", "F2p9", "F19p11"]),
 KH("cordoes", 1792591018113, "A-aula", "B5", "cordões esplênicos", 45, "IO do Kenhub", ["L45"]),
 KH("sinusoides", 1792591018114, "A-aula", "B5", "sinusoides esplênicos", 45, "IO do Kenhub", ["L45"]),
 KH("pals", 1792591018115, "V-pilar", "B5", "bainha linfática periarterial", 44, "IO do Kenhub", ["L44"]),
 KH("nodulo-esplenico", 1792591018116, "A-aula", "B5", "nódulo linfático esplênico", 43, "IO do Kenhub", ["L43", "F24p5"], nome="Nódulo linfático esplênico"),
 KH("centro-germinativo", 1792591018117, "A-aula", "B5", "centro germinativo", 19, "IO do Kenhub", ["L19", "F24p5"]),
 KH("manto-baco", 1792591018118, "R-detalhe", "B5", "zona do manto do nódulo esplênico", 44, "IO do Kenhub", ["F24p5"], nome="Zona do manto do nódulo esplênico"),
 KH("zona-marginal", 1792591018119, "A-aula", "B5", "zona marginal", 44, "IO do Kenhub", ["L44", "F2p12"]),
 KH("seio-marginal", 1792591018120, "R-detalhe", "B5", "seio da zona marginal", 44, "IO do Kenhub", ["L44"]),
 KH("arteriola-central", 1792591018121, "V-pilar", "B5", "arteríola central", 44, "IO do Kenhub", ["L44", "F24p5", "F19p11"]),
 KH("penicilada", 1792591018122, "A-aula", "B5", "arteríola penicilada", 44, "IO do Kenhub", ["L44", "F19p11"]),
 KH("bainha-penicilada", 1792591018123, "R-detalhe", "B5", "bainha de macrófagos da arteríola penicilada", 44, "IO do Kenhub (P4 cobra a bainha)", ["L44", "F40p293"]),
 KH("veia-polpa", 1792591018124, "R-detalhe", "B5", "veia da polpa vermelha", 44, "IO do Kenhub", ["L44"]),
 KH("circ-fechada", 1792591018125, "R-detalhe", "B5", "circulação fechada", 45, "IO do Kenhub", ["L45"]),
 KH("circ-aberta", 1792591018126, "R-detalhe", "B5", "circulação aberta", 45, "IO do Kenhub", ["L45"]),
 KH("trabecula-baco", 1792591018097, "A-aula", "B5", "trabécula esplênica", 43, "IO do Kenhub", ["L43"], nome="Trabécula esplênica"),
 KH("capsula-baco", 1792591018109, "A-aula", "B5", "cápsula do baço", 43, "IO do Kenhub", ["L43"]),
 KH("arteria-trabecular", 1792591018110, "R-detalhe", "B5", "artéria trabecular", 44, "IO do Kenhub", ["L44"]),
 S(1794831638596, "azul", "B5", "baço é o maior órgão linfoide", 42, "A-aula: o maior órgão linfoide secundário (Anatomia 05)", ["L42"]),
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
 "trabeculas": "ganho: o IO do Kenhub mostra a trabécula do baço; este cobra a trabécula do linfonodo, que o laminário pede",
 "paracortex-t": "ganho: a cópia viva define a posição do paracórtex; este cobra qual linfócito ocupa cada zona",
 "baco-funcao": "ganho: a cópia associada cobra que os antígenos entram pelos aferentes do linfonodo; este cobra que o baço não os tem",
 "barreira-hematotimica": "ganho: a cópia viva cobra o córtex como lugar dos T imaturos; este cobra que a barreira só existe ali",
 "baco-imagem": "ganho: o organizador cobra o achado de cada órgão; este o reconhece na imagem do simulado",
 "timo-lobulos": "ganho: a cópia viva cobra a medula pelos T maduros; este cobra por que os lóbulos são incompletos",
 "timo-celulas": "ganho: o outro card nomeia as células reticulares epiteliais pela função; este as reconhece na imagem do simulado, com o Hassall e o timócito",
 "diagnostico-org": "ganho: o card de imagem reconhece o baço; este junta o achado exclusivo de cada órgão, que é a primeira pergunta de cada lâmina",
}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "hi10-timo-celulas.png": "simulado questão 1: medula do timo com linhas numeradas no corpúsculo de Hassall (1), timócito (2) e célula reticular epitelial (3)",
 "hi10-timo-idoso.png": "lâmina 31: timo de idoso com cordões de parênquima entre adipócitos, recortado sem o título e com o rótulo Adipócitos apagado",
 "hi10-trabeculas.png": "lâmina 35: esquema do linfonodo com cápsula, trabéculas radiais (seta amarela numa delas), vasos aferentes e eferentes, recortado sem o texto da lâmina",
 "hi10-baco.png": "simulado questão 4: nódulo linfático do baço com a artéria central excêntrica marcada por uma seta amarela",
}
REVISAO = {}
ESCOPO = {"objetivo": "Histologia do sistema linfático: linfócitos B, T e NK; tecido linfoide frouxo, denso e nodular, nódulos e MALT; timo, linfonodo e baço, sua estrutura, função e diagnóstico na lâmina.", "centrais": [["defesa", "humoral-celular", "plasmocito", "linfocitos-t-org"], ["tecido linfoide", "arranjos-org", "centro-germinativo"], ["timo", "timo-estroma", "barreira-hematotimica"], ["linfonodo", "linfa-trajeto", "paracortex-t"], ["baço", "hemocaterese", "diagnostico-org"]], "exemplos": ["involução do timo", "hemácias velhas no baço"], "outras_aulas": ["imunologia (UC03)", "anatomia dos linfonodos e do baço (janela C)", "vasos linfáticos (aula 08)"]}
ESCOPO["centrais"].append(["núcleo verde: características e reconhecimento cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
