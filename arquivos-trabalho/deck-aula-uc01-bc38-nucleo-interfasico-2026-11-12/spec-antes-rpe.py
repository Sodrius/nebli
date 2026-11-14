# Especificação — Núcleo interfásico (UC01 P3, Biologia Celular; 47 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {}
STRIP_IMG = {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bc38-20261112a"
SHORT = "u1bc38"
LESSON = "2026-uc01-biologia-celular-38-nucleo-interfasico"
DECK = "NEBLI::UC01::P3::Biologia Celular::38 Núcleo interfásico"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
_FIGS = [4, 9, 11, 14, 19, 21, 22, 28, 35, 33, 39, 42, 43, 44]
MEDIA = {f"bc38-s{n}.png": f"img/bc38-s{n}.png" for n in _FIGS}
IMG = lambda n: f'<img src="bc38-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Palavra-chave (12/11/2026) em AnKing e Referências Externas, 10 consultas (busca/anking.txt: exportin/NES, importin/NLS/Ran, nuclear pore, lamin/laminopathy, rRNA/nucleolus, "
         "histone/nucleosome, heterochromatin, centromere/CENP, chromosome territory, speckle/Cajal); notas NEBLI vivas da Biologia Molecular (UC01 BM20 e UC03 BM46/52) e da aula 14. ")
EXCLUIDOS = [
 (1467771924957, "progéria por telomerase: não dada na aula"),
 (1467833846822, "RNA polimerase III faz tRNA e 5S: já instalada como nota NEBLI 1792082057314, associada"),
 (1553961868233, "nucléolo faz ribossomos (MCAT): coberto por notas da 14 e pelo autoral subunidades"),
 (1467682236755, "metilação de histona reprime: regulação gênica (Biologia Molecular 37); a aula só cita as modificações"),
 (1554573240374, "acetilação aumenta acessibilidade (MCAT): já há nota NEBLI 1791627547302 associada"),
 (1467682104886, "H1 não forma par: repete 1791631343217 (pares do octâmero)"), (1467682127205, "função da H1: repete 1791631343342"), (1467682210281, "10 nm sem H1: repete 1791631343090"),
]
FORA_DO_RECORTE = []
A_ = "A-bc38"
LAC_ = ("busquei em AnKing e Referências Externas por palavra (10 termos: exportina/NES, importina/NLS/Ran, poro, laminas/laminopatias, rRNA/nucléolo, histonas/nucleossomo, "
        "heterocromatina, centrômero/CENP, territórios, speckles/Cajal) e nas notas NEBLI vivas da Biologia Molecular e da aula 14; nenhum card cobra esta relação do item como a aula ensina")

