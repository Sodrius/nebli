# Especificação — 01 Tecidos epiteliais (UC02 P1, Histologia; 138 lâminas). Pipeline v20.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (Kenhub IO, kh) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar, acervo, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {
 "ak1488502349621": {"Text": "tirei o negrito de dentro das duas lacunas (gate de forma: destaque não fica dentro da lacuna); texto e lacunas iguais",
                      "Extra": "crédito da foto retirado de baixo da figura (gate de imagem: fonte embaixo distrai); figura mantida"},
 "ak1488502381083": {"Text": "reduzi o negrito de duas frases inteiras para o termo que situa (células basais), como Davi pede (excesso de negrito); pergunta e resposta iguais",
                      "Extra": "crédito da foto retirado de baixo da figura; figura mantida"},
 "ak1488502387243": {"Extra": "retirei a figura, que é a mesma do card do hemidesmossomo (Davi: não repetir figura entre cards); a linha sobre Ca2+ ficou"},
 "ak1523305751823": {"Extra": "crédito da foto retirado de baixo da figura; texto sobre as glândulas de Meibomius mantido"},
 "ak1523305593012": {"Extra": "crédito da foto retirado de baixo da figura; a nota sobre sudoríparas apócrinas segue no verso"},
 "ak1468250262595": {"Extra": "crédito da foto retirado de baixo da figura, se houver; conteúdo igual"},
}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-hi01-20261116a"
SHORT = "hi01"
LESSON = "2026-uc02-histologia-01-tecidos-epiteliais"
DECK = "NEBLI::UC02::P1::Histologia::01 Tecidos epiteliais"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 16/11/2026"
IMGS = ("hi01-polaridade-intestino.png", "hi01-epitelio-respiratorio-celulas.png", "hi01-membrana-basal-pas-rim.png", "hi01-pas-he-colon.png",
        "hi01-id-pseudoestratificado.png", "hi01-id-endotelio.png", "hi01-queratinizado.png", "hi01-id-nao-queratinizado.png", "hi01-id-transicao.png",
        "hi01-tubulo-mucoso-esofago.png", "hi01-serosa-basofilia.png", "hi01-id-mista.png", "hi01-id-ducto.png", "hi01-centroacinar.png",
        "hi01-id-tireoide.png", "hi01-id-ilhota.png", "hi01-tipos-glandula-exocrina.png", "hi01-simples-composta.png", "hi01-juncoes-esquema.png",
        "hi01-trans-paracelular.png", "hi01-zonula-oclusao-proteinas.png", "hi01-lamina-propria.png", "hi01-lamina-basal-camadas.png",
        "hi01-papilas.png", "hi01-nome-epitelio.png", "hi01-nucleos-forma.png", "hi01-pavimentoso-simples.png", "hi01-cubico-simples.png",
        "hi01-colunar-simples.png", "hi01-estratificado-camadas.png", "hi01-pseudoestratificado-esquema.png", "hi01-vilo-microvilo.png",
        "hi01-estereocilios.png", "hi01-mamaria-secrecao.png", "hi01-cordonal-folicular.png", "hi01-colunar-ciliado.png", "hi01-estratificado-cubico.png", "hi01-tipos-compostas-recorte.png", "hi01-celula-serosa-desenho.png", "hi01-microvilos-me.png")
MEDIA = {n: f"img/{n}" for n in IMGS}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: f'<br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
BUSCA = ("Três caminhos (16/11/2026): seções de recurso do AnKing (busca/secoes: B&B Epithelial_Cells e Extra, FirstAid Epithelial_cell_junctions, "
         "FirstAid Cilia_structure, FirstAid Skin_Layers_&_Glands, B&B Salivary_Glands, Physeo Cell_Structure); palavra-chave em AnKing e Referências "
         "Externas (busca/anking.txt: junções, lâmina basal, microvilo, cílio, classificação, endotélio/mesotélio, glândulas, endócrinas, serosa/mucosa, "
         "neuroepitélio); significado em todos os acervos, inclusive NEBLI-vivo (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1553997217910, "MCAT de identificação (simples pavimentoso): figura de 269×92 px, ilegível a 390 px; o IO do Kenhub e a micrografia do simulado ensinam o mesmo"),
 (1554002509530, "MCAT de identificação (simples cúbico): figura de 239×95 px, ilegível no celular"),
 (1554002532174, "MCAT de identificação (simples colunar): figura de 241 px de largura"),
 (1554002560847, "MCAT de identificação (pseudoestratificado): figura de 246 px de largura"),
 (1554002592425, "MCAT de identificação (estratificado pavimentoso): figura de 241 px de largura"),
 (1554002615621, "MCAT de identificação (estratificado cúbico): figura de 243 px de largura"),
 (1554002638271, "MCAT de identificação (estratificado colunar): figura de 246 px de largura"),
 (1554002654867, "MCAT de identificação (transição): figura de 243 px de largura"),
 (1488502345775, "pergunta da junção aderente: repete ak 1488502349621, que diz o mesmo (cinturão de actina por caderinas)"),
 (1488502353724, "pergunta do desmossomo: repete a cópia NEBLI 1794532768208 (desmossomo liga filamento intermediário por caderinas)"),
 (1488502372834, "pergunta da junção comunicante: repete a cópia NEBLI 1794534410309 (conexons)"),
 (1556478998646, "MCAT gap junction: repete a cópia 1794534410309 e o card de junções da aula"),
 (1523305699223, "mamária apócrina (AnKing): repete o autoral mamaria-merocrina-apocrina, que diz o mesmo e acrescenta a via das proteínas"),
 (1792603707054, "Kenhub 'Cílios': é a pestana do olho (palavra homônima), não o cílio epitelial"),
 (1792624062689, "Kenhub 'Camadas da lâmina basal': fibras anulares do sinusoide do baço, não a lâmina basal do epitélio"),
 (1792603707016, "Kenhub 'Epitélio escamoso estratificado': mesma figura da pele que o IO do queratinizado (1792603707050); evitar figura repetida"),
 (1701104515391, "Histology (Junqueira em inglês): parágrafo longo com 5 lacunas; o autoral tecidos-basicos-org ensina o mesmo em 3 lacunas"),
]
FORA_DO_RECORTE = [
 "Carcinoma, adenocarcinoma e invasão da membrana basal: aula 05 Interação epitélio-conjuntivo (metástase).",
 "Fisiologia da saliva e dos ductos salivares: UC08 (aula da cavidade oral e glândulas salivares).",
 "Célula esteroidogênica: adrenal e gônadas (UC de endócrino).",
]
L = LESSON
_COR = {"V": "verde", "A": "azul", "R": "rosa"}


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    c = acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
    if not c.get("itens"):
        c["itens"] = list(kw.get("itens", []))
    return c


def KH(key, nid, cod, bloco, alvo, slide, motivo, itens):
    """IO do Kenhub; se já tem cópia NEBLI viva, entra por associação, sem duplicar."""
    vivas = _call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}" -"tag:NEBLI::retirado::*" -"tag:NEBLI::run::{RUN_ID}"')
    if vivas:
        return sh(vivas[0], _COR[cod[0]], bloco, alvo, slide, motivo + "; a nota já é de outra aula e entra aqui por associação", itens=list(itens))
    return kh("kh-" + key, nid, cod, bloco, alvo, slide, motivo, itens=list(itens))


