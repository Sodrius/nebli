# Especificação — 03 Tecido adiposo (UC02 P2, Histologia; 58 lâminas, profa. Fernanda Ortis). Pipeline v20.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar, acervo, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {"ak1475966763156": {"Extra": "crédito da figura (Physeo) retirado de baixo da imagem (gate de imagem); conteúdo igual"}, "ak1475966765801": {"Text": "negrito retirado de dentro das lacunas (regra de forma); texto igual", "Extra": "crédito da figura (Physeo) retirado de baixo da imagem (gate de imagem); conteúdo igual"}}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-hi03-20261119a"
SHORT = "hi03"
LESSON = "2026-uc02-histologia-03-tecido-adiposo"
DECK = "NEBLI::UC02::P2::Histologia::03 Tecido adiposo"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 19/11/2026"
IMGS = ('hi03-histogenese.png', 'hi03-branco-marrom-desenho.png', 'hi03-unilocular-he.png', 'hi03-deposicao-mobilizacao.png', 'hi03-subcutaneo-visceral.png', 'hi03-multilocular-desenho.png', 'hi03-multilocular-he.png', 'hi03-ucp1.png', 'hi03-termografia.png', 'hi03-irisina.png', 'hi03-linhagens.png', 'hi03-id-branco.png', 'hi03-id-marrom.png', 'hi03-id-misto.png', 'hi03-recem-nascido.png')
MEDIA = {n: f"img/{n}" for n in IMGS}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: f'<br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
BUSCA = ("Três caminhos (19/11/2026): seções de recurso do AnKing (busca/secoes: Bootcamp Adipocytes_and_Lipolysis, FirstAid Key_enzymes_in_lipid_transport, "
         "Leptin, Thermogenin e Uncoupling_Agents, Soft_Tissue_Tumors Adipose); palavra-chave em AnKing e Referências Externas, inclusive Kenhub (busca/anking.txt); "
         "significado em todos os acervos, inclusive NEBLI-vivo (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1792603707192, "IO 'adipócito' do Kenhub idêntico ao 1792501079798 (mesma figura e máscara)"),
 (1792571968920, "IO 'tecido adiposo' do Kenhub: campo inteiro de unilocular, repete a leitura do IO do tecido adiposo branco"),
]
FORA_DO_RECORTE = ["Bioquímica da β-oxidação e das lipoproteínas: aulas de bioquímica (UC01 e UC02 janela B).", "Lipoma e lipossarcoma: clínica, o Junqueira só cita num quadro de histologia aplicada."]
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
 # ───────── B1 · definição, histogênese, classificação ─────────
 au("especializado", "Adipocytes dominate adipose tissue, yet septa with fibers, vessels and nerves run between them, so it is a specialized form of {{c1::connective}} tissue",
    "V-prova", "B1", "adiposo como conjuntivo especializado", 6, "definição cobrada nas V/F da aula (L58) e da P2 composta",
    extra="Single adipocytes or small groups also lie in ordinary loose connective tissue.",
    itens=["L6", "F19p1", "F18p83", "L58", "F8p1"], lacuna=LAC('"adipose tissue specialized connective tissue"')),
 au("lipoblasto", "A mesenchymal cell that looks like a fibroblast but fills with small lipid droplets, which later fuse into one, is the {{c1::lipoblast}}",
    "A-aula", "B1", "lipoblasto na histogênese", 7, "item da lâmina 7, da monitoria e do Junqueira",
    extra="The same mesenchymal stem cell can also give rise to a fibroblast." + IMG("hi03-histogenese.png"),
    itens=["L7", "F19p1", "F38p141", "F18p83"], lacuna=LAC('"lipoblast mesenchymal precursor adipocyte"')),
 au("classificacao-org", ORG("<b>Adipose tissue</b> by its droplets:<br><br>One droplet fills the cell, yellow or white: {{c1::unilocular}}<br>Many small droplets and many mitochondria, brown: {{c1::multilocular}}"),
    "V-pilar", "B1", "unilocular × multilocular", 9, "classificação central da aula", organizador=True,
    extra="One droplet stores fat; many droplets beside mitochondria burn it." + IMG("hi03-branco-marrom-desenho.png"),
    itens=["L9", "L10", "F18p84", "F19p1", "F5p23"], lacuna=LAC('"unilocular multilocular adipose classification"')),

 # ───────── B2 · unilocular: morfologia ─────────
 KH("branco", 1792501076074, "A-aula", "B2", "tecido adiposo branco", 12, "IO do Kenhub", itens=["L12", "F17p3"]),
 KH("adipocito", 1792501079798, "A-aula", "B2", "adipócito", 12, "IO do Kenhub", itens=["L12"]),
 sh(1795108620379, "azul", "B2", "gotícula única e núcleo na borda", 12, "A-aula: cópia NEBLI viva (aula 02) da morfologia do adipócito", itens=["L12", "F19p1"]),
 au("poliedrico", "Isolated unilocular adipocytes are spherical, but packed in the tissue they press on each other and become {{c1::polyhedral}}",
    "R-detalhe", "B2", "forma poliédrica", 12, "item da lâmina 12, do Junqueira e do Liao",
    extra="Each cell is 50 to 150 µm across, many times a red blood cell.",
    itens=["L12", "F38p140", "F18p85"], lacuna=LAC('"adipocyte polyhedral compression"')),
 au("sem-membrana", "The lipid droplet of the adipocyte is not wrapped by a {{c1::membrane}}, so the lipid lies in direct contact with the cytosol",
    "V-prova", "B2", "gotícula sem membrana", 12, "falsa cobrada na P2 composta e nas V/F da aula (gotícula com membrana)",
    extra="Electron microscopy also shows smaller droplets, none of them membrane-bound.",
    itens=["L12", "F8p1", "L58", "F18p85", "F38p140"], lacuna=LAC('"lipid droplet not membrane-bound"')),
 au("solventes", "In routine sections organic {{c1::solvents}} remove the triglyceride, so each adipocyte shows only a thin ring of cytoplasm around an empty space",
    "V-prova", "B2", "por que a célula parece vazia", 14, "lâmina 14, Junqueira e critério do simulado de lâminas",
    extra="Frozen sections stained with Sudan keep and color the fat orange." + IMG("hi03-unilocular-he.png"),
    itens=["L14", "F38p140", "F32p6"], lacuna=LAC('"routine histology lipid removed solvents empty"')),
 au("lamina-septos", "Each unilocular adipocyte is wrapped by its own {{c1::basal lamina}}, and septa carry vessels and nerves from which reticular fibers hold the cells",
    "A-aula", "B2", "lâmina basal e septos", 16, "itens das lâminas 14–16, da monitoria e do Junqueira",
    extra="Reticular fibers are type III collagen.",
    itens=["L16", "F19p1", "F5p24", "F38p140", "F18p83"], lacuna=LAC('"adipocyte basal lamina septa reticular fibers"')),
 au("id-branco", "Large empty-looking cells packed like soap foam, each with a <u>flattened nucleus</u> pushed to the edge, form {{c1::unilocular}} adipose tissue" + FIG("hi03-id-branco.png"),
    "V-prova", "B2", "reconhecer o unilocular", 12, "leitura cobrada na P2 (figura A × B), no simulado e na monitoria prática",
    extra="Only a thin rim of cytoplasm is left once the fat is dissolved.",
    itens=["F32p1", "F32p5", "F19p8", "F19p9", "F17p3", "F8p5", "F32p6"], lacuna=LAC('"white adipose tissue histology image"')),
 au("vascularizacao", "The unilocular tissue has more capillary volume per volume of cytoplasm than muscle because its fat must be {{c1::deposited}} and removed quickly",
    "A-aula", "B2", "vascularização abundante", 14, "Junqueira (p. 140) e a falsa da monitoria (pouco vascularizado)",
    extra="The monitoria marks 'poorly vascularized' as false for this reason.",
    itens=["F38p140", "F19p5", "F5p24"], lacuna=LAC('"adipose tissue vascularization capillary"')),

 # ───────── B3 · deposição e mobilização ─────────
 au("reserva-sem-agua", "Triglyceride is hydrophobic, so it is stored with almost no {{c1::water}} and yields about 9 kcal/g against 4 for glycogen",
    "V-pilar", "B3", "por que a gordura é boa reserva", 17, "lâmina 17, monitoria e Junqueira",
    extra="Glycogen carries water bound to it, which makes it a bulkier store.",
    itens=["L17", "F19p2", "F38p140", "F18p86"], lacuna=LAC('"triglyceride anhydrous energy storage kcal"')),
 au("origens-tag-org", ORG("<b>Stored triglyceride</b> comes from:<br><br>Dietary fat carried from the gut: {{c1::chylomicrons}}<br>Fat made in the liver: {{c1::VLDL}}<br>Synthesis in the adipocyte itself, from: {{c1::glucose}}"),
    "V-pilar", "B3", "três origens do triglicerídeo", 24, "lista das lâminas 20–26, da monitoria (Q4) e do Junqueira", organizador=True,
    extra="VLDL stands for very-low-density lipoprotein.",
    itens=["L18", "L20", "L22", "L24", "F19p2", "F19p5", "F38p141", "F18p86"], lacuna=LAC('"three sources triglyceride adipocyte"')),
 K(1475966763156, "A-aula", "B3", "lipase lipoproteica", 20, "enzima que hidrolisa o triglicerídeo das lipoproteínas", itens=["L20", "L22", "F38p141"]),
 sh(1794896366007, "azul", "B3", "LPL perto do adipócito", 20, "A-aula: cópia NEBLI viva (UC02 Bioquímica) da hidrólise do quilomícron junto ao adipócito", itens=["L20"]),
 au("lpl-capilar", "The adipocyte makes <b>lipoprotein lipase</b> but exports it to the capillary {{c1::endothelium}}, so lipoproteins are split in the blood and only fatty acids and glycerol enter the cell",
    "A-aula", "B3", "LPL no endotélio", 20, "Junqueira (p. 141) e monitoria (Q4)",
    extra="Inside the adipocyte the fatty acids are re-esterified into triglyceride." + IMG("hi03-deposicao-mobilizacao.png"),
    itens=["F38p141", "F19p2", "F19p5", "F5p24"], duplicacao_ok="ganho: quem produz a enzima e onde ela age; o AnKing só diz o que ela hidrolisa", lacuna=LAC('"lipoprotein lipase made by adipocyte capillary endothelium"')),
 sh(1794896363163, "azul", "B3", "reesterificação", 20, "A-aula: cópia NEBLI viva da reesterificação no adipócito", itens=["L20", "F19p2"]),
 K(1475966765801, "R-detalhe", "B3", "insulina ativa a LPL", 25, "regulação da LPL pela insulina", itens=["L25"], fields_override={"Text": "<b>Lipoprotein lipase</b> (LPL) is activated, by <u>positive feedback</u>, by {{c1::insulin}} and by {{c2::apolipoprotein C-II}}"}),
 sh(1791054011372, "azul", "B3", "insulina e GLUT4", 25, "A-aula: cópia NEBLI viva da entrada de glicose pela insulina", itens=["L25", "F38p141"]),
 sh(1791729320214, "verde", "B3", "insulina deposita gordura", 25, "V-hy: cópia NEBLI viva do efeito da insulina no adiposo", itens=["L25", "F19p2"]),
 sh(1791729320636, "azul", "B3", "glucagon e lipólise", 25, "A-aula: cópia NEBLI viva do efeito do glucagon", itens=["L25"]),
 au("norepinefrina-lipolise", "In fasting, cold or exercise, {{c1::norepinephrine}} from sympathetic endings raises cyclic AMP in the adipocyte and activates <b>hormone-sensitive lipase</b>",
    "V-pilar", "B3", "gatilho da lipólise", 27, "lâmina 27, Junqueira, Liao e monitoria (Q4)",
    extra="Epinephrine, glucagon and cortisol add to it, while insulin blocks it.",
    itens=["L27", "F38p141", "F18p87", "F19p6", "F19p2", "L58"], lacuna=LAC('"norepinephrine sympathetic lipolysis cAMP hormone-sensitive lipase"')),
 sh(1791647349946, "azul", "B3", "HSL quebra o triglicerídeo", 27, "A-aula: cópia NEBLI viva da hidrólise pela lipase hormônio-sensível", itens=["L27"]),
 sh(1791647350071, "azul", "B3", "HSL induzida", 27, "A-aula: cópia NEBLI viva dos indutores da lipase hormônio-sensível", itens=["L27", "F19p2"]),
 sh(1791647350296, "azul", "B3", "insulina inibe a HSL", 27, "A-aula: cópia NEBLI viva da inibição pela insulina", itens=["L27", "L25"]),
 sh(1791729321012, "azul", "B3", "ácidos graxos na albumina", 27, "A-aula: cópia NEBLI viva do transporte pela albumina", itens=["L27", "F38p141", "F18p87"]),
 sh(1791647350421, "azul", "B3", "glicerol ao fígado", 27, "A-aula: cópia NEBLI viva do destino do glicerol", itens=["L27", "F38p141"]),

 # ───────── B4 · funções e distribuição ─────────
 au("funcoes-mecanicas-org", ORG("<b>Unilocular fat</b> functions by where it lies:<br><br>Under the skin, conducts heat poorly: {{c1::thermal insulation}}<br>In palms and soles: {{c1::shock absorption}}<br>Around organs, holding them in place: {{c1::protection}}"),
    "A-aula", "B4", "funções mecânicas", 40, "lista acumulativa das lâminas 28–40 e da monitoria", organizador=True,
    extra="Fat also fills spaces, as in the yellow bone marrow.",
    itens=["L28", "L40", "F19p3", "F18p86", "F38p140"], lacuna=LAC('"adipose functions insulation cushion protection"')),
 au("funcoes-sistemicas-org", ORG("<b>Unilocular fat</b> beyond mechanics:<br><br>Largest energy store of the body: {{c1::reserve}}<br>Sex-specific body contours: {{c1::body shaping}}<br>Leptin, growth factors and cytokines: {{c1::endocrine}} function"),
    "A-aula", "B4", "funções sistêmicas", 40, "lista das lâminas 32–40, monitoria e V/F da aula", organizador=True,
    extra="It is considered an endocrine organ.",
    itens=["L40", "L37", "F19p3", "F19p6", "L58"], lacuna=LAC('"adipose tissue endocrine organ functions"')),
 KH("medula-amarela", 1792603707387, "R-detalhe", "B4", "medula óssea amarela", 40, "IO do Kenhub (preenchimento)", itens=["F19p3", "F18p86"]),
 au("paniculo-hormonios", "The subcutaneous fat layer, the panniculus adiposus, is even in the newborn, but in adults sex and adrenal {{c1::hormones}} decide where fat is deposited",
    "A-aula", "B4", "distribuição regulada", 31, "lâmina 31 e Junqueira",
    extra="Visceral fat dominates in men, subcutaneous fat of hips and thighs in women.",
    itens=["L31", "F38p140", "F19p3", "F5p23"], lacuna=LAC('"panniculus adiposus sex hormones distribution"')),
 au("subcutaneo-visceral", "Fat between the abdominal organs drains into the liver's portal circulation and is more metabolically active than fat under the skin, so {{c1::visceral}} fat carries more risk of metabolic disease",
    "A-aula", "B4", "subcutâneo × visceral", 33, "lâmina 33, monitoria e Liao",
    extra="Visceral depots are mesenteric, omental and retroperitoneal." + IMG("hi03-subcutaneo-visceral.png"),
    itens=["L33", "F19p3", "F18p87", "F19p5"], lacuna=LAC('"visceral versus subcutaneous fat risk"')),
 au("mobilizacao-ordem", "In starvation fat is used first from subcutaneous, mesenteric and retroperitoneal depots, while the {{c1::pads}} of hands and feet resist",
    "V-prova", "B4", "ordem de mobilização", 34, "lâmina 34, Junqueira e incorreta da monitoria (Q6 d)",
    extra="Those pads have a mechanical role, so the body keeps them.",
    itens=["L34", "F38p140", "F19p6"], lacuna=LAC('"fat mobilization order hand foot pads"')),
 au("leptina-proporcional", "Adipocytes secrete <b>leptin</b> in proportion to their fat mass, so it tells the {{c1::hypothalamus}} how large the energy store is",
    "V-prova", "B4", "leptina informa a reserva", 38, "lâmina 38, Junqueira e incorreta da monitoria (Q5 b)",
    extra="It lowers food intake and raises energy expenditure; it also acts on puberty and immunity.",
    itens=["L38", "L37", "F38p141", "F19p3", "F19p6", "F5p24"], lacuna=LAC('"leptin proportional fat mass hypothalamus"')),
 sh(1792241678272, "verde", "B4", "leptina diminui o apetite", 38, "V-hy: cópia NEBLI viva da leptina", itens=["L38"]),
 sh(1792241680348, "azul", "B4", "leptina alta no obeso", 38, "A-aula: cópia NEBLI viva (resistência à leptina)", itens=["L38", "F19p3"]),

 # ───────── B5 · obesidade ─────────
 au("hipertrofica-hiperplasica", "Adults rarely form new adipocytes, so adult obesity is {{c1::hypertrophic}}, whereas in childhood precursors still divide and obesity can be {{c1::hyperplastic}}",
    "V-prova", "B5", "hipertrófica × hiperplásica", 41, "lâmina 41, Junqueira e V/F da monitoria (Q7)",
    extra="Overfeeding newborns multiplies precursors, with effects that last for life.",
    itens=["L41", "F38p142", "F19p4", "F19p6"], lacuna=LAC('"hypertrophic hyperplastic obesity adipocyte number"')),
 au("macrofagos-m1", "As adipocytes enlarge, the anti-inflammatory macrophages of lean fat give way to infiltrating {{c1::M1}} macrophages, whose cytokines cause insulin resistance",
    "A-aula", "B5", "inflamação do tecido obeso", 42, "esquema da lâmina 42",
    extra="Lean fat holds M2 macrophages; obese fat also secretes less adiponectin.",
    itens=["L42", "F19p4"], lacuna=LAC('"obese adipose M1 macrophage inflammation"')),
 sh(1791593465568, "azul", "B5", "TNF e resistência à insulina", 42, "A-aula: cópia NEBLI viva (UC03) do TNF do tecido adiposo inflamado", itens=["L42"]),

 # ───────── B6 · multilocular ─────────
 au("multilocular", "Brown adipocytes are smaller and polygonal, with a central round nucleus and many small droplets among abundant {{c1::mitochondria}}, because they burn their fat in place",
    "V-pilar", "B6", "morfologia do multilocular", 45, "lâminas 45–46, monitoria, Junqueira e simulado",
    extra="Their mitochondria have long cristae, and capillaries are dense." + IMG("hi03-multilocular-desenho.png"),
    itens=["L45", "F19p1", "F38p143", "F18p88", "F5p24", "F5p25", "F38p144"], lacuna=LAC('"brown adipocyte mitochondria central nucleus"')),
 au("id-marrom", "Polygonal cells with a <u>central round nucleus</u> and a pink, foamy cytoplasm full of small vacuoles form {{c1::multilocular}} adipose tissue" + FIG("hi03-id-marrom.png"),
    "V-prova", "B6", "reconhecer o multilocular", 45, "leitura cobrada na P2 (figura B), no simulado e na monitoria prática",
    extra="The pink color comes from the many mitochondria.",
    itens=["F32p1", "F32p3", "F32p4", "F32p6", "F19p8", "F19p9", "F17p4", "F8p5"], lacuna=LAC('"brown adipose tissue histology image"')),
 au("id-misto", "In this field, large clear unilocular cells sit beside <u>smaller foamy cells</u> with central nuclei, which are {{c1::multilocular}} adipocytes" + FIG("hi03-id-misto.png"),
    "A-aula", "B6", "mosaico branco e marrom", 47, "simulado (questões 4 e 7) e mistura da lâmina 47",
    extra="Mixed depots are typical outside the pure interscapular fat of the newborn.",
    itens=["F32p2", "F32p4"], lacuna=LAC('"mixed white and brown adipose image"'),
    duplicacao_ok="ganho: discriminar os dois tipos no mesmo campo; o outro card de imagem mostra o marrom puro"),
 KH("marrom", 1792501087773, "A-aula", "B6", "tecido adiposo marrom", 47, "IO do Kenhub", itens=["L47"]),
 au("cor-parda", "Brown fat owes its color to the {{c1::cytochromes}} of its many mitochondria and to its dense capillary network, not to the lipid",
    "A-aula", "B6", "por que é pardo", 45, "Junqueira, resumo P2 e falsa da monitoria (Q8 c cita só as mitocôndrias)",
    extra="Unilocular fat is yellow from carotenes dissolved in the lipid.",
    itens=["F38p142", "F5p24", "F19p7", "F18p84", "F5p23"], lacuna=LAC('"brown fat color cytochromes"')),
 au("recem-nascido", "Newborns cannot yet warm up well by shivering, so they rely on {{c1::brown}} fat, which lies in defined depots of the neck, back and around large vessels",
    "V-prova", "B6", "multilocular no recém-nascido", 47, "lâminas 47–53, Junqueira e monitoria",
    extra="This tissue does not grow after birth, so little is left in adults." + IMG("hi03-recem-nascido.png"),
    itens=["L47", "F38p143", "F38p144", "F19p4", "F18p88"], lacuna=LAC('"brown fat newborn nonshivering thermogenesis"')),
 au("inervacao-simpatica", "In multilocular fat <b>sympathetic</b> endings reach the cells themselves, whereas in unilocular fat they end mostly on the {{c1::vessels}}",
    "R-detalhe", "B6", "inervação do adiposo", 50, "Junqueira (p. 141) e tabela da lâmina 57",
    extra="Direct innervation lets brown fat respond to cold within minutes.",
    itens=["F38p141", "L57", "F18p88"], lacuna=LAC('"sympathetic innervation brown versus white fat"')),
 au("ucp1-calor", "In brown fat <b>UCP-1</b> lets protons return to the matrix without passing through ATP synthase, so oxidizing fatty acids yields {{c1::heat}} instead of ATP",
    "V-pilar", "B6", "termogênese pela UCP-1", 51, "lâminas 50–51, prova (termogênese) e monitoria (Q9)",
    extra="The dense capillaries carry the warmed blood to the whole body." + IMG("hi03-ucp1.png"),
    itens=["L50", "L51", "F38p143", "F5p25", "F19p7", "F18p89", "F8p1", "L58"], lacuna=LAC('"UCP-1 proton leak heat instead of ATP"')),
 sh(1791647352594, "verde", "B6", "termogenina desacopla", 51, "V-hy: cópia NEBLI viva (UC01) da termogenina", itens=["L51"]),
 sh(1794547303708, "azul", "B6", "desacoplador cai o gradiente", 51, "A-aula: cópia NEBLI viva (UC01) do efeito do desacoplador", itens=["L51"]),
 sh(1794547306107, "azul", "B6", "consumo de O2 aumenta", 51, "A-aula: cópia NEBLI viva (UC01) do consumo de oxigênio", itens=["L51"]),
 au("hibernacao", "Animals waking from hibernation, and their thermal images, show that sympathetic stimulation of {{c1::brown}} fat warms the blood sent to the rest of the body",
    "R-detalhe", "B6", "despertar da hibernação", 52, "lâmina 52 e Junqueira (p. 144)",
    extra="The interscapular depot glows on the thermography." + IMG("hi03-termografia.png"),
    itens=["L52", "F38p144"], lacuna=LAC('"brown fat hibernation arousal thermography"'),
    duplicacao_ok="ganho: o despertar da hibernação; o card do recém-nascido pergunta a idade"),
 au("marrom-adulto", "PET scans show active brown fat in adults that rises with {{c1::cold}} exposure and is reduced in obesity",
    "V-prova", "B6", "marrom no adulto", 54, "lâmina 54, Liao, falsa das V/F da aula e da monitoria (Q8 b)",
    extra="It was once thought to work only in the first months of life.",
    itens=["L54", "F18p90", "F19p7", "L58", "F8p1"], lacuna=LAC('"brown fat adults PET cold obesity"')),
 au("irisina-bege", "Exercising muscle releases {{c1::irisin}}, which makes white adipocytes express UCP-1 and look like brown ones, forming beige fat",
    "A-aula", "B6", "tecido bege", 55, "lâmina 55, monitoria e Liao",
    extra="The book still says one type of fat does not turn into the other: the beige finding is more recent." + IMG("hi03-irisina.png"),
    itens=["L55", "F19p4", "F18p91", "F38p144"], lacuna=LAC('"irisin exercise beige browning"')),

 # ───────── B7 · linhagens ─────────
 au("myf5", "Brown adipocytes come from <u>Myf5-positive</u> mesodermal stem cells shared with skeletal {{c1::muscle}}, while white adipocytes come from Myf5-negative cells",
    "A-aula", "B7", "linhagens distintas", 56, "lâmina 56 e tabela da lâmina 57",
    extra="PRDM16 and PGC-1α drive the brown program, PPARγ and C/EBP the white one." + IMG("hi03-linhagens.png"),
    itens=["L56", "L57"], lacuna=LAC('"brown adipocyte Myf5 skeletal muscle lineage"')),
]