CARDS = [
 # ── B1 por que ter núcleo (lâmina 2)
 au('nucleo-introns', 'Separating <b>transcription</b> in the nucleus from translation in the cytoplasm let eukaryotes evolve genes with {{c1::introns}}, removed before the mRNA reaches the ribosomes',
    'A-aula', A_, 'genes complexos', 2, "lâmina 2 e resumo dos veteranos",
    extra='In bacteria ribosomes start on mRNA still being made, so there is no time to splice.<br>The nucleus also protects the genome and adds levels of regulation.', itens=['L2', 'F55-1'], lacuna=LAC_),
 sh(1794533834132, 'verde', A_, 'núcleo separa transcrição de tradução', 2, "nota NEBLI viva (14 Compartimentos I)", itens=['L2']),
 # ── B2 envelope (lâminas 3–6)
 au('envelope-partes', ORG('<b>Nucleus</b> structure:<br><br>- two bilayers with pores, outer one continuous with the ER: {{c1::nuclear envelope}}<br>- intermediate filament mesh under the inner membrane: {{c1::nuclear lamina}}<br>- DNA with proteins filling the nucleoplasm: {{c1::chromatin}}<br>- dense ribosome factory without membrane: {{c1::nucleolus}}'),
    'V-pilar', A_, 'partes do núcleo', 4, "lâminas 3–5",
    extra='The envelope lets the nucleus keep biochemistry distinct from the cytoplasm.<br><br>' + IMG(4), itens=['L3', 'L4', 'L5'], organizador=True, lacuna=LAC_),
 sh(1794533837783, 'verde', A_, 'envelope de duas membranas', 6, "nota NEBLI viva (14 Compartimentos I) que diz a lâmina 6", itens=['L6', 'L3']),
 # ── B3 lâmina (lâminas 7–12)
 au('laminas-membrana', 'The nuclear <b>lamins</b> are held on the inner nuclear membrane by proteins such as {{c1::emerin}} and lamin receptors, and they anchor chromatin',
    'A-aula', A_, 'laminas presas à membrana interna', 9, "lâminas 7–10 e resumo dos veteranos",
    extra='Lamins A, B1, B2 and C are 60 to 80 kDa intermediate filaments that also attach to the membrane by prenylation.<br><br>' + IMG(9), itens=['L7', 'L8', 'L9', 'L10', 'F55-2'], lacuna=LAC_),
 sh(1794532771113, 'azul', A_, 'laminas em todos os núcleos', 8, "nota NEBLI viva (10 Técnicas e citoesqueleto)", itens=['L8']),
 sh(1794533838133, 'verde', A_, 'laminas fosforiladas na mitose', 11, "nota NEBLI viva (14 Compartimentos I) que diz a lâmina 11", itens=['L11', 'F55-6']),
 au('envelope-mitose', 'At mitosis the <b>nuclear envelope</b> breaks into {{c1::vesicles}} and its pores come apart, and in telophase these fragments fuse around the chromosomes',
    'A-aula', A_, 'envelope desmonta e remonta', 11, "lâmina 11 e resumo dos veteranos",
    extra='Cdk1 (Cdc2) phosphorylates the lamins and pore proteins to trigger the breakdown.<br><br>' + IMG(11), itens=['L11', 'F55-6', 'LV3'], lacuna=LAC_),
 au('laminopatia', 'Mutations in <b>nuclear lamins</b>, as in Emery-Dreifuss {{c1::muscular dystrophy}}, weaken the nucleus of cells under mechanical stress',
    'R-detalhe', A_, 'exemplo: laminopatias', 12, "exemplo da lâmina 12",
    extra='Charcot-Marie-Tooth disease is another laminopathy shown in the lecture.', itens=['L12'], lacuna=LAC_),
 # ── B4 poro (lâminas 13–18)
 sh(1794533838384, 'verde', A_, 'poro: difusão até ~20 kDa', 13, "nota NEBLI viva (14 Compartimentos I) que diz a lâmina 13", itens=['L13']),
 au('poro-estrutura', 'The <b>nuclear pore complex</b>, about 125 MDa and built from many nucleoporins, has {{c1::eightfold}} symmetry, with cytosolic fibrils and a nuclear basket',
    'A-aula', A_, 'estrutura do poro', 14, "lâminas 13–18 e apostila",
    extra='Its central channel is filled with FG-repeat nucleoporins that form a hydrophobic filter.<br><br>' + IMG(14), itens=['L14', 'L15', 'L16', 'L17', 'L18', 'L13', 'F1-1'], lacuna=LAC_),
 # ── B5 transporte nuclear (lâminas 19–23)
 au('nls-experimento', 'Changing a single lysine of the <b>nuclear localization signal</b> of the T antigen to threonine leaves the protein in the {{c1::cytoplasm}}',
    'A-aula', A_, 'experimento do NLS', 19, "lâmina 19",
    extra='So the signal is necessary for import.<br>Transcription factors and cell-cycle regulators enter the nucleus this way.<br><br>' + IMG(19), itens=['L19'], lacuna=LAC_),
 sh(1794533838632, 'verde', A_, 'NLS e importina', 20, "nota NEBLI viva (14 Compartimentos I)", itens=['L20', 'F55-3']),
 sh(1794533838885, 'azul', A_, 'Ran-GTP solta a carga', 20, "nota NEBLI viva (14 Compartimentos I)", itens=['L20', 'L23']),
 au('exportina', 'Proteins leave the nucleus when an {{c1::exportin}} binds their <b>nuclear export signal</b> together with Ran-GTP, and the cargo is released once GTP is hydrolyzed in the cytoplasm',
    'V-prova', A_, 'NES e exportina', 21, "lâminas 21–23 e resumo dos veteranos",
    extra='Import uses an importin and a nuclear localization signal, so the Ran gradient sets direction both ways.<br><br>' + IMG(21), itens=['L21', 'L23', 'F55-3'], lacuna=LAC_),
 au('poro-trafego', 'Each nuclear pore moves up to about a thousand <b>macromolecules</b> per second, but ribosomes leave only as separate {{c1::subunits}}',
    'R-detalhe', A_, 'tráfego pelo poro', 22, "lâmina 22 e apostila",
    extra='mRNAs leave packaged as mRNPs, while DNA and assembled histones stay in the nucleus.<br><br>' + IMG(22), itens=['F1-2'], lacuna=LAC_),
 # ── B6 cromatina (lâminas 24–31)
 au('dna-no-nucleo', 'A human cell packs about {{c1::2 m}} of DNA, some 6 billion bases, into a <b>nucleus</b> about 10 µm wide, and it must stay accessible to replication and transcription', 'A-aula', A_, 'quanto DNA cabe no núcleo', 24, "lâmina 24", extra='So chromatin is folded in levels that can open locally without tangling.', itens=['L24'], lacuna=LAC_),
 sh(1794532900709, 'verde', A_, 'cromatina e funções', 25, "nota NEBLI viva (Biologia Molecular 20)", itens=['L25']),
 au('hetero-tipos', ORG('<b>Heterochromatin</b> types:<br><br>- never transcribed in any cell, such as centromeric satellite DNA: {{c1::constitutive}}<br>- silenced in one cell type but active in others: {{c1::facultative}}'),
    'V-pilar', A_, 'constitutiva × facultativa', 25, "lâmina 25 e resumo dos veteranos",
    extra='So different cell types have different amounts of heterochromatin.<br>The inactive X chromosome is facultative heterochromatin.', itens=['L25', 'F55-4', 'F56-2'], organizador=True, lacuna=LAC_),
 sh(1791631345867, 'azul', A_, 'heterocromatina escura na ME', 25, "nota NEBLI viva (UC03 BM52) para a micrografia da P3", itens=['F56-1', 'L25']),
 sh(1791631345990, 'azul', A_, 'eucromatina clara na ME', 25, "nota NEBLI viva (UC03 BM52) para a micrografia da P3", itens=['F56-1', 'L25']),
 sh(1794533839132, 'verde', A_, 'cromatina na interfase × mitose', 26, "nota NEBLI viva (14 Compartimentos I) que diz a lâmina 26", itens=['L26', 'F56-1']),
 sh(1794532900962, 'verde', A_, 'octâmero, quase duas voltas', 27, "nota NEBLI viva (Biologia Molecular 20)", itens=['L27', 'L28', 'F56-2', 'F55-7']),
 sh(1791631343467, 'azul', A_, 'histonas ricas em Lys/Arg', 27, "nota NEBLI viva (Biologia Molecular 20): histonas positivas (P3)", itens=['L27', 'F56-2']),
 sh(1791631343090, 'azul', A_, 'H1 e fibra de 30 nm', 28, "nota NEBLI viva (Biologia Molecular 20)", itens=['L28', 'F55-7', 'LV1']),
 sh(1794532901210, 'azul', A_, '147 pb e DNA de ligação', 28, "nota NEBLI viva (Biologia Molecular 20)", itens=['L28', 'L29', 'F55-7']),
 sh(1794532901462, 'verde', A_, 'níveis de compactação', 30, "nota NEBLI viva (Biologia Molecular 20) que diz a lâmina 30", itens=['L30', 'L31']),
 # ── B7 organização funcional (lâminas 32–40)
 au('territorios', 'In the <b>interphase nucleus</b> each chromosome occupies its own region, a {{c1::chromosome territory}}, instead of tangling with the others',
    'A-aula', A_, 'territórios cromossômicos', 32, "lâmina 32 e resumo dos veteranos",
    extra='The positions differ between tissues and organize the nucleus into functional domains.', itens=['L32'], lacuna=LAC_),
 au('vizinhanca', 'When a cell changes, a gene that moves into a nuclear neighborhood near the <b>envelope</b> and heterochromatin becomes {{c1::silenced}}',
    'A-aula', A_, 'vizinhanças nucleares', 33, "lâmina 33",
    extra='Genes moved into active neighborhoods become highly expressed.<br><br>' + IMG(33), itens=['L33', 'LV2'], lacuna=LAC_),
 au('bandas', 'Under the microscope, <b>chromosomes</b> show alternating condensed {{c1::bands}} and looser interbands',
    'R-detalhe', A_, 'bandas e interbandas', 35, "lâminas 34–35",
    extra='They reflect regions of different compaction along the same chromosome.<br><br>' + IMG(35), itens=['L34', 'L35'], lacuna=LAC_),
 sh(1791627547302, 'azul', A_, 'acetilação ativa a transcrição', 36, "nota NEBLI viva (UC03 BM46): modificação de histona da lâmina 36", itens=['L36', 'LV2']),
 au('cenpa', 'At the <b>centromere</b>, nucleosomes carry a {{c1::histone H3}} variant, and the kinetochore assembles on this chromatin, flanked by pericentric heterochromatin',
    'A-aula', A_, 'variante de H3 no centrômero', 39, "lâminas 36–40",
    extra='Histone variants and modifications mark regions with special jobs.<br><br>' + IMG(39), itens=['L36', 'L37', 'L38', 'L39', 'L40'], lacuna=LAC_),
 # ── B8 nucléolo (lâminas 41–44)
 sh(1794533837032, 'verde', A_, 'nucléolo e síntese proteica', 41, "nota NEBLI viva (14 Compartimentos I) que diz a lâmina 41", itens=['L41', 'F55-5']),
 sh(1794533837285, 'azul', A_, 'RNA polimerase I no nucléolo', 41, "nota NEBLI viva (cópia AnKing, 14)", itens=['L41']),
 au('rrna-45s', 'In the <b>nucleolus</b>, the tandem rRNA genes are transcribed into a {{c1::45S}} precursor that is cut into the 18S, 5.8S and 28S rRNAs',
    'V-prova', A_, 'pré-rRNA 45S', 42, "lâminas 41–42",
    extra='Transcribed spacers are removed, and nontranscribed spacers separate the genes.<br>The 5S rRNA is made outside the nucleolus.<br><br>' + IMG(42), itens=['L42', 'L41'], lacuna=LAC_),
 au('nucleolo-regioes', ORG('<b>Nucleolus</b> regions on electron microscopy:<br><br>- pale core holding the rDNA: {{c1::fibrillar center}}<br>- dense shell where rRNA is made: {{c1::dense fibrillar component}}<br>- outer zone of maturing ribosome particles: {{c1::granular component}}'),
    'A-aula', A_, 'regiões do nucléolo', 43, "lâmina 43 e resumo dos veteranos",
    extra='Nucleoli form at the nucleolar organizer regions of several chromosomes.<br><br>' + IMG(43), itens=['L43', 'F55-5'], organizador=True, lacuna=LAC_),
 au('subunidades', '<b>Ribosomal proteins</b> imported into the nucleolus join the rRNAs, and the ribosome leaves through the pores as the {{c1::40S}} and 60S subunits',
    'A-aula', A_, 'montagem das subunidades', 44, "lâmina 44",
    extra='The 18S rRNA goes to the small subunit, and the 28S, 5.8S and 5S to the large one.<br><br>' + IMG(44), itens=['L44'], lacuna=LAC_),
 sh(1794533837533, 'azul', A_, 'nucléolo na interfase', 41, "nota NEBLI viva (14 Compartimentos I)", itens=['F55-5']),
 # ── B9 outras estruturas (lâminas 45–46)
 sh(1794533836532, 'azul', A_, 'corpos sub-nucleares', 45, "nota NEBLI viva (14 Compartimentos I) que diz a lâmina 45", itens=['L45', 'L46']),
 au('speckles', 'Nuclear <b>speckles</b> store and supply the factors for mRNA {{c1::splicing}}',
    'A-aula', A_, 'speckles', 45, "lâminas 45–46",
    extra='GEMs handle snRNPs, Cajal bodies process selected RNAs, and PML bodies have unclear function.', itens=['L45', 'L46'], lacuna=LAC_),
 au("espaco-perinuclear", "The two bilayers of the <b>nuclear envelope</b> are separated by the {{c1::perinuclear space}}, which is continuous with the lumen of the ER", "A-aula", A_, "espaco-perinuclear", 3, "falta apontada pelo revisor único", extra="The outer membrane is continuous with the rough ER, so this gap is the same compartment as the ER lumen.<br><br><img src=\"bc38-s4.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L3'], lacuna=LAC_),
 au("poro-canal", "Small molecules diffuse through the <b>nuclear pore</b>, whereas large cargo goes through its central channel, which widens from about 9 nm to {{c1::40 nm}}", "A-aula", A_, "poro-canal", 14, "falta apontada pelo revisor único", extra="Gold-labeled cargo is seen crossing the middle of the pore.<br>Above about 20 kDa, transport is active.<br><br><img src=\"bc38-s22.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L14', 'L22'], lacuna=LAC_),
 au("poro-fg", "The central channel of the <b>nuclear pore</b> is filled with nucleoporins rich in {{c1::phenylalanine-glycine}} repeats, forming a hydrophobic filter", "A-aula", A_, "poro-fg", 14, "falta apontada pelo revisor único", extra="These FG repeats form a gel.<br>Small hydrophilic molecules slip through by diffusion, while large cargo needs a carrier.", itens=['F1-1'], lacuna=LAC_),
]
CORRECOES = {"laminas-membrana": ["A lipid tail added by {{c1::prenylation}} lets nuclear <b>lamins</b> insert into the inner nuclear membrane, where proteins such as emerin also hold them", "Lamins polymerize from dimers into filaments and anchor the heterochromatin that forms the dark rim of the nucleus.<br><br><img src=\"bc38-s9.png\" style=\"width:100%;max-width:700px;height:auto\">"], "envelope-mitose": ["At mitosis the <b>nuclear envelope</b> breaks into {{c1::vesicles}} and its pores come apart, and in telophase these fragments fuse around the chromosomes", "Cyclin-dependent kinase 1 (Cdk1, also called Cdc2) phosphorylates the lamins and pore proteins, which triggers the breakdown.<br><br><img src=\"bc38-s11.png\" style=\"width:100%;max-width:700px;height:auto\">"], "laminopatia": ["<b>Emery-Dreifuss muscular dystrophy</b> and Charcot-Marie-Tooth disease are {{c1::laminopathies}}, caused by defects in the protein mesh that supports the nuclear envelope", "A weak lamina leaves the nucleus fragile, so tissues under mechanical stress such as muscle and nerve are hit first."], "poro-estrutura": ["The <b>nuclear pore complex</b>, about 125 MDa and built from many nucleoporins, has {{c1::eightfold}} symmetry, with cytosolic fibrils and a nuclear basket", "It is the only route between cytoplasm and nucleoplasm, built from 60 to 100 proteins around a central channel.<br><br><img src=\"bc38-s14.png\" style=\"width:100%;max-width:700px;height:auto\">"], "exportina": ["A protein with a nuclear <b>export</b> signal leaves through the pore bound to an exportin and the GTPase {{c1::Ran}}, and the cargo is released when its GTP is hydrolyzed in the cytoplasm", "Import is the mirror image: in the nucleus Ran-GTP releases the cargo from the importin.<br>The exportin then returns alone to the nucleus.<br><br><img src=\"bc38-s21.png\" style=\"width:100%;max-width:700px;height:auto\">"], "poro-trafego": ["The <b>nuclear pore</b> exports mRNAs packaged with proteins as {{c1::mRNPs}} and ribosomes as separate subunits", "mRNP stands for messenger ribonucleoprotein particle.<br>Each pore passes 10 to 1000 macromolecules per second, but DNA and assembled histones stay inside."], "territorios": ["In the <b>interphase nucleus</b> chromosomes do not tangle, because each one occupies its own {{c1::territory}}", "The positions differ between tissues and organize the nucleus into functional domains."], "vizinhanca": ["When a cell changes, its genes can move between nuclear {{c1::neighborhoods}}: near the <b>envelope</b> and heterochromatin they are silenced, in active regions they are highly expressed", "Where a gene sits inside the nucleus helps switch its expression on or off.<br><br><img src=\"bc38-s33.png\" style=\"width:100%;max-width:700px;height:auto\">"], "bandas": ["Along a <b>chromosome</b>, bands and interbands reflect regions that differ in {{c1::compaction}}", "Bands are the more condensed regions and interbands the looser ones.<br><br><img src=\"bc38-s35.png\" style=\"width:100%;max-width:700px;height:auto\">"], "cenpa": ["At the <b>centromere</b>, nucleosomes carry a {{c1::histone H3}} variant that marks where the kinetochore assembles", "Pericentric heterochromatin flanks this core, and cohesin holds the sister chromatids together there.<br><br><img src=\"bc38-s39.png\" style=\"width:100%;max-width:700px;height:auto\">"], "subunidades": ["<b>Ribosomal proteins</b> imported into the nucleolus join the rRNAs there, and the subunits leave through the pores as {{c1::40S}} and {{c1::60S}}", "The 18S rRNA goes to the small subunit, and the 28S, 5.8S and 5S to the large one.<br><br><img src=\"bc38-s44.png\" style=\"width:100%;max-width:700px;height:auto\">"], "speckles": ["Nuclear <b>speckles</b> store and supply the factors for mRNA {{c1::splicing}}", "Cajal bodies process selected RNAs and GEMs (gemini of coiled bodies) handle snRNPs (small nuclear ribonucleoproteins).<br>PML (promyelocytic leukemia) bodies have unknown function."]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True
ESCOPO_ = {"objetivo": "núcleo interfásico: envelope, lâmina, poro e transporte, cromatina e sua organização, nucléolo",
          "centrais": [["núcleo", "hetero-tipos", "envelope-partes", "exportina", "hetero-tipos", "rrna-45s"]],
          "exemplos": ["laminopatia"],
          "outras_aulas": ["nucleossomo e compactação (Biologia Molecular 20, associadas)", "envelope, poro, importina e nucléolo básicos (14, associadas)", "regulação por modificação de histonas (Biologia Molecular 37)", "ciclo celular (40)"]}

for _c in CARDS:  # organizador: conjunto no mesmo índice (gate de indução, v8+)
    if _c.get('organizador'):
        _c['text'] = _re.sub(r'\{\{c\d+::', '{{c1::', _c['text'])
finalizar(CARDS, HERE, BUSCA)

from nebli.spec_lib import _call as _ac
_srcs = {c["src"]: c for c in CARDS if c["kind"] == "text"}
for _n in _ac("notesInfo", notes=list(_srcs)):
    _t = _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|strong|em)>", "", m.group(2)) + "}}", _t, flags=_re.S)
    _novo = _novo.replace("{{c1::very-long-chain fatty acids (VLCFA)}}", "{{c1::very-long-chain fatty acids}} (VLCFA)")
    _novo = _re.sub(r"\{\{c1::(Microfilaments|Intermediate filaments|Microtubules) \((e\.g\.,[^)]*)\)\}\}", lambda m: "{{c1::" + m.group(1) + "}} (" + m.group(2) + ")", _novo)
    if _novo != _t:
        _c = _srcs[_n["noteId"]]
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "formatação tirada de dentro da lacuna e exemplos (e.g.) postos fora dela para a lacuna ficar curta (gate 7); texto igual"
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"})

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = ESCOPO_
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