CARDS = [
 # ───────── B1 · tecido: conceitos ─────────
 au("tecidos-basicos-org", ORG("<b>Basic tissues</b> other than epithelium, by what defines them:<br><br>Cells scattered in an abundant matrix they produce: {{c1::connective}}<br>Elongated cells able to shorten: {{c1::muscle}}<br>Cells with long processes that carry impulses: {{c1::nervous}}"),
    "A-aula", "B1", "os quatro tecidos básicos", 4, "classificação da aula que nenhum card de acervo traz em até 3 lacunas",
    extra="The fourth, epithelium, is polyhedral cells joined side by side with almost no matrix.<br>Every organ is built from these four.",
    itens=["L4", "F5p7", "F39p86"], organizador=True,
    lacuna='busquei "four basic tissue types" e "connective muscle nervous tissue" no AnKing, MCAT e Histology: o Histology 1701104515391 tem 5 lacunas num parágrafo, o MCAT 1554002705124 só lista exemplos de conjuntivo'),
 au("parenquima-estroma", "In an organ, the cells that perform its specific function form the {{c1::parenchyma}}, and the supporting connective tissue carrying vessels and nerves forms the {{c1::stroma}}",
    "A-aula", "B1", "parênquima × estroma", 4, "item da aula sem card de acervo curto",
    extra="In glands the epithelium is the parenchyma.<br>The stroma brings blood supply, which the avascular epithelium lacks.",
    itens=["L4b", "F5p7", "F39p86"],
    lacuna='busquei "parenchyma stroma" no AnKing e acervos: o Histology 1701104617119 é parágrafo longo, o NEBLI vivo 1794420111381 fala de tumor'),
 au("origem-tres-folhetos", ORG("<b>Germ-layer origin</b> of epithelia, which are defined by arrangement, not origin:<br><br>Epidermis and glands of the skin: {{c1::ectoderm}}<br>Lining of the gut and airways: {{c1::endoderm}}<br>Endothelium and kidney tubules: {{c1::mesoderm}}"),
    "A-aula", "B1", "origem embriológica mista", 7, "item da aula e da V/F (L88 d, c) sem card de acervo que una os três folhetos",
    extra="One germ layer gives rise to several tissues, never to just one.",
    itens=["L5", "L7", "L88", "F19p49"], organizador=True,
    lacuna='busquei "epithelium derives from all three germ layers" por significado e "ectoderm endoderm mesoderm epithelium" por palavra: os cards do AnKing dão a origem órgão a órgão (endoderma do tubo digestivo), nenhum diz que o epitélio vem dos três'),

 # ───────── B2 · definição e funções ─────────
 au("folheto-epitelial-barreira", "Epithelium lines every body surface, cavity and duct, so anything entering or leaving the body must cross an {{c1::epithelial}} sheet",
    "V-pilar", "B2", "definição e função de barreira", 10, "item central da aula sem card de acervo",
    extra="The only free surface without epithelium is articular cartilage.<br>Epithelium also forms the secretory parenchyma of glands.",
    itens=["L8", "L9", "L10", "F19p50", "F39p86", "F8p2a", "F9p4"],
    lacuna='busquei "epithelial tissue covers surfaces" e "everything entering the body crosses epithelium" em todos os acervos: o MCAT 1554003098224 tem lacunas longas de 8 palavras e não traz a ideia de barreira'),
 au("funcoes-epitelio-org", ORG("<b>Epithelial functions</b> besides covering and protection:<br><br>Enterocytes taking up nutrients: {{c1::absorption}}<br>Gland cells releasing their products: {{c1::secretion}}<br>Receptor cells of taste, smell and hearing: {{c1::sensory perception}}"),
    "A-aula", "B2", "funções do epitélio", 11, "lista da aula (L9–L17) sem card de acervo",
    extra="Myoepithelial cells add contraction, squeezing gland secretions out.",
    itens=["L11", "L15", "F19p51", "F19p52"], organizador=True,
    lacuna='busquei "functions of epithelium absorption secretion" em todos os acervos: só o Histology 1701104906378, parágrafo com várias lacunas e sem percepção sensorial'),
 sh(1790980910107, "azul", "B2", "vilosidades e microvilosidades no intestino", 12, "A-aula: cópia NEBLI viva (UC08 intestinos) que diz como a absorção ganha área", itens=["L12"]),
 sh(1791147098269, "azul", "B2", "escada mucociliar", 13, "A-aula: cópia NEBLI viva (UC03 mucosas) do batimento ciliar que leva o muco", itens=["L13", "L59"]),
 au("trans-paracelular", "Solutes cross an epithelium either through the cells, the {{c1::transcellular}} route, or between them, the {{c1::paracellular}} route, which the tight junction controls",
    "A-aula", "B2", "vias transcelular × paracelular", 14, "item da lâmina 14 sem card de acervo que nomeie as duas vias",
    extra="The transcellular route needs transporters on both membrane domains." + IMG("hi01-trans-paracelular.png"),
    itens=["L14", "F19p51"],
    lacuna='busquei "transcellular paracellular" no AnKing e externos: o Histology 1701109232803 é parágrafo longo; o AnKing só pergunta qual junção bloqueia a via paracelular'),
 au("neuroepitelio", "Epithelial cells that transduce taste, smell or sound, as in taste buds, olfactory mucosa and inner-ear hair cells, are {{c1::neuroepithelial}} cells",
    "R-detalhe", "B2", "células neuroepiteliais", 16, "item da lâmina 15–16 sem card de acervo",
    extra="They are epithelial in origin but pass a signal to sensory nerve fibers, which is why epithelium also counts as a sense organ.",
    itens=["L15", "L16", "F39p96"],
    lacuna='busquei "neuroepithelial cells" e "olfactory epithelium" no AnKing, MCAT, Histology e Kenhub: o MCAT 1560656678967 define o epitélio olfatório sem o conceito de neuroepitélio'),
 sh(1791023355944, "azul", "B2", "células mioepiteliais", 17, "A-aula: cópia NEBLI viva (UC08 glândulas salivares) da célula contrátil em volta do ácino", itens=["L17", "L124"]),

 # ───────── B3 · junções e polaridade ─────────
 au("juncoes-funcao-org", ORG("<b>Cell junctions</b> by what they do:<br><br>Hold cells together against pulling: {{c1::anchoring}} junctions<br>Seal the space between neighbor cells: {{c1::occluding}} junctions<br>Open channels between neighbor cytoplasms: {{c1::communicating}} junctions"),
    "V-pilar", "B3", "classes funcionais de junção", 18, "classificação da lâmina 18 sem card de acervo em 3 lacunas",
    extra="Tight junctions are occluding, gap junctions communicating.<br>Desmosomes anchor but do not seal, which a P2 question tests." + IMG("hi01-juncoes-esquema.png"),
    itens=["L18", "F19p53", "F39p89", "F12p2", "F8p3b"], organizador=True,
    lacuna='busquei "anchoring occluding communicating junctions" por palavra e significado: o MCAT 1556479487688 só define ancoragem; nenhum card separa as três classes'),
 K(1488502349621, "A-aula", "B3", "junção aderente", 20, "zônula de adesão com actina e caderinas", itens=["L20", "L21"],
   fields_override={"Text": '<b>Adherens junctions</b> form a "belt" that <i>connects</i> {{c1::actin}} cytoskeletons of adjacent cells via {{c2::cadherins}}'}),
 sh(1794532768208, "azul", "B3", "desmossomo", 22, "A-aula: cópia NEBLI viva (UC01 citoesqueleto) do desmossomo com queratina e caderinas", itens=["L20", "L22", "F39p89"]),
 sh(1794532769785, "azul", "B3", "citoqueratina no epitélio", 22, "A-aula: cópia NEBLI viva (UC01) do filamento intermediário que o desmossomo prende", itens=["L22", "F39p105"]),
 K(1488502365775, "A-aula", "B3", "caderina dependente de Ca2+", 20, "adesão célula-célula depende de cálcio", itens=["L20b", "F39p88"]),
 K(1488502381083, "A-aula", "B3", "hemidesmossomo", 22, "hemidesmossomo ancora a base na membrana basal", itens=["L20", "L22", "L37"],
   fields_override={"Text": "Which <u>epithelial cell junction</u> connects keratin in <b>basal cells</b> to the underlying basement membrane?<br><br>{{c1::Hemidesmosomes}}"}),
 K(1488502387243, "A-aula", "B3", "integrina do hemidesmossomo", 22, "integrina liga laminina e colágeno da lâmina basal", itens=["L20b", "F39p90"],
   fields_override={"Extra": "*<i>Not</i> Ca<sup>2+</sup> dependent (vs. cadherins in desmosomes and adherens junctions)"}),
 au("complexo-unitivo", "At the apex of an epithelial cell, the tight junction and the adherens junction just below it encircle the cell as belts and together form the {{c1::junctional complex}}",
    "A-aula", "B3", "complexo unitivo", 21, "item da lâmina 21 sem card de acervo",
    extra="Seen by light microscopy as the terminal bar.<br>Desmosomes below are spots (maculae), never belts.",
    itens=["L21", "F39p89", "F19p54"],
    lacuna='busquei "junctional complex" e "terminal bar" no AnKing e externos: o Histology 1701109080567 descreve a ordem num parágrafo de 6 lacunas'),
 K(1488502337028, "V-pilar", "B3", "junção oclusiva bloqueia via paracelular", 29, "função da zônula de oclusão", itens=["L14", "L29", "F8p3b", "F9p4"]),
 K(1488502340989, "A-aula", "B3", "claudinas e ocludinas", 29, "proteínas da zônula de oclusão", itens=["L29"]),
 au("oclusao-permeabilidade", "Tight junctions with many rows of fused membrane let almost nothing pass between cells, as in the {{c1::urinary bladder}}, while the few rows of the proximal tubule leave it leaky",
    "R-detalhe", "B3", "permeabilidade da zônula de oclusão", 29, "ponto do Junqueira (p. 89) sem card de acervo",
    extra="The bladder must not reabsorb urine; the proximal tubule reabsorbs water and salt between cells.",
    itens=["F39p89"],
    lacuna='busquei "tight junction strands permeability leaky tight epithelium" em todos os acervos: nenhum card liga o número de fileiras à permeabilidade'),
 sh(1794602645359, "azul", "B3", "zônula de oclusão separa domínios", 46, "A-aula: cópia NEBLI viva (UC01 membrana) da cerca que separa apical de basolateral", itens=["L46", "F39p100", "F19p54"]),
 sh(1794534410309, "azul", "B3", "junção comunicante e conexons", 18, "A-aula: cópia NEBLI viva (UC01 sinapse) da junção comunicante", itens=["L18", "F39p90", "F39p91", "F5p9"]),
 au("polaridade-intestino", "In the intestinal lining, goblet cells release mucus at the apex into the lumen, whereas {{c1::enteroendocrine}} cells release hormone at the base toward the capillaries",
    "A-aula", "B3", "polaridade da secreção", 24, "contraste das lâminas 23–27 sem card de acervo",
    extra="The granules gather at the pole that faces the destination of the product." + IMG("hi01-polaridade-intestino.png"),
    itens=["L24", "L27"],
    lacuna='busquei "enteroendocrine basal secretion" e "goblet apical secretion polarity" por palavra e significado: o AnKing não contrasta os dois polos'),
 au("respiratorio-celulas-org", ORG("<b>Respiratory epithelium</b> cells:<br><br>Beat the mucus toward the pharynx: {{c1::ciliated}} cells<br>Secrete the mucus: {{c1::goblet}} cells<br>Short stem cells that never reach the surface: {{c1::basal}} cells"),
    "A-aula", "B3", "tipos celulares do epitélio respiratório", 28, "figura da lâmina 28 sem card de acervo",
    extra="Brush cells, neuroendocrine (Kulchitsky) cells and intraepithelial lymphocytes are also present." + IMG("hi01-epitelio-respiratorio-celulas.png"),
    itens=["L28", "F39p93"], organizador=True,
    lacuna='busquei "respiratory epithelium cell types basal cells goblet ciliated" nos acervos: o Kenhub tem o IO do epitélio da traqueia, nenhum card lista os tipos celulares'),
 au("perfringens-claudina", "<i>Clostridium perfringens</i> enterotoxin binds the {{c1::claudins}} of tight junctions, opening the paracellular route so fluid pours into the gut lumen",
    "R-detalhe", "B3x", "patógeno que abre a zônula de oclusão", 30, "exemplo das lâminas 30–31; mostra por que a vedação importa",
    extra="<i>H. pylori</i> does the same in the stomach: CagA binds ZO-1 and JAM and disrupts the barrier." + IMG("hi01-zonula-oclusao-proteinas.png"),
    itens=["L30", "L31"], duplicacao_ok="ganho: claudinas aqui como alvo de uma toxina que abre a via paracelular; o card AnKing 1488502340989 só nomeia as proteínas",
    lacuna='busquei "Clostridium perfringens enterotoxin claudin" e "Helicobacter CagA ZO-1": os cards do AnKing sobre C. perfringens falam de gangrena e alfa-toxina'),

 # ───────── B4 · lâmina basal, avascularidade ─────────
 au("lamina-propria", "Under the epithelium of hollow organs lies a layer of loose connective tissue called the {{c1::lamina propria}}, not to be confused with the basal lamina that the epithelium secretes",
    "A-aula", "B4", "lâmina própria × lâmina basal", 32, "contraste das lâminas 32–33 sem card de acervo",
    extra="Lamina propria is a tissue with cells and vessels; the basal lamina is a 20 to 100 nm sheet seen only by electron microscopy." + IMG("hi01-lamina-propria.png"),
    itens=["L32", "F5p8", "F39p87"],
    lacuna='busquei "lamina propria" no AnKing e externos: o NEBLI vivo 1791023356892 descreve a lâmina própria do estômago, sem o contraste com a lâmina basal'),
 K(1468250262595, "V-pilar", "B4", "colágeno IV da membrana basal", 34, "componente principal da lâmina basal", itens=["L34", "F19p55"]),
 au("lamina-basal-org", ORG("<b>Molecules anchoring the epithelium</b>:<br><br>Glycoprotein linking the basal lamina to cell integrins: {{c1::laminin}}<br>Anchoring fibrils tying the basal lamina to connective tissue: type {{c1::VII}} collagen<br>Fibers of the reticular lamina: type {{c1::III}} collagen"),
    "A-aula", "B4", "componentes da lâmina basal e da reticular", 34, "lista da lâmina 34/41 e do Liao sem card de acervo em 3 lacunas",
    extra="Type IV collagen forms the network of the basal lamina itself.<br>Each layer is tied to the next by a specific molecule." + IMG("hi01-lamina-basal-camadas.png"),
    itens=["L34", "L41", "F19p55", "F39p87"], organizador=True,
    lacuna='busquei "laminin basal lamina", "type VII collagen anchoring fibrils", "reticular lamina type III": o Histology 1701108176024 tem 4 lacunas num parágrafo; o AnKing só traz o colágeno IV'),
 au("membrana-basal-luz", "Seen by light microscopy and stained by PAS, the <b>basement membrane</b> is the basal lamina plus a {{c1::reticular lamina}} of fibers from the connective tissue",
    "V-prova", "B4", "membrana basal = lâmina basal + reticular", 36, "item das lâminas 36–38, da P2 e do simulado Q30 sem card de acervo",
    extra="Where two epithelia meet, as in the glomerulus and alveolus, it is two fused basal laminae instead." + IMG("hi01-membrana-basal-pas-rim.png"),
    itens=["L36", "L38", "F32p16", "F32p21", "F8p3b", "F9p4", "F39p88"],
    lacuna='busquei "basement membrane basal lamina reticular lamina" nos acervos: o Histology 1701107467051 é parágrafo de várias lacunas; nenhum card curto define a membrana basal vista ao microscópio de luz'),
 au("pas-membrana-muco", "PAS stains carbohydrate-rich material magenta, so in colon glands it marks goblet-cell mucus and the {{c1::basement membrane}}, both pale in hematoxylin and eosin",
    "A-aula", "B4", "PAS × HE", 39, "comparação da lâmina 39 sem card de acervo",
    extra="Mucus and the basement membrane are rich in glycoproteins, which take neither hematoxylin nor eosin well." + IMG("hi01-pas-he-colon.png"),
    itens=["L39"],
    lacuna='busquei "PAS stain basement membrane mucus": o AnKing 1474253775264 usa o PAS para glicogênio, sem membrana basal nem muco'),
 au("lamina-basal-funcoes-org", ORG("<b>Basal lamina</b> functions:<br><br>Holding back plasma proteins in the kidney glomerulus: {{c1::filtration}}<br>Track along which cells crawl during repair: support for {{c1::migration}}<br>Binding growth factors that act on the epithelium: control of {{c1::proliferation}}"),
    "A-aula", "B4", "funções da lâmina basal", 40, "lista da lâmina 40 sem card de acervo",
    extra="It also anchors the epithelium to connective tissue and orients cell polarity.",
    itens=["L40", "F39p88"], organizador=True,
    lacuna='busquei "functions of basement membrane filtration migration": o Histology 1701108389940 é parágrafo de muitas lacunas'),
 KH("membrana-basal-epiderme", 1792624062370, "A-aula", "B4", "membrana basal da epiderme", 37, "IO do Kenhub da membrana basal na pele", itens=["L36", "L37"]),
 au("avascular-difusao", "Epithelium has no blood vessels, so its cells live on nutrients that {{c1::diffuse}} from capillaries of the underlying connective tissue across the basal lamina",
    "V-prova", "B4", "avascularidade", 44, "característica definidora cobrada em prova (q-0273, P2) sem card de acervo",
    extra="So the basal layer is the best fed and epithelial thickness is limited.<br>A rare exception is the stria vascularis of the inner ear.",
    itens=["L44", "L45", "Q0273", "F39p100", "F8p2a", "F9p4", "L88"],
    lacuna='busquei "epithelium avascular diffusion" e "epithelium no blood vessels" em todos os acervos: o Histology 1701105475990 é parágrafo longo; o AnKing não tem o fato'),
 au("matriz-escassa", "Epithelial cells adhere directly to one another through junctions, so epithelium has very little {{c1::extracellular matrix}}, unlike connective tissue",
    "V-prova", "B4", "matriz escassa", 43, "característica definidora cobrada em prova (V/F) sem card de acervo",
    extra="This is why the P2 marks 'abundant matrix' as false.",
    itens=["L43", "L88", "F8p2a", "F9p4", "F5p8"],
    lacuna='busquei "epithelium little extracellular matrix" em todos os acervos: o Histology 1701104848503 traz isso num parágrafo de 5 lacunas'),
 K(1496164062309, "A-aula", "B4", "polaridade basal-apical", 46, "camadas normais têm polaridade da base ao ápice", itens=["L46", "F19p54"]),
 au("papilas", "Where epithelium suffers friction, as in skin and gums, connective tissue {{c1::papillae}} push into it, enlarging the contact area for anchoring and nourishment",
    "R-detalhe", "B4", "papilas do conjuntivo", 85, "ponto do resumo de veterano e do Junqueira sem card de acervo",
    extra="More contact surface means firmer attachment and shorter diffusion to the deep cells." + IMG("hi01-papilas.png"),
    itens=["F5p13", "F39p99"],
    lacuna='busquei "dermal papillae epithelium" e "connective tissue papillae": os cards falam de papilas da língua (gustativas), não da interface epitélio-conjuntivo'),

 # ───────── B5 · especializações apicais ─────────
 KH("microvilosidades", 1792603707029, "A-aula", "B5", "microvilosidades", 49, "IO do Kenhub do microvilo", itens=["L48", "L49", "L50"]),
 sh(1790980912831, "azul", "B5", "vilina no microvilo", 49, "A-aula: cópia NEBLI viva (UC01 citoesqueleto) do feixe de actina do microvilo", itens=["L49"]),
 sh(1794532779060, "azul", "B5", "miosina I e trama terminal", 49, "A-aula: cópia NEBLI viva (UC01) da ancoragem do microvilo na trama terminal", itens=["L49", "F39p91"]),
 sh(1791023296668, "azul", "B5", "borda em escova", 50, "A-aula: cópia NEBLI viva (UC08 intestinos) da borda em escova", itens=["L50", "F39p92"]),
 au("vilo-microvilo", "Folds of epithelium over lamina propria that enlarge the gut surface are {{c1::villi}}, while actin-cored projections of one cell's apical membrane are {{c1::microvilli}}",
    "V-prova", "B5", "vilo × microvilo", 51, "questão 9 do simulado e lâmina 51 sem card de acervo que contraste",
    extra="Villi belong to the tissue, microvilli to the cell: two scales of surface gain." + IMG("hi01-vilo-microvilo.png"),
    itens=["L51", "F32p5", "F32p17"],
    lacuna='busquei "villi versus microvilli" nos acervos: o MCAT 1556166448314 e o NEBLI vivo 1790980910107 citam os dois sem dizer o que diferencia'),
 au("estereocilios", "Unlike true cilia, <b>stereocilia</b> are long, branched, immotile projections with an {{c1::actin}} core, found in the epididymis and the inner-ear hair cells",
    "A-aula", "B5", "estereocílios", 52, "item da lâmina 52 sem card de acervo que diga o que são",
    extra="They enlarge the surface for absorption in the epididymis; in the ear they act as mechanosensors." + IMG("hi01-estereocilios.png"),
    itens=["L52", "F39p92", "F19p56"],
    lacuna='busquei "stereocilia actin immotile epididymis" no AnKing e externos: o AnKing 1480908483853 só localiza estereocílios nas células ciliadas da orelha'),
 KH("estereocilios", 1792624062711, "A-aula", "B5", "estereocílios do epidídimo", 53, "IO do Kenhub dos estereocílios", itens=["L53"]),
 KH("pseudo-estereocilios", 1792624062707, "A-aula", "B6", "pseudoestratificado com estereocílios", 53, "IO do Kenhub do epitélio do epidídimo", itens=["L53", "L75"]),
 K(1468250104716, "A-aula", "B5", "cílio 9+2", 56, "arranjo do axonema", itens=["L56", "L55"]),
 K(1468250111962, "R-detalhe", "B5", "corpúsculo basal", 56, "base do cílio com nove trincas", itens=["L56", "F39p92"]),
 K(1468250119090, "A-aula", "B5", "dineína move o cílio", 59, "ATPase do axonema", itens=["L59", "L56"]),
 sh(1794532776438, "azul", "B5", "cílio × microvilo pelo citoesqueleto", 58, "A-aula: cópia NEBLI viva (UC01) que contrasta microtúbulo e actina", itens=["L58", "L48", "F5p9", "F19p56"]),
 au("cilio-primario", "A <b>primary cilium</b> is single and immotile because its axoneme lacks the central pair and dynein, a {{c1::9 + 0}} arrangement, so it works as a sensor",
    "R-detalhe", "B5", "cílio primário", 60, "item da lâmina 60 sem card de acervo",
    extra="Bending by flow or binding of molecules opens channels in its membrane: chemo-, osmo- and mechanosensor.",
    itens=["L60"],
    lacuna='busquei "primary cilium 9+0 sensory" no AnKing, MCAT e Histology: só aparecem o 9+2 e o corpúsculo basal'),
 sh(1794562436891, "azul", "B5", "cílio × flagelo", 48, "A-aula: cópia NEBLI viva (UC01) do mesmo axonema em cílio e flagelo", itens=["L48", "F39p93"]),

 # ───────── B6 · revestimento ─────────
 au("revestimento-secretor", "Lining and glandular epithelium are an arbitrary division: in the {{c1::stomach}} every cell of the lining epithelium secretes",
    "R-detalhe", "B6", "divisão arbitrária", 62, "item das lâminas 61–62 sem card de acervo",
    extra="In the trachea and intestine, goblet cells sit among the lining cells.",
    itens=["L61", "L62", "F5p10"],
    lacuna='busquei "covering and glandular epithelia arbitrary" e "surface mucous cells stomach lining secretes": o Histology 1701123566532 é parágrafo de muitas lacunas'),
 au("nome-epitelio", "A lining epithelium is named by its number of cell layers and by the shape of the cells in its {{c1::surface}} layer, plus any apical specialization",
    "V-prova", "B6", "critério de classificação", 64, "item cobrado na P2 (afirmativa correta) sem card de acervo",
    extra="Example: simple columnar ciliated.<br>Columnar = cylindrical = prismatic." + IMG("hi01-nome-epitelio.png"),
    itens=["L63", "L64", "F8p3b", "F9p4", "F19p57", "F32p20"],
    lacuna='busquei "epithelia classified by number of layers and shape of surface cells": o Histology 1701123826414 é parágrafo de muitas lacunas'),
 au("nucleo-forma", "Cell borders barely show by light microscopy, so an epithelium is read by the shape and level of its {{c1::nuclei}}, flattened, round or oval",
    "A-aula", "B6", "forma do núcleo indica forma da célula", 65, "item da lâmina 65 e das etapas do simulado sem card de acervo",
    extra="The nucleus is molded by the cell, so its long axis follows the cell's." + IMG("hi01-nucleos-forma.png"),
    itens=["L65", "F5p8", "F39p87", "F32p18", "F32p19"],
    lacuna='busquei "nuclear shape epithelial classification light microscopy": o Histology 1701105296075 traz o fato num parágrafo de várias lacunas'),
 KH("escamoso-simples", 1792603707046, "A-aula", "B6", "epitélio simples pavimentoso", 68, "IO do Kenhub", itens=["L68", "F18p1", "F32p1"]),
 KH("cubico-simples", 1792603707015, "A-aula", "B6", "epitélio simples cúbico", 69, "IO do Kenhub", itens=["L69", "F18p1", "F32p7"]),
 KH("colunar-simples", 1792603707017, "A-aula", "B6", "epitélio simples colunar", 66, "IO do Kenhub", itens=["L66", "F18p1"]),
 KH("colunar-borda", 1792624062607, "A-aula", "B6", "simples colunar com borda em escova", 66, "IO do Kenhub", itens=["L66", "F32p2", "F32p13"]),
 au("colunar-ciliado-tuba", "In the uterine tube the simple columnar epithelium carries {{c1::cilia}} that sweep the gametes along",
    "R-detalhe", "B6", "simples colunar ciliado", 67, "exemplo da lâmina 67 e do simulado Q18 sem card de acervo",
    extra="Ciliated simple columnar differs from the airway lining, where nuclei sit at different heights." + IMG("hi01-colunar-ciliado.png"),
    itens=["L67", "F32p9", "F5p10"],
    lacuna='busquei "uterine tube ciliated columnar" no AnKing e externos: o AnKing traz endocérvice e ectocérvice, não a tuba'),
 au("pavimentoso-simples-funcao", "A single layer of flattened cells gives the shortest path for diffusion and filtration, which is why {{c1::simple squamous}} epithelium lines vessels, alveoli and Bowman's capsule",
    "V-pilar", "B6", "simples pavimentoso e sua função", 79, "item das lâminas 79–82 sem card de acervo que explique a forma",
    extra="Endothelium and mesothelium also move molecules across in pinocytic vesicles." + IMG("hi01-pavimentoso-simples.png"),
    itens=["L79", "F19p58", "F39p96"],
    lacuna='busquei "simple squamous epithelium diffusion" e "endothelium mesothelium simple squamous": o Kenhub tem o IO, nenhum card explica por que a forma serve à troca'),
 au("endotelio", "The simple squamous epithelium lining blood and lymph vessels is the {{c1::endothelium}}, and in the heart chambers it continues as the endocardium",
    "V-prova", "B6", "endotélio", 80, "item da lâmina 80 e do resumo sem card de acervo",
    extra="Seen at the light microscope as flat, dark nuclei bulging into the lumen." + FIG("hi01-id-endotelio.png"),
    itens=["L80", "F32p8", "F5p10"],
    lacuna='busquei "endothelium simple squamous lining vessels" nos acervos: o AnKing 1470839391407 define capilar, não o endotélio como epitélio'),
 sh(1791023357394, "azul", "B6", "mesotélio", 81, "A-aula: cópia NEBLI viva (UC08 peritônio) do mesotélio da serosa", itens=["L81"]),
 KH("mesotelio-peritonio", 1792603707055, "A-aula", "B6", "mesotélio do peritônio visceral", 81, "IO do Kenhub do mesotélio", itens=["L81"]),
 au("cubico-simples-funcao", "Cube-shaped cells have room for the organelles of transport and secretion while staying one layer thick, which suits small ducts, kidney tubules and thyroid follicles: simple {{c1::cuboidal}} epithelium",
    "A-aula", "B6", "simples cúbico e sua função", 83, "item da lâmina 83 sem card de acervo",
    extra="Its round central nuclei are what you see in the slide." + IMG("hi01-cubico-simples.png"),
    itens=["L83", "F39p93"],
    lacuna='busquei "simple cuboidal epithelium kidney tubules ducts" no AnKing e externos: o AnKing 1707841183660 só diz que reveste o ovário'),
 au("colunar-simples-funcao", "Tall cells with oval nuclei have room for transporters, enzymes and granules, so the absorptive and secretory linings of the stomach, intestine and gallbladder are simple {{c1::columnar}}",
    "A-aula", "B6", "simples colunar e sua função", 84, "item da lâmina 84 sem card de acervo que explique a forma",
    extra="In the intestine the apical membrane bears a brush border." + IMG("hi01-colunar-simples.png"),
    itens=["L84", "F39p93"],
    lacuna='busquei "simple columnar absorption secretion" nos acervos: o NEBLI vivo 1790980909730 só diz que reveste o intestino'),
 au("estratificado-renovacao", "In stratified squamous epithelium, cuboidal cells of the {{c1::basal}} layer divide and move up, flattening until the surface cells are shed",
    "A-aula", "B6", "renovação do estratificado", 71, "item da lâmina 71 e do Junqueira sem card de acervo",
    extra="The basal layer holds the stem cells because it lies next to the basal lamina and the nutrients." + IMG("hi01-estratificado-camadas.png"),
    itens=["L70", "L71", "F39p95", "F39p101", "F5p11"],
    lacuna='busquei "stratified squamous basal cells migrate flatten" nos acervos: o AnKing 1488502261762 diz que o estrato basal é regenerativo só na epiderme'),
 au("queratinizado-nao", "On dry skin the surface cells die filled with keratin, a {{c1::keratinized}} stratified squamous epithelium that stops water loss, while the moist mouth, esophagus and vagina keep nucleated surface cells: {{c1::nonkeratinized}}",
    "V-prova", "B6", "queratinizado × não queratinizado", 72, "contraste das lâminas 72–73 e 85–87 e da P2 sem card de acervo",
    extra="Both resist friction; only the keratinized one is waterproof." + IMG("hi01-queratinizado.png"),
    itens=["L72", "L73", "L85", "L87", "F8p4a", "F39p95", "F5p11", "F32p10"],
    lacuna='busquei "keratinized versus nonkeratinized stratified squamous": o AnKing 1463098751199 só dá a vagina como não queratinizada; o Histology 1701124579651 é parágrafo de várias lacunas'),
 au("id-nao-queratinizado", "<u>Flattened surface cells that still have nuclei</u>, over many layers, identify this esophageal lining as {{c1::nonkeratinized}} stratified squamous epithelium" + FIG("hi01-id-nao-queratinizado.png"),
    "V-prova", "B6", "reconhecer o não queratinizado", 86, "lâmina 86 e simulado Q8, Q12, Q20, Q21 sem card de imagem do acervo legível",
    extra="Count the layers by the nuclei; name it by the last layer.",
    itens=["L86", "F18p1", "F32p5", "F32p6", "F32p11"],
    lacuna='busquei "nonkeratinized stratified squamous" com imagem: o MCAT 1554002592425 tem figura de 241 px; o Kenhub tem IO, este card ensina os critérios'),
 KH("nao-queratinizado", 1792603707049, "V-prova", "B6", "estratificado pavimentoso não queratinizado", 86, "IO do Kenhub", itens=["L86", "F18p1"]),
 KH("queratinizado", 1792603707050, "V-prova", "B6", "estratificado pavimentoso queratinizado", 87, "IO do Kenhub", itens=["L87", "F18p2a", "F32p2"]),
 au("estratificados-raros", "Stratified cuboidal and stratified columnar epithelia are rare, found in the larger ducts of {{c1::sweat}} and salivary glands and in the conjunctiva",
    "R-detalhe", "B6", "estratificado cúbico e colunar", 73, "item da lâmina 73 e do resumo sem card de acervo",
    extra="Two layers of cuboidal cells around a duct lumen is the classic slide." + IMG("hi01-estratificado-cubico.png"),
    itens=["L73", "F5p10", "F39p95", "F32p4"],
    lacuna='busquei "stratified cuboidal sweat duct" nos acervos: o Histology 1701124728518 é parágrafo de várias lacunas'),
 KH("cubico-estratificado", 1792603707051, "A-aula", "B6", "estratificado cúbico", 73, "IO do Kenhub", itens=["L73", "F32p11"]),
 KH("colunar-estratificado", 1792603707052, "R-detalhe", "B6", "estratificado colunar", 73, "IO do Kenhub", itens=["L73"]),
 au("pseudoestratificado", "In <b>pseudostratified</b> epithelium every cell touches the basal lamina but only some reach the surface, so in a single layer the nuclei sit at {{c1::different heights}}",
    "V-prova", "B6", "pseudoestratificado", 74, "item das lâminas 74–75, do resumo e do simulado sem card de acervo",
    extra="Short basal cells sit beside tall columnar ones, which mimics layers." + IMG("hi01-pseudoestratificado-esquema.png"),
    itens=["L74", "F5p11", "F39p96", "F32p18"],
    lacuna='busquei "pseudostratified all cells touch basement membrane" nos acervos: o Histology 1701125057309 tem 6 lacunas num parágrafo'),
 au("id-pseudoestratificado", "<u>Nuclei at different heights</u> in one layer, with <u>cilia</u> and pale goblet cells, identify this airway lining as {{c1::pseudostratified}} columnar epithelium" + FIG("hi01-id-pseudoestratificado.png"),
    "V-prova", "B6", "reconhecer o epitélio respiratório", 74, "questão da P2 (q-0365) e do simulado Q7, Q11, Q13, Q17",
    extra="The goblet cells are exocrine unicellular glands, not endocrine.",
    itens=["Q0365", "F8p4b", "F9p9", "F32p4", "F32p6", "F32p7", "F32p9"],
    lacuna='busquei "pseudostratified ciliated columnar respiratory" com figura legível: o MCAT 1554002560847 tem 246 px; o Kenhub tem o IO, este card ensina os critérios cobrados na P2'),
 KH("pseudoestratificado", 1792603707048, "V-prova", "B6", "pseudoestratificado colunar", 74, "IO do Kenhub", itens=["L74", "F18p2a"]),
 KH("respiratorio-traqueia", 1792624062433, "A-aula", "B6", "epitélio respiratório da traqueia", 75, "IO do Kenhub", itens=["L75"]),
 au("transicao", "In the bladder's transitional epithelium, the dome-shaped surface {{c1::umbrella}} cells flatten as it fills, so the lining stretches without tearing and still blocks urine" + FIG("hi01-id-transicao.png"),
    "V-prova", "B6", "epitélio de transição", 76, "lâminas 76–77 e simulado Q4, Q23, Q27, Q29 sem card de acervo que explique",
    extra="It lines the renal calyces, ureters, bladder and urethra.<br>Today it is considered pseudostratified.",
    itens=["L76", "L77", "F5p11", "F19p58", "F32p3", "F32p12", "F32p14", "F32p15", "F18p2a"],
    lacuna='busquei "transitional epithelium umbrella cells distension" nos acervos: o Histology 1701124905323 é parágrafo de várias lacunas; o AnKing fala de carcinoma urotelial'),
 KH("urotelio", 1792603707053, "V-prova", "B6", "urotélio", 76, "IO do Kenhub", itens=["L76", "F18p2a"]),

 # ───────── B8 · glândulas: origem e tipos ─────────
 au("glandula-unicelular", "A goblet cell scattered among the lining cells of the intestine or airway is a {{c1::unicellular}} gland",
    "A-aula", "B8", "glândula unicelular", 91, "item da lâmina 91 sem card de acervo",
    extra="Multicellular glands are clusters that grew into the connective tissue.",
    itens=["L91", "F5p11", "F39p97"],
    lacuna='busquei "unicellular gland goblet cell": o Histology 1701194026557 tem 6 lacunas num parágrafo'),
 KH("caliciforme", 1792603707056, "V-prova", "B8", "célula caliciforme", 91, "IO do Kenhub", itens=["L91", "F18p2a", "F32p6"]),
 sh(1791023297666, "azul", "B8", "muco da caliciforme", 91, "A-aula: cópia NEBLI viva (UC03 mucosas) da mucina que se hidrata em gel", itens=["F39p103", "F5p14"]),
 sh(1794622524941, "verde", "B8", "modos de secreção", 92, "V-prova: cópia NEBLI viva (UC01 compartimentos III) do organizador merócrina/apócrina/holócrina", itens=["L92", "F39p99", "F5p12"]),
 K(1523305751823, "A-aula", "B8", "sebácea holócrina", 92, "exemplo de secreção holócrina", itens=["L92", "F39p99"]),
 K(1523305593012, "R-detalhe", "B8", "exemplos de merócrina", 92, "salivares e sudoríparas são merócrinas", itens=["L92"]),
 au("mamaria-merocrina-apocrina", "The mammary gland releases its proteins by exocytosis, {{c1::merocrine}} secretion, and its lipid droplets wrapped in apical membrane and cytoplasm, {{c1::apocrine}} secretion",
    "A-aula", "B8", "mamária: dois modos", 93, "lâmina 93 sem card de acervo que ponha os dois modos na mesma glândula",
    extra="A lipid droplet has no granule membrane to fuse, so it leaves wrapped in the cell's own apex." + IMG("hi01-mamaria-secrecao.png"),
    itens=["L93"],
    lacuna='busquei "mammary apocrine lipid merocrine protein": o AnKing 1523305699223 diz só que a mamária é apócrina'),
 au("exocrina-endocrina-ducto", "Glands form when lining epithelium grows into the connective tissue; if the connecting cells persist as a {{c1::duct}} the gland is exocrine, and if they disappear it is endocrine and secretes into capillaries",
    "V-pilar", "B8", "origem das glândulas", 95, "processo das lâminas 94–96 e da P2 (histogênese) sem card de acervo",
    extra="So exocrine products reach a surface or cavity; endocrine products reach the blood.",
    itens=["L94", "L95", "L96", "F8p2b", "F19p59", "F19p60", "F39p97"],
    lacuna='busquei "gland development exocrine duct endocrine loses connection" nos acervos: o Histology 1701195250578 é parágrafo de várias lacunas'),
 au("epitelioide", "Endocrine glands lose their free surface during development, so their masses of epithelial cells around capillaries are called {{c1::epithelioid}} tissue",
    "R-detalhe", "B10", "tecido epitelioide", 125, "item das lâminas 96 e 125 e da V/F glandular sem card de acervo",
    extra="They keep epithelial traits, such as junctions and a basal lamina, but line nothing.",
    itens=["L125", "L134", "F17p1"],
    lacuna='busquei "epithelioid endocrine gland" em todos os acervos: nenhum card'),

 # ───────── B9 · exócrinas ─────────
 au("exocrina-forma-org", ORG("<b>Exocrine glands</b> by shape:<br><br>Duct that does not branch: {{c1::simple}} gland<br>Branched duct: {{c1::compound}} gland<br>Rounded secretory end piece: {{c1::acinar}} (alveolar) gland"),
    "A-aula", "B9", "classificação pela forma", 99, "classificação das lâminas 98–101 sem card de acervo em 3 lacunas",
    extra="A secretory part shaped like a tube is tubular; both shapes together, tubuloacinar.<br>Every exocrine gland has a secretory portion and a duct." + IMG("hi01-simples-composta.png"),
    itens=["L98", "L99", "L100", "F19p61", "F5p12"], organizador=True,
    lacuna='busquei "simple compound acinar tubular gland classification": o Histology 1701195872188 tem muitas lacunas num parágrafo'),
 au("tubulosas-simples-org", ORG("<b>Simple tubular glands</b>:<br><br>Straight, unbranched tube: {{c1::intestinal}} glands<br>Branched secretory tubes: {{c1::gastric}} and uterine glands<br>Coiled tube: {{c1::sweat}} glands"),
    "A-aula", "B9", "exemplos de tubulosas simples", 102, "lista da lâmina 102 sem card de acervo",
    extra="The urethral glands are the slide's example of a simple acinar gland." + IMG("hi01-tipos-glandula-exocrina.png"),
    itens=["L102", "L103"], organizador=True,
    lacuna='busquei "simple tubular gland intestinal gastric sweat" nos acervos: nenhum card com os exemplos da aula'),
 au("compostas-org", ORG("<b>Compound glands</b>:<br><br>Tubular, in the duodenal submucosa: {{c1::Brunner}} glands<br>Acinar: the exocrine {{c1::pancreas}}<br>Tubuloacinar: {{c1::salivary}} and mammary glands"),
    "A-aula", "B9", "exemplos de compostas", 102, "lista da lâmina 102 sem card de acervo",
    extra="In a compound gland the duct branches, so many end pieces share one opening." + IMG("hi01-pancreas-acinosa.png"),
    itens=["L102", "L104"], organizador=True,
    lacuna='busquei "compound tubular Brunner", "compound acinar pancreas", "tubuloacinar salivary" nos acervos: nenhum card com os exemplos'),
 au("produto-secretado-org", ORG("<b>Exocrine glands</b> by product:<br><br>Thick glycoprotein secretion: {{c1::mucous}}<br>Watery protein secretion: {{c1::serous}}<br>Both in the same gland: {{c1::mixed}} (seromucous)"),
    "V-pilar", "B9", "natureza do produto", 105, "classificação da lâmina 105, do Liao, do resumo e da V/F sem card de acervo",
    extra="Sebaceous glands secrete lipid; the mammary gland secretes protein, lipid and carbohydrate.",
    itens=["L105", "F19p62", "F17p1", "L134", "F39p97"], organizador=True,
    lacuna='busquei "mucous serous mixed exocrine gland" nos acervos: o Histology 1701196528975 tem 9 índices de lacuna'),
 sh(1791023355691, "azul", "B9", "célula mucosa pálida", 107, "A-aula: cópia NEBLI viva (UC08 salivares) da célula mucosa pálida com núcleo achatado", itens=["L107"]),
 sh(1791023355818, "azul", "B9", "por que a mucosa é pálida", 107, "A-aula: cópia NEBLI viva (UC08) da mucina hidrofílica que não cora", itens=["L107", "F39p103"]),
 au("tubulo-acino", "A pale secretory unit with flattened basal nuclei and a wide lumen is a mucous {{c1::tubule}}, whereas a dark one with round nuclei and a narrow lumen is a serous {{c1::acinus}}",
    "V-prova", "B9", "túbulo mucoso × ácino seroso", 106, "contraste das lâminas 106–117, do resumo e do Junqueira sem card de acervo",
    extra="Viscous mucus needs a wide lumen; watery serous fluid leaves through a narrow one." + IMG("hi01-tubulo-mucoso-esofago.png"),
    itens=["L106", "L108", "L112", "F5p13", "F39p99"],
    lacuna='busquei "serous acinus mucous tubule lumen" nos acervos: o NEBLI vivo 1791023355569 só diz que serosas formam ácinos'),
 KH("glandulas-mucosas", 1792603707060, "V-prova", "B9", "glândulas mucosas", 108, "IO do Kenhub", itens=["L108", "F18p2b", "F35p6"]),
 KH("glandulas-serosas", 1792603707059, "V-prova", "B9", "glândulas serosas", 112, "IO do Kenhub", itens=["L112", "F18p2b", "F35p1", "F35p8"]),
 sh(1791023355444, "verde", "B9", "célula serosa", 114, "V-prova: cópia NEBLI viva (UC08) e Modelo de Davi da célula serosa", itens=["L114"]),
 au("serosa-basofilia", "A serous cell stains purple at the base because of abundant {{c1::rough ER}} making protein, and pink at the apex filled with secretory granules" + FIG("hi01-serosa-basofilia.png"),
    "V-prova", "B9", "basofilia basal × eosinofilia apical", 113, "item das lâminas 113–114, do Liao e do simulado sem card de acervo",
    extra="Loose chromatin and a big nucleolus show intense transcription for export protein.",
    itens=["L113", "F19p62", "F35p9", "F35p10", "F35p4"],
    lacuna='busquei "serous cell basophilic base RER eosinophilic granules" nos acervos: o Physeo 1468101766794 só diz que o RER sintetiza proteína de secreção'),
 sh(1794535365654, "azul", "B9", "zimogênio", 114, "A-aula: cópia NEBLI viva (UC01) do precursor inativo guardado nos grânulos", itens=["L114"]),
 au("via-secretoria-serosa", "In a pancreatic acinar cell, protein made in the basal rough ER passes through the Golgi, condenses into granules and waits at the apex for {{c1::exocytosis}}",
    "A-aula", "B9", "via de secreção da célula serosa", 114, "item do Junqueira (p. 102–103) sem card de acervo",
    extra="This basal-to-apical route is the polarity of every secretory epithelial cell.",
    itens=["F39p102", "F39p103", "F5p14"],
    lacuna='busquei "acinar cell secretory pathway RER Golgi zymogen granule exocytosis" nos acervos: o AnKing traz as etapas soltas, sem a polaridade do ácino'),
 au("centroacinar", "Pale cells inside pancreatic acini, where the intercalated duct begins, are {{c1::centroacinar}} cells",
    "R-detalhe", "B9", "células centroacinares", 117, "figura da lâmina 116–117 sem card de acervo",
    extra="They are duct cells pushed into the acinus, which the salivary glands lack." + IMG("hi01-centroacinar.png"),
    itens=["L117"],
    lacuna='busquei "centroacinar cells pancreas" no AnKing e externos: nenhum card'),
 sh(1791023355068, "azul", "B9", "meia-lua serosa", 118, "A-aula: cópia NEBLI viva (UC08) das meias-luas serosas", itens=["L118", "F35p3"]),
 KH("crescente-seroso", 1792603707061, "A-aula", "B9", "crescente seroso", 118, "IO do Kenhub", itens=["L118"]),
 au("id-mista", "Pale mucous tubules capped by dark crescents of serous cells identify this salivary gland as the {{c1::submandibular}}" + FIG("hi01-id-mista.png"),
    "V-prova", "B9", "reconhecer a glândula mista", 119, "lâminas 119–121 e simulado glandular sem card de acervo",
    extra="The parotid is purely serous and the sublingual mostly mucous.",
    itens=["L119", "F35p2", "F35p5", "F35p7"],
    lacuna='busquei "submandibular mixed gland serous demilunes" com figura: os NEBLI vivos 1791023355068 e o Kenhub dão a meia-lua sem pedir o reconhecimento da glândula'),
 KH("seromucosa", 1792603707064, "V-prova", "B9", "glândula seromucosa", 119, "IO do Kenhub", itens=["L119"]),
 sh(1791023354693, "azul", "B9", "parótida serosa", 122, "A-aula: cópia NEBLI viva (UC08)", itens=["L122"]),
 sh(1791023355318, "azul", "B9", "sublingual mucosa", 122, "A-aula: cópia NEBLI viva (UC08)", itens=["L122"]),
 au("mioepitelial-queratina", "Myoepithelial cells contract with actin and myosin like muscle, yet they contain {{c1::keratin}} filaments and lie inside the basal lamina, proof that they are epithelial",
    "A-aula", "B9", "célula mioepitelial", 123, "item das lâminas 123–124 e do Junqueira sem card de acervo",
    extra="Gap junctions and desmosomes link them, so they squeeze the whole end piece together.",
    itens=["L123", "F39p105", "L17"],
    lacuna='busquei "myoepithelial keratin actin myosin basal lamina": o AnKing liga mioepiteliais à ocitocina e à mama, sem a origem epitelial'),
 KH("mioepiteliais", 1792603707067, "A-aula", "B9", "células mioepiteliais", 124, "IO do Kenhub", itens=["L124", "L123"]),
 au("ducto-vaso", "In a gland section, a lumen ringed by {{c1::cuboidal}} cells is a duct, whereas a blood vessel is lined by flat endothelium" + FIG("hi01-id-ducto.png"),
    "A-aula", "B9", "ducto × vaso", 117, "armadilha ensinada no simulado glandular sem card de acervo",
    extra="Ducts carry the secretion from the end pieces to the surface.",
    itens=["F35p11", "F35p12"], duplicacao_ok="ganho: critério de lâmina do simulado para separar ducto de vaso; o card do simples cúbico ensina onde ele reveste",
    lacuna='busquei "intercalated duct cuboidal versus vessel" nos acervos: o Kenhub tem o IO do ducto, sem o critério'),
 KH("ducto-intercalar", 1792603707065, "R-detalhe", "B9", "ducto intercalar", 117, "IO do Kenhub", itens=["L117"]),
 au("transporte-ions", "Ion-transporting epithelial cells, as in the proximal tubule and salivary striated ducts, have basal infoldings packed with {{c1::mitochondria}} that power the basolateral Na+/K+ pump",
    "R-detalhe", "B9", "células transportadoras de íons", 117, "ponto do Junqueira e do resumo de veterano sem card de acervo",
    extra="Tight junctions stop the pumped ions from leaking back between the cells.",
    itens=["F39p101", "F5p14"],
    lacuna='busquei "basal infoldings mitochondria ion transport" nos acervos: o Histology 1701200547314 é parágrafo de várias lacunas'),
 KH("ducto-estriado", 1792603707066, "R-detalhe", "B9", "ducto estriado", 117, "IO do Kenhub", itens=["F39p101"]),

 # ───────── B10 · endócrinas ─────────
 au("cordonal-folicular", "Endocrine cells in anastomosing {{c1::cords}} between capillaries store little and release at once, as in the adrenal, whereas cells around {{c1::follicles}} store their product in the lumen, as in the thyroid",
    "V-prova", "B10", "cordonal × folicular", 126, "classificação das lâminas 126–132, da P2 e do resumo sem card de acervo",
    extra="Left: cords without a lumen. Right: follicles of simple cuboidal cells around colloid." + IMG("hi01-cordonal-folicular.png"),
    itens=["L126", "L129", "L130", "F5p12", "F19p63", "F39p97", "F8p2b", "F35p14", "F35p15"],
    lacuna='busquei "cord endocrine gland follicular thyroid" nos acervos: nenhum card separa os dois arranjos'),
 au("id-tireoide", "<u>Rings of cuboidal cells around pink colloid</u> identify this follicular endocrine gland as the {{c1::thyroid}}" + FIG("hi01-id-tireoide.png"),
    "V-prova", "B10", "reconhecer a tireoide", 131, "lâminas 130–132, P2 e simulado sem card de acervo legível",
    extra="Parafollicular cells sit between the follicles.",
    itens=["L131", "F8p3a", "F9p10", "F35p13", "F18p2b"],
    lacuna='busquei "thyroid follicle colloid" com figura: o AnKing traz função hormonal; o Kenhub 1794755111380 é atlas de vários rótulos'),
 au("id-ilhota", "<u>A pale island of cells in cords, with no lumen</u>, among serous acini identifies a pancreatic {{c1::islet}} (of Langerhans)" + FIG("hi01-id-ilhota.png"),
    "V-prova", "B10", "reconhecer a ilhota", 127, "lâminas 127–128 e simulado glandular sem card de acervo",
    extra="An endocrine micro-organ of 100 to 200 µm, wrapped by thin connective tissue.",
    itens=["L127", "L128", "F35p16", "F35p17", "F35p18", "F35p19"],
    lacuna='busquei "islets of Langerhans histology" com figura: os cards do AnKing tratam de células α e β e de diabetes'),
 au("pancreas-figado", "The pancreas is exocrine and endocrine through different cells, acini and islets, whereas in the {{c1::liver}} the same cell secretes bile into ducts and products into the blood",
    "A-aula", "B10", "órgãos exócrinos e endócrinos", 133, "item da lâmina 133 e do Junqueira sem card de acervo",
    extra="Dual function can sit in separate populations or in one polarized cell.",
    itens=["L133", "F39p99"],
    lacuna='busquei "exocrine and endocrine organ pancreas liver same cell" nos acervos: nenhum card'),
 au("neuroendocrino-difuso", "Endocrine cells scattered singly among the lining cells of the gut and airways form the {{c1::diffuse neuroendocrine}} system",
    "R-detalhe", "B10", "células endócrinas isoladas", 126, "item da lâmina 126 e do Junqueira (p. 104) sem card de acervo",
    extra="Also called APUD cells; the intestinal enteroendocrine cell is one of them.",
    itens=["F39p104"],
    lacuna='busquei "diffuse neuroendocrine system APUD" nos acervos: o Histology 1701200331907 é parágrafo de várias lacunas'),
 # ───────── faltas apontadas pelo revisor (voltaram à lista) ─────────
 au("ancoragem-org", ORG("<b>Anchoring junctions</b> by cytoskeleton and partner:<br><br>Actin, cell to cell: {{c1::adherens}} junction<br>Intermediate filaments, cell to cell: {{c1::desmosome}}<br>Intermediate filaments, cell to matrix: {{c1::hemidesmosome}}"),
    "V-pilar", "B3", "junções de ancoragem", 20, "falta do revisor: a tabela da lâmina 20 pedia o organizador, não só avulsos",
    extra="Cadherins (Ca2+-dependent) join neighbor cells, integrins (Ca2+-independent) join the cell to the matrix<br>Intermediate filaments such as keratin resist traction best",
    itens=["L20"], organizador=True,
    lacuna='os cards do AnKing (B&B, FirstAid junctions) cobram cada junção em avulso; nenhum organiza por citoesqueleto e parceiro'),
 au("inervacao", "<b>Epithelium</b> has no blood vessels, yet it is richly {{c1::innervated}} by fibers from the connective tissue below, as in the cornea",
    "R-detalhe", "B4", "inervação do epitélio", 44, "falta do revisor (Junqueira p. 101, resumo p. 13)",
    extra="Free nerve endings make the surface sensitive<br>The nutrients still diffuse in from the connective tissue",
    itens=["F39p101", "F5p13"],
    lacuna='busquei "epithelium innervation cornea" no AnKing e externos: nenhum card'),
 au("renovacao-velocidade", "Epithelial cells are renewed by <b>mitosis</b> at very different speeds: the intestinal lining is replaced about every {{c1::week}}, whereas liver and pancreas renew slowly",
    "R-detalhe", "B6", "renovação do epitélio", 71, "falta do revisor (Junqueira p. 101, resumo p. 13)",
    extra="Constant loss at the surface demands constant division in the stem-cell zone<br>The stratified epithelium renews from its basal layer",
    itens=["F39p101", "F5p13"],
    lacuna='busquei "epithelial renewal intestine every week" nos acervos: o NEBLI vivo dá o estômago (4 a 7 dias), não a regra geral'),
 au("intestino-celulas-org", ORG("<b>Intestinal epithelium</b> cell types by role:<br><br>Takes up nutrients with a brush border: {{c1::absorptive}} cell<br>Releases mucus at the apex: {{c1::goblet}} cell<br>Releases hormone at the base: {{c1::enteroendocrine}} cell"),
    "A-aula", "B3", "tipos celulares do epitélio intestinal", 27, "falta do revisor: a lâmina 27 dá quatro tipos",
    extra="Paneth cells, at the base of the crypts, release antimicrobial granules apically",
    itens=["L27"], organizador=True,
    lacuna='busquei "intestinal epithelium cell types absorptive goblet enteroendocrine Paneth" nos acervos: os cards da UC08 cobram cada célula em avulso'),
 au("interdigitacoes", "On the lateral surface, membrane folds that interlock with those of the neighbor cell, the {{c1::interdigitations}}, add cohesion between epithelial cells",
    "R-detalhe", "B3", "interdigitações", 21, "falta do revisor (resumo p. 8, Junqueira p. 88)",
    extra="They work together with the junctions below the tight junction<br>Folding increases the contact area between neighbors",
    itens=["F5p8", "F39p88"],
    lacuna='busquei "interdigitations lateral membrane epithelium" nos acervos: nenhum card'),
]