CARDS += [
 au("termogenese-org", ORG("<b>Nonshivering thermogenesis</b> in brown fat, in order:<br><br>Sympathetic endings on the cells release: {{c1::norepinephrine}}<br>Freed fatty acids are then: {{c1::oxidized}} in the mitochondria<br>Protons return through UCP-1, so the energy leaves as: {{c1::heat}}"),
    "V-pilar", "B6", "sequência da termogênese", 50, "lâminas 50–51 e questão 9 da monitoria (achado do Revisor Mestre)", organizador=True,
    extra="The dense capillary network then carries the heat to the body<br>UCP-1 = uncoupling protein 1",
    itens=["L50", "L51", "F19p7", "F38p143"], lacuna=LAC('"brown fat thermogenesis sequence"'),
    duplicacao_ok="ganho: a sequência inteira em ordem; os avulsos cobram cada passo isolado"),
 au("adipocinas-sistemica", "In obesity, altered adipokines lower glucose uptake in {{c1::muscle}} and raise glucose output from the {{c1::liver}}, so <b>insulin resistance</b> becomes systemic",
    "A-aula", "B5", "resistência à insulina sistêmica", 42, "falta do revisor (esquema da lâmina 42)",
    extra="Adiponectin falls while leptin, TNF-α and IL-6 rise<br>TNF-α = tumor necrosis factor α, IL-6 = interleukin 6",
    itens=["L42"], lacuna=LAC('"adipokines insulin resistance muscle liver"')),
 au("peso-corporal", "In people of normal weight, adipose tissue is about {{c1::20 to 25}}% of body weight in women, against 15 to 20% in <b>men</b>",
    "R-detalhe", "B4", "proporção do peso corporal", 31, "falta do revisor (Junqueira, pdf 140)",
    extra="The difference follows the sex-hormone control of where fat is deposited",
    itens=["F38p140"], lacuna=LAC('"adipose tissue percentage body weight women men"')),
 sh(1794828452294, "azul", "B3", "receptor β3 e lipólise", 27, "A-aula: cópia NEBLI viva (UC07) do receptor β3 que aumenta a lipólise (achado do revisor sobre a varredura)", itens=["L27", "F19p2"]),
]