BOLD = {"parenquima-estroma": "organ", "folheto-epitelial-barreira": "Epithelium", "trans-paracelular": "epithelium",
 "neuroepitelio": "Epithelial cells", "complexo-unitivo": "epithelial cell", "polaridade-intestino": "intestinal lining",
 "oclusao-permeabilidade": "Tight junctions", "perfringens-claudina": "enterotoxin", "lamina-propria": "hollow organs",
 "pas-membrana-muco": "PAS", "matriz-escassa": "Epithelial cells", "avascular-difusao": "Epithelium", "vilo-microvilo": "gut surface",
 "revestimento-secretor": "Lining and glandular", "nome-epitelio": "lining epithelium", "nucleo-forma": "light microscopy",
 "colunar-ciliado-tuba": "uterine tube", "estratificado-renovacao": "stratified squamous", "queratinizado-nao": "dry skin",
 "estratificados-raros": "Stratified cuboidal", "id-pseudoestratificado": "airway lining", "transicao": "bladder",
 "pavimentoso-simples-funcao": "flattened cells", "endotelio": "blood and lymph vessels", "cubico-simples-funcao": "Cube-shaped cells",
 "colunar-simples-funcao": "Tall cells", "papilas": "friction", "id-nao-queratinizado": "esophageal lining", "glandula-unicelular": "goblet cell",
 "mamaria-merocrina-apocrina": "mammary gland", "exocrina-endocrina-ducto": "lining epithelium", "tubulo-acino": "pale",
 "serosa-basofilia": "serous cell", "via-secretoria-serosa": "pancreatic acinar cell", "centroacinar": "pancreatic acini",
 "ducto-vaso": "gland section", "transporte-ions": "Ion-transporting", "id-mista": "salivary gland", "mioepitelial-queratina": "Myoepithelial cells",
 "epitelioide": "Endocrine glands", "cordonal-folicular": "Endocrine cells", "neuroendocrino-difuso": "Endocrine cells", "id-ilhota": "serous acini", "id-tireoide": "endocrine gland", "pancreas-figado": "pancreas"}
def _negrito(t, termo):
    partes = _re.split(r"(\{\{c\d+::.*?\}\}|<[^>]+>)", t)
    for i, p in enumerate(partes):
        if not p.startswith("{{") and not p.startswith("<") and termo in p:
            partes[i] = p.replace(termo, f"<b>{termo}</b>", 1)
            return "".join(partes)
    raise SystemExit(f"negrito: termo {termo!r} fora da lacuna não achado")
for c in CARDS:
    if c["kind"] == "autoral" and c["key"] in BOLD:
        c["text"] = _negrito(c["text"], BOLD[c["key"]])

for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).update({
            "Text": "cópia NEBLI viva associada: o texto já foi reescrito na aula de origem (regra e registro de lá); esta corrida não altera o campo",
            "Extra": "cópia NEBLI viva associada: o verso já foi reescrito na aula de origem (crédito retirado, porquê acrescentado); esta corrida não altera o campo"})

_VERDES = []
for _c in CARDS:
    if _c.get("cod", "").startswith("V-p"):
        _VERDES.append(_c["key"])
        if _c["cod"] == "V-prova" and "prova" not in _c["motivo"].lower():
            _c["motivo"] += " (reconhecimento cobrado em prova, no simulado e na apostila de lâminas)"

import json as _json
_OV = _json.loads((HERE / "revisao-aplicada.json").read_text(encoding="utf-8"))
for _c in CARDS:
    if _c["kind"] == "autoral" and _c["key"] in _OV:
        _f, _v = _OV[_c["key"]]
        if _f:
            _c["text"] = _f
        if _v:
            _c["extra"] = _v