BOLD = {"especializado": "Adipocytes", "lipoblasto": "mesenchymal cell", "poliedrico": "press on each other", "sem-membrana": "lipid droplet",
        "solventes": "routine sections", "lamina-septos": "own", "reserva-sem-agua": "hydrophobic", "paniculo-hormonios": "panniculus adiposus",
        "subcutaneo-visceral": "portal circulation", "vascularizacao": "capillary volume", "id-branco": "soap foam", "id-marrom": "Polygonal cells", "id-misto": "large clear", "mobilizacao-ordem": "starvation", "hipertrofica-hiperplasica": "Adults",
        "macrofagos-m1": "adipocytes enlarge", "multilocular": "burn", "cor-parda": "color", "recem-nascido": "shivering",
        "hibernacao": "hibernation", "marrom-adulto": "PET scans", "irisina-bege": "Exercising muscle", "epitelioide": "epithelioid", "myf5": "Brown adipocytes"}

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
 "hi03-histogenese.png": "lâmina 7: célula-tronco mesenquimal originando fibroblasto e lipoblasto, que dá adipócito unilocular ou multilocular (rótulos em português)",
 "hi03-branco-marrom-desenho.png": "lâmina 10: desenho do adipócito branco (uma gotícula LV, núcleo N) e do marrom (várias gotículas, mitocôndrias M)",
 "hi03-unilocular-he.png": "lâmina 14: micrografias do unilocular com espaços vazios e núcleos achatados na borda",
 "hi03-deposicao-mobilizacao.png": "lâmina 27: esquema de deposição e mobilização (lipase lipoproteica no capilar, lipase sensível a hormônio, albumina)",
 "hi03-subcutaneo-visceral.png": "lâmina 33: corte do abdome com depósitos subcutâneos e viscerais rotulados",
 "hi03-multilocular-desenho.png": "lâmina 45: desenho do adipócito marrom com várias gotículas, mitocôndrias e terminação nervosa",
 "hi03-multilocular-he.png": "lâmina 46: micrografias do multilocular",
 "hi03-ucp1.png": "lâmina 51: acoplamento pela ATP sintase × desacoplamento pela UCP com saída de calor",
 "hi03-termografia.png": "lâmina 52: morcego e termografia do depósito interescapular aquecido",
 "hi03-irisina.png": "lâmina 55: músculo em exercício liberando irisina que leva o branco a ficar parecido com o marrom",
 "hi03-linhagens.png": "lâmina 56: célula-tronco Myf5-positiva (marrom e mioblasto) × Myf5-negativa (branco e bege)",
 "hi03-id-branco.png": "simulado questão 5: unilocular com espaços claros e núcleos achatados, sem rótulo",
 "hi03-id-marrom.png": "simulado questão 2: multilocular eosinófilo com várias gotículas e núcleos centrais, sem rótulo",
 "hi03-id-misto.png": "simulado questão 4: unilocular grande ao lado de multilocular espumoso, sem rótulo",
 "hi03-recem-nascido.png": "lâmina 48: recém-nascido com depósitos de multilocular puro (amarelo) e misto (vinho); legenda cortada (tinha erro de grafia)",
}
REVISAO = {}
ESCOPO = {"objetivo": "Tecido adiposo unilocular e multilocular: origem, morfologia e reconhecimento na lâmina, deposição e mobilização dos lipídios, funções e leptina, obesidade hipertrófica × hiperplásica, termogênese pela UCP-1, marrom no recém-nascido e no adulto, bege e linhagens.",
          "centrais": [["definição e classificação", "especializado", "classificacao-org"], ["unilocular", "sem-membrana", "solventes", "id-branco", "reserva-sem-agua", "origens-tag-org", "norepinefrina-lipolise"],
                       ["multilocular", "multilocular", "id-marrom", "ucp1-calor", "recem-nascido", "marrom-adulto"]],
          "exemplos": ["obesidade como exemplo do unilocular", "morcego hibernante"], "outras_aulas": ["bioquímica do metabolismo de lipídios (UC02 janela B)", "cadeia respiratória (UC01)", "medula óssea (hematopoese)"]}
ESCOPO["centrais"].append(["núcleo verde: características e reconhecimento cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