_BOLD2 = {"interdigitacoes": "lateral surface", "polaridade-intestino": "intestinal cell", "nome-epitelio": "lining epithelium",
          "cubico-simples-funcao": "Small ducts", "tubulo-acino": "Pale units", "id-mista": "salivary gland", "epitelioide": "Endocrine glands"}
for _c in CARDS:
    if _c["kind"] == "autoral" and _c["key"] in _BOLD2 and "<b>" not in _c["text"]:
        _c["text"] = _negrito(_c["text"], _BOLD2[_c["key"]])

finalizar(CARDS, HERE, BUSCA)
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + "Para este card: " + c.get("lacuna", "")

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "hi01-polaridade-intestino.png": "lâmina 27: quatro células do epitélio intestinal (absortiva, caliciforme, enteroendócrina, Paneth) com setas amarelas da direção da secreção; legenda de rodapé cortada",
 "hi01-epitelio-respiratorio-celulas.png": "lâmina 28: desenho do epitélio respiratório com cada tipo celular rotulado (caliciforme, ciliada, basal, escova, neuroendócrina, linfócito)",
 "hi01-membrana-basal-pas-rim.png": "lâmina 38: túbulos renais em PAS, membrana basal magenta com setas; focal e legível",
 "hi01-pas-he-colon.png": "lâmina 39: glândulas do cólon lado a lado em HE e PAS, o muco caliciforme magenta no PAS",
 "hi01-id-pseudoestratificado.png": "simulado Q11: epitélio respiratório com núcleos em vários níveis, cílios e seta numa caliciforme; sem rótulo",
 "hi01-id-endotelio.png": "simulado Q15: vaso com setas no endotélio achatado; sem rótulo",
 "hi01-queratinizado.png": "simulado Q2: pele com espessa camada de queratina acima do epitélio vivo",
 "hi01-id-nao-queratinizado.png": "simulado Q20: estratificado pavimentoso não queratinizado, superficiais achatadas com núcleo; sem rótulo",
 "hi01-id-transicao.png": "simulado Q23: urotélio com células em guarda-chuva na superfície; sem rótulo",
 "hi01-tubulo-mucoso-esofago.png": "lâmina 108: túbulo mucoso da parede do esôfago com lúmen e ducto excretor rotulados (vai no verso)",
 "hi01-serosa-basofilia.png": "simulado glandular: ácinos serosos com base roxa e ápice vermelho de grânulos; sem rótulo",
 "hi01-id-mista.png": "simulado glandular: túbulos mucosos pálidos com meias-luas serosas escuras; sem rótulo",
 "hi01-id-ducto.png": "simulado glandular: ducto de epitélio cúbico com seta, entre ácinos serosos; sem rótulo",
 "hi01-centroacinar.png": "lâmina 116: desenho do ácino pancreático com células centroacinares rotuladas (verso)",
 "hi01-id-tireoide.png": "simulado glandular: folículos tireoidianos com coloide rosa e epitélio cúbico; sem rótulo",
 "hi01-id-ilhota.png": "simulado glandular: ilhota pálida em cordões, com seta, cercada de ácinos serosos; sem rótulo",
 "hi01-tipos-glandula-exocrina.png": "lâmina 102: esquema dos sete tipos de glândula exócrina com o exemplo de cada um (verso)",
 "hi01-simples-composta.png": "lâmina 99: glândula simples (ducto único) × composta (ducto ramificado), rotuladas (verso)",
 "hi01-juncoes-esquema.png": "lâmina 21: esquema das junções do ápice à base com o complexo unitivo rotulado (verso)",
 "hi01-trans-paracelular.png": "lâmina 14: vias transcelular e paracelular com a zônula de oclusão em detalhe (verso)",
 "hi01-zonula-oclusao-proteinas.png": "lâmina 30: proteínas da zônula de oclusão (claudina, ocludina, JAM, ZO-1/2/3) ligadas à actina",
 "hi01-lamina-propria.png": "lâmina 32: epitélio respiratório sobre a lâmina própria, sem rótulo",
 "hi01-lamina-basal-camadas.png": "lâmina 41: junção epitélio-conjuntivo com hemidesmossomo, lâmina lúcida e densa, colágeno IV, VII e fibras reticulares rotulados",
 "hi01-papilas.png": "lâmina 86: estratificado pavimentoso com papilas do conjuntivo entrando no epitélio",
 "hi01-nome-epitelio.png": "lâmina 64: bloco do epitélio simples colunar ciliado com cílios, barras terminais e membrana basal rotulados",
 "hi01-nucleos-forma.png": "lâmina 83: epitélio cúbico com núcleos (N) indicados",
 "hi01-pavimentoso-simples.png": "lâmina 79: esquema do epitélio simples pavimentoso sobre a membrana basal",
 "hi01-cubico-simples.png": "lâmina 83: esquema do epitélio simples cúbico",
 "hi01-colunar-simples.png": "lâmina 84: esquema do epitélio simples colunar",
 "hi01-estratificado-camadas.png": "lâmina 9: camadas da epiderme do basal à córnea, com célula basal em divisão rotulada",
 "hi01-pseudoestratificado-esquema.png": "lâmina 74: pseudoestratificado ciliado com caliciformes e célula basal rotuladas",
 "hi01-vilo-microvilo.png": "lâmina 12/51: intestino com vilosidades e o detalhe das microvilosidades rotulados",
 "hi01-microvilos-me.png": "lâmina 50: microscopia eletrônica de microvilos com filamentos de actina, trama terminal e glicocálice rotulados",
 "hi01-estereocilios.png": "lâmina 52: esquema do estereocílio ramificado com eixo de actina e micrografia do epidídimo",
 "hi01-mamaria-secrecao.png": "lâmina 93: células da mamária liberando proteínas por exocitose e gotículas de lipídio envoltas em membrana",
 "hi01-colunar-ciliado.png": "simulado Q18: epitélio simples colunar ciliado, uma camada com cílios; sem rótulo",
 "hi01-estratificado-cubico.png": "simulado Q6: ducto com duas camadas de células cúbicas; sem rótulo",
 "hi01-tipos-compostas-recorte.png": "lâmina 102: fileira de baixo do esquema (acinosa simples e compostas), sem o crédito",
 "hi01-celula-serosa-desenho.png": "lâmina 112: esquema da célula serosa com RER basal, Golgi e grânulos apicais rotulados",
 "hi01-cordonal-folicular.png": "simulado glandular: à esquerda glândula cordonal (cordões sem lúmen), à direita folicular (folículos com coloide), montadas lado a lado",
}
REVISAO = {}
ESCOPO = {
 "objetivo": "O tecido epitelial como tecido: características definidoras (junções, polaridade, lâmina basal, avascularidade, matriz escassa), especializações apicais, classificação e reconhecimento do revestimento ligado à função, e o epitélio glandular (origem, exócrinas × endócrinas, forma, produto, modo de secreção, cordonal × folicular).",
 "centrais": [["características definidoras", "folheto-epitelial-barreira", "avascular-difusao", "matriz-escassa", "membrana-basal-luz"],
              ["junções", "juncoes-funcao-org", "complexo-unitivo", "trans-paracelular"],
              ["especializações apicais", "vilo-microvilo", "estereocilios", "cilio-primario"],
              ["revestimento", "nome-epitelio", "nucleo-forma", "pseudoestratificado", "queratinizado-nao", "transicao"],
              ["glândulas", "exocrina-endocrina-ducto", "produto-secretado-org", "tubulo-acino", "cordonal-folicular"]],
 "exemplos": ["C. perfringens e H. pylori atacando a zônula de oclusão", "órgãos das lâminas como exemplos de cada tipo de epitélio"],
 "outras_aulas": ["04 Tecido conjuntivo", "06 Metástase (invasão da membrana basal)", "UC08 glândulas salivares e intestino", "UC01 citoesqueleto e membrana"],
}
ESCOPO["centrais"].append(["núcleo verde: características definidoras e reconhecimento das lâminas cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
