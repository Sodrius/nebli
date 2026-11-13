# Especificação — Introdução às técnicas de Biologia Celular / Citoesqueleto (UC01 P1, Biologia Celular; 72 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {
 "rpe-fibra-multinucleada": {"Extra": "crédito da imagem retirado de baixo da figura (MODELOS C5: sem fonte embaixo); conteúdo igual"},
 "fil-estrutura": {"Extra": "crédito da imagem retirado de baixo da figura (MODELOS C5: sem fonte embaixo); conteúdo igual"},
 "fil-movimento": {"Extra": "crédito da imagem retirado de baixo da figura (C5); conteúdo igual"},
 "desmossomo-fi": {"Extra": "crédito da imagem retirado de baixo da figura (C5); conteúdo igual"},
 "mt-tubulina": {"Extra": "crédito da imagem retirado de baixo da figura (C5); conteúdo igual"},
 "mt-crescem-lento": {"Extra": "crédito da imagem retirado de baixo da figura (C5); conteúdo igual"},
 "cilio-9-2": {"Extra": "crédito retirado (C5) e acrescentados o golpe de potência/recuperação e o axonema da lâmina 47 da aula"},
 "dineina-axonemal": {"Extra": "crédito da imagem retirado de baixo da figura (C5); conteúdo igual"},
 "corpo-basal": {"Extra": "figura AnKing de 384 px fixos e crédito retirados (gate 8, C5); no lugar, a lâmina 52 da aula e a ligação com o centríolo"},
 "cinesina-anterograda": {"Extra": "crédito/espaços do Extra limpos (C5); mnemônico e conteúdo iguais"},
 "dineina-retrograda": {"Extra": "crédito/espaços do Extra limpos (C5); mnemônico e conteúdo iguais"},
 "fi-musculo": {"Extra": "acrescentada a função da desmina (apostila Etapa 1 §1.2, item F1-7)"},
 "fi-neuronio": {"Extra": "acrescentado o papel do neurofilamento no calibre do axônio (apostila Etapa 1 §1.2, item F1-7)"},
}
STRIP_IMG = {"corpo-basal": ["f4dbd8fe52a6fd4b78450cf5f3283a52.jpg"]}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bc10-20261112a"
SHORT = "u1bc10"
LESSON = "2026-uc01-biologia-celular-10-tecnicas-citoesqueleto"
DECK = "NEBLI::UC01::P1::Biologia Celular::10 Técnicas e citoesqueleto"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
_FIGS = [5, 8, 10, 11, 13, 15, 19, 23, 24, 26, 27, 28, 33, 34, 35, 36, 38, 39, 42, 44, 45, 47, 50, 52, 54, 55, 56, 57, 58, 61, 62, 64, 66, 67]
MEDIA = {f"bc10-s{n}.png": f"img/bc10-s{n}.png" for n in _FIGS}
IMG = lambda n: f'<img src="bc10-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Palavra-chave (12/11/2026) em AnKing e Referências Externas, 30 consultas (busca/anking.txt: microscopy, fluorescence, confocal, GFP, phalloidin, "
         "cytoskeleton, intermediate filament, keratin, vimentin/desmin/GFAP, lamin, neurofilament, plectin/EBS, microtubule, tubulin, centrosome, dynamic instability, "
         "kinesin, dynein, cilia/axoneme, basal body, actin, myosin, microvilli, lamellipodia, sarcomere, taxol, colchicine, vinca, treadmilling, Kartagener); "
         "significado em todos os acervos com 28 consultas (busca/semantica.jsonl), incluindo as notas NEBLI vivas. ")
EXCLUIDOS = [
 (1468250042681, "actina e microvilos são microfilamento: repete 1468250019616 e o organizador tres-filamentos"),
 (1468250046217, "citoqueratina e desmina são filamento intermediário: repete 1468250023076 e os cards de tipo de filamento intermediário"),
 (1468250050173, "cílio e flagelo são microtúbulo: repete 1468250033324 e o 9+2"),
 (1468250062063, "dois GTP por dímero: detalhe que a aula não dá; a capa de GTP está em instabilidade-dinamica"),
 (1468250070151, "transporte axonal lento por microtúbulos: detalhe de neurônio; o transporte está em cinesina-dineina"),
 (1479430581908, "transporte axonal usa microtúbulos (LowYield): repete cinesina-dineina"),
 (1559149605587, "filamento intermediário não participa de motilidade (MCAT): fica dentro de fi-polaridade e motora-especifica"),
 (1553995284585, "microfilamento é o menor (MCAT): dentro do organizador tres-filamentos"),
 (1553963699499, "centríolo com 9 trincas que 'puxa cromossomos' (MCAT): impreciso, quem puxa é o fuso"),
 (1555892318505, "definição de fluorescência (MCAT) sem filtro nem comprimento de onda; o autoral fluorescencia cobra a lâmina 12"),
 (1509289779035, "taxanos impedem a despolimerização: mesma resposta do autoral taxol-colchicina, que compara com a colchicina como a lâmina 68"),
 (1504362556792, "colchicina como 'droga da gota' que impede polimerização: a frente é clínica; o mecanismo está em taxol-colchicina"),
 (1496007679100, "vinca × taxanos: a aula compara taxol com colchicina, não com vinca"),
 (1468250126050, "Kartagener: doença não dada na aula (a apostila cita discinesia ciliar, item F1-8 fora)"),
 (1473289461901, "escada mucociliar: exemplo do resumo não dado na aula (F8-5 fora)"),
 (1497378477763, "MLCK fosforila miosina no músculo liso: já instalado como nota NEBLI 1790999271806, associada"),
 (1559594946027, "banda I (MCAT) com três índices e dica: o autoral sarcomero cobra A × I com a figura da aula"),
 (1701112470670, "microvilo de actina (Histology): parágrafo longo; associada a nota NEBLI 1790980912831 (vilina)"),
 (1701123146035, "corpo basal contínuo com o axonema (Histology): parágrafo longo; 1468250111962 cobra o corpo basal"),
 (1701800094533, "transporte axonal com cinesina (Histology): parágrafo longo; repete cinesina-dineina"),
 (1488502345775, "junção aderente liga actina: o verso de epitelio-citoesqueleto cita a rede terminal na junção aderente"),
]
FORA_DO_RECORTE = []
A_ = "A-bc10"
LAC_ = ("busquei em AnKing e Referências Externas por palavra (30 termos: microscopia, sondas, GFP, faloidina, os três filamentos, tipos de filamento intermediário, "
        "plectina, tubulina, centrossomo, instabilidade dinâmica, cinesina/dineína, cílio, actina, miosina, microvilo, lamelipódio, sarcômero, taxol, colchicina) "
        "e por significado (28 consultas, NEBLI vivo incluído); nenhum card cobra esta relação do item como a aula ensina")

CARDS = [
 # ── B1 microscopia (lâminas 2–10)
 au('microscopias-vivo', 'Living cells can be watched with light-based microscopes such as phase contrast, fluorescence and confocal, but <b>electron microscopy</b> needs {{c1::fixed}} samples, because the beam runs in a vacuum',
    'A-aula', A_, 'amostra viva × fixada', 2, "lâmina 2 (lista de microscopias, amostras vivas ou fixadas) e Alberts Painel 1-1",
    extra='Fixation and heavy-metal contrast are what make electron microscopy so preparation-dependent.', itens=['L2'], lacuna=LAC_),
 au('microscopio-luz', 'The <b>light microscope</b> resolves details down to about {{c1::0.2 µm}}, a limit set by the wavelength of light rather than by lens quality',
    'A-aula', A_, 'limite de resolução do microscópio óptico', 4, "lâminas 3–4 e Alberts Painel 1-1",
    extra='Fixed sections need stains for contrast, because most cell parts are colorless.<br>Leeuwenhoek\'s single-lens microscopes (17th century) first showed cells and bacteria.<br>Transmission EM resolves about 2 nm.', itens=['L3', 'L4', 'LV1'], lacuna=LAC_),
 sh(1791576666292, 'rosa', A_, 'vírus só ao microscópio eletrônico', 4, "nota NEBLI viva (UC03 Microbiologia) que aplica o limite de resolução (LV1)", itens=['LV1']),
 au('tem-sem', ORG('<b>Electron microscopes</b>:<br><br>- electrons pass through a thin section and show the cell interior: {{c1::transmission}}<br>- electrons sweep a metal-coated surface and give a 3D view of it: {{c1::scanning}}'),
    'A-aula', A_, 'transmissão × varredura', 5, "lâminas 5–7 e Alberts Painel 1-1",
    extra='Transmission images form on a screen below the specimen, scanning images from electrons collected by a detector.<br><br>' + IMG(5), itens=['L5', 'L6', 'L7'], organizador=True, lacuna=LAC_),
 au('criofratura', 'Splitting a <b>frozen membrane</b> between its two leaflets to expose the proteins inside the bilayer is {{c1::freeze-fracture}} electron microscopy',
    'R-detalhe', A_, 'criofratura', 8, "lâmina 8",
    extra='Like all electron microscopy, it depends on fixation and on added contrast.', itens=['L8'], lacuna=LAC_),
 au('confocal', 'A <b>confocal microscope</b> scans a laser point and uses a {{c1::pinhole}} at the detector to reject out-of-focus light, giving a sharp optical section',
    'A-aula', A_, 'confocal = secção óptica', 10, "lâmina 10 e Alberts Painel 1-1",
    extra='A stack of optical sections at different depths builds a 3D image.<br>Ordinary fluorescence is blurred by light from above and below the focal plane.<br><br>' + IMG(10), itens=['L10'], lacuna=LAC_),
 # ── B2 sondas e fluorescência (lâminas 11–19)
 au('sondas', 'Antibodies, toxins and lectins work as <b>probes</b> because they bind their target by natural {{c1::affinity}}, and a fluorescent, radioactive or electron-dense tag then shows where it is',
    'V-pilar', A_, 'sonda por afinidade + marcador', 11, "lâmina 11 (sondas ou traçadores)",
    extra='Phalloidin finds actin and lectins find specific sugars.<br>Antibodies are the most versatile, since one can be raised against almost any protein.', itens=['L11'], lacuna=LAC_),
 au('fluorescencia', 'A <b>fluorophore</b> absorbs light at one wavelength and emits it at a {{c1::longer}} wavelength, so filters let only the emitted light reach the eye',
    'A-aula', A_, 'excitação × emissão', 11, "lâminas 11–12 e Alberts Painel 1-1",
    extra='One filter passes only the exciting light to the specimen, a second only the emitted light.<br>Labeled structures glow on a dark background.<br><br>' + IMG(11), itens=['L12'], lacuna=LAC_),
 sh(1792150763835, 'rosa', A_, 'imunofluorescência', 12, "nota NEBLI viva (UC03 Patologia) que diz a imunofluorescência das lâminas 11 e 18", itens=['L18', 'L11']),
 au('faloidina', '{{c1::Phalloidin}}, a toxin from the <i>Amanita phalloides</i> mushroom, binds <b>actin filaments</b> and blocks their depolymerization, so a fluorescent version stains F-actin',
    'A-aula', A_, 'faloidina estabiliza e marca actina', 13, "lâminas 13 e 68",
    extra='It is a small cyclic peptide of seven amino acids.<br>The same stabilizing effect makes it toxic.<br><br>' + IMG(13), itens=['L13', 'L68'], lacuna=LAC_),
 au('fotodegradacao', '<b>Fluorophores</b> lose their signal under strong light by {{c1::photobleaching}}, which antifade mounting agents slow down',
    'R-detalhe', A_, 'fotodegradação', 14, "lâmina 14",
    extra='Rhodamine and Texas Red are classic dyes.<br>Quenching by nearby molecules also dims fluorescence.', itens=['L14'], lacuna=LAC_),
 au('gfp', 'Fusing the gene of a <b>protein</b> to that of {{c1::green fluorescent protein}}, from the jellyfish <i>Aequorea victoria</i>, shows where the protein goes in a living cell',
    'A-aula', A_, 'GFP como gene repórter', 15, "lâminas 15–17",
    extra='GFP is a small barrel of 238 amino acids with its chromophore inside, so it folds and glows in any cell.<br>Engineered variants give other colors.<br><br>' + IMG(15), itens=['L15', 'L16', 'L17'], lacuna=LAC_),
 au('imunoouro', 'In <b>immunoelectron microscopy</b>, antibodies tagged with {{c1::gold}} particles appear as black dots that mark where a protein lies',
    'R-detalhe', A_, 'marcador eletrondenso', 19, "lâmina 19",
    extra='Gold is electron-dense, so it stops the beam.<br><br>' + IMG(19), itens=['L19'], lacuna=LAC_),
 # ── B3 citoesqueleto: funções e constituintes (lâminas 22–24)
 au('tres-filamentos', ORG('<b>Cytoskeletal filaments</b> by diameter:<br><br>- 7 nm, thinnest and most flexible: {{c1::actin filaments}}<br>- 10 nm, ropelike: {{c1::intermediate filaments}}<br>- 25 nm, hollow tubes: {{c1::microtubules}}'),
    'V-pilar', A_, 'três sistemas e diâmetros', 23, "lâminas 22–23",
    extra='The cytoskeleton supports the cell, moves it, divides it and places its organelles.<br>Actin and microtubules are built from globular subunits, intermediate filaments from fibrous proteins.<br><br>' + IMG(23), itens=['L22', 'L23'], organizador=True, lacuna=LAC_),
 ak('fil-contracao', 1468250019616, 'A-step', A_, 'actina: contração e citocinese', 22, "funções por filamento (lâminas 22 e 53)", itens=['L22', 'L53']),
 ak('fil-estrutura', 1468250023076, 'A-step', A_, 'filamento intermediário: estrutura', 22, "funções por filamento (lâminas 22 e 25)", itens=['L22', 'L25']),
 ak('fil-movimento', 1468250033324, 'A-step', A_, 'microtúbulo: movimento e divisão', 22, "funções por filamento (lâminas 22 e 32)", itens=['L22', 'L32']),
 au('epitelio-citoesqueleto', 'In this epithelial cell, the filaments that run between <b>desmosomes and hemidesmosomes</b> are {{c1::intermediate filaments}}',
    'A-aula', A_, 'distribuição no epitélio', 24, "lâmina 24 (figura)",
    extra='Actin fills the microvilli and the terminal web at the adherens junction.<br>Microtubules run along the long axis of the cell.<br><br>' + IMG(24), itens=['L24'], lacuna=LAC_),
 ak('desmossomo-fi', 1488502360747, 'A-aula', A_, 'desmossomo liga filamentos intermediários', 24, "rede ligada às junções (lâminas 24 e 25)", itens=['L24', 'L25']),
 # ── B4 filamentos intermediários (lâminas 25–30)
 au('fi-resistencia', '<b>Intermediate filaments</b> give cells {{c1::tensile strength}}, so epithelial sheets lacking them tear apart when stretched',
    'V-pilar', A_, 'resistência mecânica', 25, "lâminas 25 e 27",
    extra='They are stable ropes that survive high salt and nonionic detergents.<br>Still not static: phosphorylation remodels them, as when the nuclear lamina breaks down in mitosis.<br><br>' + IMG(27), itens=['L25', 'L27', 'F13-8'], lacuna=LAC_),
 au('fi-polaridade', 'Because two coiled-coil dimers join <b>antiparallel</b> to form the tetramer, intermediate filaments have no {{c1::polarity}}, so no motor protein can walk on them',
    'V-prova', A_, 'antiparalelo → sem polaridade → sem motora', 26, "lâmina 26, apostila Etapa 1 e Alberts 17-14/17-15",
    extra='Monomer with a central α-helix, then coiled-coil dimer, staggered tetramer and eight tetramers twisted like a rope.<br>Assembly uses no ATP or GTP.<br><br>' + IMG(26), itens=['L26', 'F1-1'], lacuna=LAC_),
 ak('fi-epitelio', 1517175847699, 'A-aula', A_, 'citoqueratina: epitélio', 28, "tabela de tipos (lâmina 28)", itens=['L28']),
 ak('fi-mesenquima', 1517176007049, 'A-aula', A_, 'vimentina: mesenquimal', 28, "tabela de tipos (lâmina 28)", itens=['L28']),
 ak('fi-musculo', 1517176396313, 'A-aula', A_, 'desmina: músculo', 28, "tabela de tipos (lâmina 28) e apostila", itens=['L28', 'F1-7'], extra_add='Desmin ties neighboring sarcomeres together and to the cell membrane.'),
 ak('fi-glia', 1517176548564, 'A-aula', A_, 'GFAP: glia', 28, "tabela de tipos (lâmina 28)", itens=['L28']),
 ak('fi-neuronio', 1517176741708, 'A-aula', A_, 'neurofilamento: neurônio', 28, "tabela de tipos (lâmina 28) e apostila", itens=['L28', 'F1-7'], extra_add='Neurofilaments set axon diameter, and so how fast the axon conducts.'),
 au('laminas', 'Unlike the tissue-specific intermediate filaments, {{c1::lamins}} are present in the nucleus of every cell, where they form the <b>nuclear lamina</b>',
    'A-aula', A_, 'laminas em todos os núcleos', 28, "lâmina 28 e resumo dos veteranos",
    extra='The lamina disassembles when the nuclear envelope breaks down in mitosis and reassembles afterwards.<br><br>' + IMG(28), itens=['L28', 'F8-1'], lacuna=LAC_),
 au('ebs', 'In <b>epidermolysis bullosa simplex</b>, mutant {{c1::keratin}} leaves basal skin cells fragile, so minor friction causes blisters',
    'R-detalhe', A_, 'exemplo da resistência mecânica', 29, "exemplo da lâmina 29 (o que falta sem filamento intermediário)",
    extra='It shows directly what intermediate filaments are for: resisting mechanical stress.', itens=['L29'], lacuna=LAC_),
 au('plectina', 'The giant protein {{c1::plectin}} links <b>intermediate filaments</b> to microtubules, actin filaments and cell junctions',
    'A-aula', A_, 'plectina conecta os sistemas', 30, "lâmina 30 e prova P1 2024 Q6",
    extra='So the three filament systems form one network.<br>Plectin mutations combine skin blistering, muscular dystrophy and neurodegeneration.', itens=['L30', 'F13-10'], lacuna=LAC_),
 # ── B5 microtúbulos (lâminas 32–40)
 ak('mt-tubulina', 1468250055072, 'A-aula', A_, 'heterodímero α/β', 33, "estrutura da lâmina 33", itens=['L33']),
 au('mt-polaridade', 'A <b>microtubule</b> is a hollow tube of {{c1::13}} protofilaments of αβ-tubulin dimers all pointing the same way, which gives the tube two different ends',
    'V-pilar', A_, '13 protofilamentos e polaridade', 33, "lâminas 33–34 e prova P1 2024 Q6",
    extra='β-tubulin faces the plus end, which grows faster, and α-tubulin the minus end.<br>Subunits are held by noncovalent bonds only.<br><br>' + IMG(33), itens=['L33', 'L34', 'F13-11'], lacuna=LAC_),
 au('nucleacao', 'Microtubules are nucleated by the {{c1::γ-tubulin}} ring complex of the centrosome, which holds their <b>minus ends</b> while the plus ends grow outward',
    'V-pilar', A_, 'nucleação pelo γ-TuRC', 35, "lâminas 34–36 e resumo dos veteranos",
    extra='Free tubulin is too dilute to start a new tube, so growth needs a preexisting ring.<br><br>' + IMG(36), itens=['L35', 'L36', 'L34', 'F8-2'], lacuna=LAC_),
 au('centrossomo', 'The <b>centrosome</b>, the main microtubule-organizing center of animal cells, holds a pair of {{c1::centrioles}} in a matrix rich in γ-tubulin rings',
    'A-aula', A_, 'centrossomo e centríolos', 38, "lâminas 32, 37 e 38",
    extra='The two centrioles sit at right angles to each other.<br><br>' + IMG(38), itens=['L37', 'L38', 'L32'], lacuna=LAC_),
 au('instabilidade-dinamica', 'Growing microtubules keep a <b>GTP cap</b> because tubulin is added faster than its GTP is hydrolyzed, and when hydrolysis reaches the tip the tube shrinks fast, a behavior called {{c1::dynamic instability}}',
    'V-pilar', A_, 'capa de GTP → catástrofe', 39, "lâminas 34, 39–40, prova P1 2024 Q6 e apostila",
    extra='Sudden shrinkage is a catastrophe, regrowth after new GTP-tubulin rebuilds the cap is a rescue.<br>The spindle needs this to search for and capture kinetochores.<br><br>' + IMG(39), itens=['L39', 'L40', 'L34', 'F13-3', 'F1-2'], lacuna=LAC_),
 ak('mt-crescem-lento', 1468250066742, 'A-aula', A_, 'crescem devagar e colapsam rápido', 39, "instabilidade dinâmica (lâmina 39)", itens=['L39']),
 # ── B6 motoras, organelas e fuso (lâminas 41–45)
 au('cinesina-dineina', ORG('<b>Microtubule motors</b>:<br><br>- walk toward the plus end, out to the periphery: {{c1::kinesins}}<br>- walk toward the minus end, in to the centrosome: {{c1::dyneins}}'),
    'V-pilar', A_, 'cinesina + × dineína −', 42, "lâminas 41–42 e prova P1 2024 Q6",
    extra='Both have two globular ATPase heads that step on the track and a tail that carries the cargo.<br>Microtubules stabilized at their plus ends give a polarized cell, like a neuron, fixed transport directions.<br><br>' + IMG(42), itens=['L42', 'L41', 'F13-5', 'F12-1'], organizador=True, lacuna=LAC_),
 ak('cinesina-anterograda', 1468250081218, 'A-step', A_, 'cinesina anterógrada no axônio', 41, "transporte no neurônio (lâmina 41)", itens=['L41']),
 ak('dineina-retrograda', 1468250073774, 'A-step', A_, 'dineína retrógrada no axônio', 41, "transporte no neurônio (lâmina 41)", itens=['L41']),
 au('motoras-difusao', 'A vesicle would take decades to diffuse down a <b>long axon</b>, so organelles rely on {{c1::motor proteins}} walking along microtubules',
    'A-aula', A_, 'por que existem motoras', 41, "Alberts 17-12/17-13 e lâmina 41",
    extra='Diffusion time grows with the square of distance, so it only works over a few micrometers.', itens=['LV2', 'L41'], lacuna=LAC_),
 au('posicionamento-organelas', '<b>Kinesins</b> pull the endoplasmic reticulum out along microtubules toward the periphery, while dyneins hold the {{c1::Golgi apparatus}} near the centrosome',
    'V-prova', A_, 'RE + cinesina; Golgi + dineína', 43, "lâmina 43 e prova P1 2024 Q6",
    extra='So drugs that depolymerize microtubules collapse the ER and scatter the Golgi, disorganizing the whole cell.', itens=['L43', 'F13-6'], lacuna=LAC_),
 au('motora-especifica', '<b>Motor proteins</b> are track-specific: {{c1::myosins}} walk on actin, kinesins and dyneins on microtubules, and none walks on intermediate filaments',
    'A-aula', A_, 'motora específica do trilho', 42, "prova P1 2024 Q6 (afirmativa falsa) e lâminas 42 e 62",
    extra='All of them turn ATP hydrolysis into steps along a polarized filament.', itens=['F13-9', 'F12-1'], lacuna=LAC_),
 au('anafase', 'Chromosomes are pulled to the poles in {{c1::anaphase A}}, as <b>kinetochore microtubules</b> shorten, and the poles are pushed apart in {{c1::anaphase B}}, as interpolar microtubules slide',
    'A-aula', A_, 'anáfase A × B', 44, "lâminas 44–45",
    extra='In anaphase A the kinetochore holds on to the plus end while it depolymerizes, so the chromosome follows the shrinking tube.<br><br>' + IMG(44), itens=['L44', 'L45'], lacuna=LAC_),
 # ── B7 cílios e flagelos (lâminas 46–52)
 au('cilio-microvilo', '<b>Cilia</b> beat because a core of stable {{c1::microtubules}} is bent by dynein, whereas microvilli are actin-filled and only enlarge the absorptive surface',
    'V-prova', A_, 'cílio × microvilo', 46, "questão de prova (banco q-0332, P1 2024 Q5, caderno Q28) e lâmina 46",
    extra='Myosin moves along actin, not microtubules, so it does not drive cilia.<br>The basal body anchors each cilium.', itens=['Q0332', 'F13-1', 'F10-1', 'L46'], lacuna=LAC_),
 ak('cilio-9-2', 1468250104716, 'A-aula', A_, 'axonema 9+2', 47, "axonema das lâminas 46–49", itens=['L47', 'L46', 'L51'],
    extra_add='Each beat has a fast power stroke and a slow recovery stroke.<br><br>' + IMG(47)),
 ak('dineina-axonemal', 1468250119090, 'A-aula', A_, 'dineína axonemal curva o cílio', 48, "braços de dineína (lâminas 47–50)", itens=['L47', 'L48', 'L49', 'L50', 'Q0332']),
 au('nexina', 'In a <b>cilium</b>, dynein makes neighboring doublets slide, but because {{c1::nexin}} links hold the doublets together, the sliding becomes bending',
    'A-aula', A_, 'nexina converte deslizamento em curvatura', 50, "lâmina 50",
    extra='Isolated doublets without the links simply slide apart.<br><br>' + IMG(50), itens=['L50', 'L47'], lacuna=LAC_),
 ak('corpo-basal', 1468250111962, 'A-aula', A_, 'corpo basal 9 trincas', 52, "corpos basais (lâmina 52)", itens=['L52'],
    extra_add='Built like a centriole, it is the organizing center from which the axoneme grows.<br><br>' + IMG(52)),
 # ── B8 actina e migração (lâminas 53–61, 69)
 au('actina-atp', 'Each <b>actin monomer</b> carries a bound {{c1::ATP}}, hydrolyzed soon after the monomer joins the filament, so older subunits bind less tightly',
    'V-prova', A_, 'actina usa ATP', 55, "lâminas 54–55, prova P1 2024 Q6 e apostila",
    extra='Tubulin uses GTP instead, a classic exam trap.<br>Free monomer is G-actin, the filament F-actin, about 5% of a typical cell\'s protein.<br><br>' + IMG(55), itens=['L55', 'L54', 'F13-4', 'F1-3'], lacuna=LAC_),
 au('treadmilling', 'When monomers add at the <b>plus end</b> as fast as they leave the minus end, the filament keeps its length while subunits flow through it, called {{c1::treadmilling}}',
    'A-aula', A_, 'treadmilling', 69, "lâminas 54 e 69",
    extra='It depends on the two ends growing at different rates.<br>An actin filament is a thin, flexible two-stranded helix with plus and minus ends.<br><br>' + IMG(54), itens=['L69', 'L54'], lacuna=LAC_),
 sh(1790980912831, 'azul', A_, 'vilina no microvilo', 56, "nota NEBLI viva (UC08) que diz o feixe de actina do microvilo (lâmina 56)", itens=['L56']),
 au('microvilo', 'The actin bundle of a <b>microvillus</b> is tied to the side membrane by {{c1::myosin I}} with calmodulin and anchored below in the terminal web',
    'A-aula', A_, 'miosina I no microvilo', 56, "lâmina 56 e resumo dos veteranos",
    extra='Villin and fimbrin cross-link the parallel filaments.<br>Myosin I has a single head and moves membranes along actin.<br><br>' + IMG(56), itens=['L56', 'F8-7'], lacuna=LAC_),
 au('arranjos-actina', ORG('<b>Actin arrays</b> in a crawling cell:<br><br>- mesh under the whole membrane: {{c1::cortex}}<br>- branched network in a thin sheet: {{c1::lamellipodium}}<br>- tight parallel bundles in thin spikes: {{c1::filopodium}}'),
    'A-aula', A_, 'córtex × lamelipódio × filopódio', 57, "lâminas 57–58 e apostila",
    extra='The Arp2/3 complex makes the 70° branches of the lamellipodium.<br>Phagocytosis uses the same local polymerization to wrap a particle.<br><br>' + IMG(57), itens=['L57', 'L58', 'F1-4'], organizador=True, lacuna=LAC_),
 au('migracao', ORG('<b>Cell crawling</b> in three steps:<br><br>- actin polymerizes at the front and pushes the lamellipodium out: {{c1::protrusion}}<br>- integrins in focal contacts grip the substrate: {{c1::attachment}}<br>- myosin II contracts the cortex and pulls the rear: {{c1::traction}}'),
    'V-pilar', A_, 'protrusão, adesão, tração', 59, "lâminas 59–61 e resumo dos veteranos",
    extra='New filaments growing at the leading edge push the membrane forward.<br><br>' + IMG(61), itens=['L59', 'L60', 'L61', 'F13-7'], organizador=True, lacuna=LAC_),
 # ── B9 miosinas e contração (lâminas 62–66)
 au('miosina-ii', 'When its light chains are <b>phosphorylated</b>, myosin II self-assembles into a {{c1::bipolar}} filament of 15 to 20 molecules whose heads pull actin from both sides',
    'A-aula', A_, 'miosina II bipolar', 62, "lâmina 62, apostila e resumo dos veteranos",
    extra='Only this bipolar arrangement can contract, in muscle, stress fibers and the contractile ring.<br>The molecules associate by noncovalent bonds.<br><br>' + IMG(62), itens=['L62', 'F8-7', 'F1-6', 'F13-7'], lacuna=LAC_),
 sh(1790999271806, 'rosa', A_, 'MLCK fosforila a miosina', 62, "nota NEBLI viva (UC08 Fisiologia) que diz a ativação da miosina II por fosforilação (lâmina 62)", itens=['L62']),
 au('sarcomero', 'In the <b>sarcomere</b>, the A band is where the thick {{c1::myosin}} filaments lie, and the I band holds only thin actin filaments anchored at the boundary disc (Z) of each sarcomere',
    'A-aula', A_, 'bandas do sarcômero', 64, "lâminas 63–65",
    extra='Muscle fibers are packed with myofibrils, chains of sarcomeres, which give the striation.<br><br>' + IMG(64), itens=['L64', 'L63', 'L65'], lacuna=LAC_),
 au('deslizamento', 'During <b>muscle contraction</b>, actin filaments slide over myosin toward the center, so the {{c1::sarcomere}} shortens while each filament keeps its length',
    'V-pilar', A_, 'filamentos deslizantes', 66, "lâmina 66 e Alberts 17-23",
    extra='The Z discs move closer together.<br><br>' + IMG(66), itens=['L66', 'LV5'], lacuna=LAC_),
 ak('golpe-forca', 1497374668330, 'A-step', A_, 'golpe de força com saída de Pi', 66, "ciclo da miosina II (apostila Etapa 1 §3.3)", itens=['F1-5']),
 au('anel-contratil', 'In <b>cytokinesis</b>, a contractile ring of actin and {{c1::myosin II}} tightens under the membrane and pinches the cell in two',
    'V-prova', A_, 'anel contrátil = actina + miosina II', 53, "provas P1 2024 Q6, P1 2021 e P3 caderno Q18; lâmina 53; Alberts 17-11",
    extra='Without actin, a cell can still build a spindle and separate its chromosomes, but cannot divide.<br>Dynein is not part of the ring.', itens=['F13-2', 'F9-1', 'F58-1', 'LV3', 'F1-6', 'L53'], lacuna=LAC_),
 # ── B10 drogas (lâminas 67–68)
 au('taxol-colchicina', ORG('<b>Microtubule drugs</b>:<br><br>- binds microtubules and blocks their disassembly: {{c1::taxol}}<br>- binds free tubulin and blocks assembly: {{c1::colchicine}}'),
    'A-aula', A_, 'taxol estabiliza × colchicina impede montagem', 67, "lâminas 67–68, resumo dos veteranos e Alberts 17-17",
    extra='Opposite actions, same result: mitosis stops, because the spindle must keep growing and shrinking.<br>So both kill dividing cells, and taxol is used against cancer.<br><br>' + IMG(67), itens=['L67', 'L68', 'F8-3', 'LV4'], organizador=True, lacuna=LAC_),
 ak('taxol-metafase', 1509289938145, 'A-step', A_, 'taxol trava na metáfase', 67, "consequência do taxol no fuso (lâmina 67)", itens=['L67']),
 au("catastrofe-resgate", ORG("<b>Microtubule</b> switches:<br><br>- GTP cap lost, rapid shrinkage: {{c1::catastrophe}}<br>- new GTP-tubulin rebuilds the cap, growth resumes: {{c1::rescue}}"), "A-aula", A_, "catástrofe × resgate", 39, "falta apontada pelo revisor único (F1-2)", extra="The mitotic spindle relies on these switches to search for and capture kinetochores.", itens=['F1-2', 'L40'], lacuna=LAC_, organizador=True),
 au("mt-extremidades", ORG("The two ends of a <b>microtubule</b>:<br><br>- exposes β-tubulin and grows faster: {{c1::plus end}}<br>- exposes α-tubulin and is anchored at the centrosome: {{c1::minus end}}"), "A-aula", A_, "extremidade + × −", 33, "falta apontada pelo revisor único (L33)", extra="The fixed αβ orientation along each protofilament makes the two ends chemically different.<br>The minus end adds subunits slowly and is the less stable end.<br>Motor proteins use this polarity to walk in one direction.", itens=['L33', 'L34'], lacuna=LAC_, organizador=True),
 au("miosina-i-ii", ORG("<b>Myosins</b> on actin:<br><br>- carries membranes and vesicles along actin: {{c1::myosin I}}<br>- forms thick bipolar filaments that slide actin and contract: {{c1::myosin II}}"), "A-aula", A_, "miosina I × II", 62, "falta apontada pelo revisor único (F8-7)", extra="Myosin I is a lone single-headed motor, like a porter pushing a crate.<br>Only myosin II can build the contractile ring of cytokinesis.", itens=['F8-7', 'F1-6'], lacuna=LAC_, organizador=True),
 au("fuso-tipos", ORG("<b>Spindle microtubules</b>:<br><br>- capture the chromosomes: {{c1::kinetochore}}<br>- overlap at the equator and slide, pushing the poles apart: {{c1::interpolar}}<br>- radiate toward the cell cortex and pull on the poles: {{c1::astral}}"), "A-aula", A_, "microtúbulos do fuso", 45, "falta apontada pelo revisor único (L45)", extra="Kinetochore microtubules shorten at their plus ends in anaphase A.<br>Astral microtubules reach the cortex and pull on each pole in anaphase B.<br><br><img src=\"bc10-s45.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L45', 'L44'], lacuna=LAC_, organizador=True),
 au("actina-polaridade", "In an <b>actin filament</b>, subunits add faster at one end, the {{c1::plus}} (barbed) end, than at the other, the pointed end", "A-aula", A_, "polaridade da actina", 54, "falta apontada pelo revisor único (L54)", extra="Like microtubules, actin filaments are polarized, which lets myosin walk in one direction and growth be directed at the front of a moving cell.", itens=['L54'], lacuna=LAC_),
 au("fi-estaveis", "Unlike actin filaments and microtubules, <b>intermediate filaments</b> resist high {{c1::salt}} and nonionic detergents", "A-aula", A_, "FI resistem a sal e detergente", 25, "falta apontada pelo revisor único (L25)", extra="They assemble spontaneously, without hydrolyzing ATP or GTP, so they are very stable and durable.<br>That fits their job as permanent mechanical ropes.", itens=['L25'], lacuna=LAC_),
 au("fi-oito-tetrameros", ORG("<b>Intermediate filament</b> assembly:<br><br>- monomers coil along their central α-helix: {{c1::dimer}}<br>- two of these pair staggered and antiparallel: {{c1::tetramer}}<br>- eight of these twist together: {{c1::ropelike filament}}"), "A-aula", A_, "montagem do FI em etapas", 26, "falta apontada pelo revisor único (L26); etapas na frente (revisão pós-entrega)", extra="Twisting many staggered strands into a cable spreads the load, which is what resists stretching.<br><br><img src=\"bc10-s26.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L26'], lacuna=LAC_, organizador=True),
 au("periferina", "Besides neurofilaments in axons, <b>some neurons</b> also contain the intermediate filament {{c1::peripherin}}", "R-detalhe", A_, "periferina", 28, "falta apontada pelo revisor único (L28)", extra="Neurofilaments (NF-L, NF-M, NF-H) fill axons and set their caliber.", itens=['L28'], lacuna=LAC_),
 au("raios-radiais", "In the <b>axoneme</b>, the {{c1::radial spokes}} connect each of the nine outer doublets to the central pair of microtubules", "R-detalhe", A_, "raios radiais do axonema", 47, "falta apontada pelo revisor único (L47)", extra="Dynein arms on the A microtubule of each doublet walk along the B microtubule of the neighboring doublet.<br>Nexin links the neighbors.<br><br><img src=\"bc10-s47.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L47', 'L48'], lacuna=LAC_),
]


# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05, 13/11): achados de auditoria-completude.json; AnKing do tema primeiro (busca/semantica.jsonl, chaves rev-*).
RPE_ = "revisão pós-entrega: " + LAC_ + " Busca de 13/11 por significado (rev-gdp, rev-cap, rev-noncov, rev-cilflag, rev-zdisc, rev-phago, rev-em, rev-immuno, rev-phase, rev-fiphos, rev-motor): nenhum card AnKing, MCAT ou Histology diz esta relação."
CARDS += [
 au('rpe-contraste', 'Living cells are nearly transparent, so <b>phase-contrast</b> and interference microscopes turn small differences in {{c1::refractive index}} into visible contrast without staining', 'A-aula', A_, 'contraste sem coloração', 2, "lâminas 2 e 4", extra='Parts with a higher refractive index slow light more, and the optics turn that delay into differences in brightness.', itens=['L2', 'L4'], lacuna=RPE_),
 au('rpe-me-resolucao', '<b>Electron microscopes</b> resolve about 2 nm, a hundred times below the 0.2 µm of light, because an electron beam has a much {{c1::shorter wavelength}}', 'A-aula', A_, 'por que a ME resolve mais', 5, "lâminas 5 a 8; Alberts Painel 1-1", extra='Resolution is limited to about half the wavelength used.<br>The price is a dead, fixed, very thin specimen kept in a vacuum.', itens=['L5', 'L4'], lacuna=RPE_),
 au('rpe-imunofluorescencia', 'To map where a protein sits in a fixed cell, a tagged <b>antibody</b> carries a {{c1::fluorophore}} and its glow marks the spot where it binds', 'A-aula', A_, 'princípio da imunofluorescência', 18, "lâmina 18", extra='Against tubulin or actin it lights up the whole cytoskeletal network.<br>Antibodies with different colors can mark several proteins in the same cell.', itens=['L18'], lacuna=RPE_),
 au('rpe-funcoes-citoesqueleto', 'Animal cells have no cell wall, so their shape and mechanical support depend on the <b>cytoskeleton</b>, a network that is constantly {{c1::remodeled}} to move and divide the cell', 'A-aula', A_, 'funções do citoesqueleto e por que é dinâmico', 22, "lâmina 22; resumo de veterano (p38)", extra='It also places organelles and links the cell to its neighbors and matrix.<br>At cell scale it does the work of bones (support) and muscles (movement).', itens=['L22'], lacuna=RPE_),
 au('rpe-fi-fosforilacao', '<b>Intermediate filaments</b> are not static: {{c1::phosphorylation}} of their subunits takes the filament apart, as the nuclear lamins do at the start of mitosis', 'A-aula', A_, 'FI remodelados por fosforilação', 25, "lâmina 25; P1 2024 Q6 (afirmativa falsa: FI são estáticos); resumo de veterano", extra='Phosphorylation adds negative charge that weakens the bonds between tetramers.<br>Dephosphorylation at the end of mitosis lets the lamina reassemble in each daughter nucleus.', itens=['L25', 'F13-8', 'F8-1'], lacuna=RPE_),
 au('rpe-fi-dominios', 'All <b>intermediate filament</b> monomers share a similar central α-helix, while their {{c1::globular ends}} vary and bind other cell components, which is why each tissue has its own family', 'A-aula', A_, 'por que há tantas famílias de FI', 26, "lâminas 26 e 28; resumo de veterano (p38-39)", extra='The conserved helix is what coils into dimers and builds the rope.<br>Keratins are the most diverse: each epithelium has its own mixture.', itens=['L26', 'L28'], lacuna=RPE_),
 au('rpe-nao-covalente', 'The subunits of all three <b>cytoskeletal filaments</b> are held together only by {{c1::noncovalent}} bonds, so the cell can build and dismantle them quickly', 'A-aula', A_, 'ligações não covalentes nos três filamentos', 34, "lâmina 34 (em destaque); P1 2024 Q6.10 e P1 2021", extra='Many weak bonds along the filament add up to strength, yet each can break.<br>This is why even the stable intermediate filament can be taken apart by phosphorylation.', itens=['L34', 'F13-11'], lacuna=RPE_),
 au('rpe-gdp-tubulina', 'Soon after a dimer joins a <b>microtubule</b> its GTP is hydrolyzed, and the resulting tubulin binds its neighbors {{c1::weakly}}, so a tip that loses its cap falls apart', 'A-aula', A_, 'por que a ponta sem capa encolhe', 40, "lâminas 39-40; resumo de veterano 2.3; apostila §2.2", extra='Released GDP-tubulin swaps its GDP for GTP in the cytosol and can be added again.<br>The GTP cap is the newest stretch of the tube, not yet hydrolyzed, which is what protects the tip.', itens=['L39', 'L40'], lacuna=RPE_),
 au('rpe-estabilizacao-seletiva', 'The <b>centrosome</b> keeps probing the cell with dynamic microtubules, and those whose plus end meets a {{c1::capping protein}} stop shrinking and become stable tracks', 'A-aula', A_, 'estabilização seletiva e polarização', 41, "lâmina 41; resumo de veterano 2.4-2.5; P1 2021 e 2024 Q6", extra='Stable tracks plus motor proteins polarize the cell, as in the axon of a neuron.<br>The unstable ones keep growing and collapsing, so the cell can search and rebuild.', itens=['L41', 'F12-1'], lacuna=RPE_),
 au('rpe-motora-estrutura', 'A <b>motor protein</b> steps along its filament with globular {{c1::ATPase}} heads, while its tail binds the cargo it carries', 'A-aula', A_, 'arquitetura da motora', 42, "lâmina 42; resumo de veterano 2.6", extra='Each ATP hydrolyzed changes the head shape and moves it one step in one direction.<br>Different tails let one family carry vesicles, organelles or membranes.', itens=['L42'], lacuna=RPE_),
 au('rpe-droga-mt', 'Drugs that depolymerize <b>microtubules</b> disorganize the whole cell, because the motor proteins that position organelles need them as {{c1::tracks}}', 'A-aula', A_, 'despolimerizar MT desorganiza a célula', 43, "lâmina 43; P1 2024 Q6.5 e P1 2021", extra='Without the tracks the ER retracts toward the nucleus and the Golgi breaks into scattered stacks.', itens=['L43', 'F13-6'], lacuna=RPE_),
 au('rpe-cilio-flagelo', '<b>Cilia</b> and <b>flagella</b> share the same axoneme, but short cilia beat to move {{c1::fluid}} over the cell surface, while a long flagellum propels the cell itself', 'A-aula', A_, 'cílio × flagelo', 46, "lâmina 46; resumo de veterano 2.7", extra='Cilia are many and short, while a sperm has a single long flagellum that bends in waves along its length.<br>Both grow from a basal body.', itens=['L46'], lacuna=RPE_),
 au('rpe-golpe-potencia', 'A <b>cilium</b> beats with a fast, stiff {{c1::power stroke}} that pushes the fluid, then bends back in a slow recovery stroke that barely disturbs it', 'A-aula', A_, 'golpe de potência e de recuperação', 51, "lâmina 51; resumo de veterano 2.7", extra='In the recovery stroke the cilium bends and rolls back close to the cell surface, so it drags back little fluid.<br>Many cilia beating in sequence move a sheet of fluid in one direction.', itens=['L51', 'L47'], lacuna=RPE_),
 au('rpe-fagocitose', 'In <b>phagocytosis</b>, local {{c1::actin polymerization}} pushes the membrane out around the particle until it is engulfed', 'A-aula', A_, 'fagocitose por actina', 53, "lâmina 53; apostila §3.2; P1 2021", extra='It is the same machinery that pushes the leading edge of a crawling cell.', itens=['L53', 'F1-4'], lacuna=RPE_),
 ak('rpe-fibra-multinucleada', 1559489248211, 'A-aula', A_, 'fibra esquelética multinucleada', 63, "lâmina 63; resumo de veterano (p46): a fibra é uma célula gigante formada por fusão", itens=['L63']),
 ak('rpe-miosina-solta', 1497375666132, 'A-aula', A_, 'ATP solta a cabeça da miosina', 67, "ciclo da miosina II (apostila Etapa 1 §3.3, F1-5): etapa que faltava na frente", itens=['F1-5', 'L66']),
 ak('rpe-miosina-arma', 1497375793588, 'A-aula', A_, 'hidrólise arma a cabeça', 67, "ciclo da miosina II (apostila Etapa 1 §3.3, F1-5): etapa que faltava na frente", itens=['F1-5', 'L66']),
 au('rpe-disco-z', 'Thin actin filaments are anchored by their {{c1::plus ends}} to the border of each <b>sarcomere</b>, so myosin heads walking toward that end slide them toward its center', 'A-aula', A_, 'por que o sarcômero encurta', 66, "lâmina 66; Alberts cap. 17", extra='That border is the Z disc, so the Z discs are drawn together and the sarcomere shortens.<br>Thick filaments are bipolar, so each half pulls the thin filaments on its side.', itens=['L66'], lacuna=RPE_),
]

CORRECOES = {"microscopias-vivo": ["Unlike light microscopes, which can image <u>living</u> cells, <b>electron microscopes</b> need fixed samples because the beam travels in a {{c1::vacuum}}", "Phase contrast, polarized light, interference, fluorescence and confocal microscopes can all show live samples.<br>Fixation and heavy-metal contrast make electron microscopy preparation-dependent."], "microscopio-luz": ["The <b>light microscope</b> resolves details down to about {{c1::0.2 µm}}, a limit set by the wavelength of light rather than by lens quality", "Fixed sections need stains for contrast, because most cell parts are colorless.<br>Leeuwenhoek's single-lens microscopes (17th century) first revealed bacteria, sperm and blood cells.<br>Transmission EM resolves about 2 nm."], "tem-sem": ["<div data-nebli-organizacao=\"true\"><b>Electron microscopes</b>:<br><br>- thin section, image of the cell interior: {{c1::transmission}}<br>- metal-coated surface, 3D image of its relief: {{c1::scanning}}</div>", "In transmission, electrons pass through the section and form the image on a screen. In scanning, electrons sweep the surface and a detector collects them.<br><br><img src=\"bc10-s5.png\" style=\"width:100%;max-width:700px;height:auto\">"], "criofratura": ["<b>Electron microscopy</b> that cleaves the lipid bilayer between its two leaflets, exposing the proteins embedded inside the membrane, is called {{c1::freeze-fracture}}", "The membrane is frozen and split along the middle of the bilayer, so the image shows the interior of each half.<br>Like all electron microscopy, it depends on fixation and on added contrast.<br><br><img src=\"bc10-s8.png\" style=\"width:100%;max-width:700px;height:auto\">"], "sondas": ["<b>Antibodies, toxins and lectins</b>, tagged with a fluorescent, radioactive or electron-dense label, work as {{c1::probes}} because each one binds its target by natural affinity", "Also called tracers.<br>Phalloidin finds actin and lectins find specific sugars.<br>Antibodies are the most versatile, since one can be raised against almost any protein."], "faloidina": ["The toxin {{c1::phalloidin}} binds <b>actin filaments</b> and blocks their depolymerization, so a fluorescent version stains F-actin", "It comes from the death-cap mushroom <i>Amanita phalloides</i> and is a cyclic peptide of seven amino acids.<br>The same stabilizing effect makes it toxic.<br><br><img src=\"bc10-s13.png\" style=\"width:100%;max-width:700px;height:auto\">"], "tres-filamentos": ["<div data-nebli-organizacao=\"true\"><b>Cytoskeletal filaments</b> by diameter:<br><br>- 7 nm, thinnest and most flexible: {{c1::actin filaments}}<br>- 10 nm, ropelike: {{c1::intermediate filaments}}<br>- 25 nm, widest, hollow and rigid: {{c1::microtubules}}</div>", "The cytoskeleton supports the cell, moves it, divides it and places its organelles.<br>Actin and microtubules are built from globular subunits, intermediate filaments from fibrous proteins.<br><br><img src=\"bc10-s23.png\" style=\"width:100%;max-width:700px;height:auto\">"], "epitelio-citoesqueleto": ["<div data-nebli-organizacao=\"true\"><b>Cytoskeleton</b> of an epithelial cell:<br><br>- microvilli and terminal web: {{c1::actin}}<br>- desmosomes and hemidesmosomes: {{c1::intermediate filaments}}<br>- long axis from apex to base: {{c1::microtubules}}</div>", "Actin fills the microvilli and forms the terminal web at the adherens junction.<br>Intermediate filaments tie cells to each other at desmosomes and to the basal lamina at hemidesmosomes.<br><br><img src=\"bc10-s24.png\" style=\"width:100%;max-width:700px;height:auto\">"], "fi-resistencia": ["<b>Epithelial cells</b> lacking {{c1::intermediate filaments}} rupture when the sheet is stretched, because these filaments bear the tensile load", "Still not static: phosphorylation remodels them, as when the nuclear lamina breaks down in mitosis.<br><br><img src=\"bc10-s27.png\" style=\"width:100%;max-width:700px;height:auto\">"], "laminas": ["Among the intermediate filaments, only the {{c1::lamins}} are present in <b>every cell</b>, forming a mesh under the inner nuclear membrane", "They build the nuclear lamina, which disassembles when the nuclear envelope breaks down in mitosis and reassembles afterwards.<br><br><img src=\"bc10-s28.png\" style=\"width:100%;max-width:700px;height:auto\">"], "cilio-microvilo": ["<b>Cilia</b> beat because a core of stable {{c1::microtubules}} is bent by dynein, whereas <b>microvilli</b> are filled with {{c1::actin}} and only enlarge the absorptive surface", "Myosin moves along actin, not microtubules, so it does not drive cilia.<br>The basal body anchors each cilium."], "migracao": ["<div data-nebli-organizacao=\"true\"><b>Cell crawling</b> in three steps:<br><br>- protrusion at the front: {{c1::actin polymerization}}<br>- attachment to the substrate: {{c1::integrins}} in focal contacts<br>- traction at the rear: {{c1::myosin II}} on the cortex</div>", "New filaments growing at the leading edge push the membrane forward.<br>Myosin II contracts the cortex and pulls the rear forward.<br><br><img src=\"bc10-s61.png\" style=\"width:100%;max-width:700px;height:auto\">"], "miosina-ii": ["When its light chains are <b>phosphorylated</b>, myosin II self-assembles by noncovalent bonds into a {{c1::bipolar}} filament of 15 to 20 molecules", "Heads stick out at both ends of the filament, so it pulls actin from both sides and can contract: in muscle, stress fibers and the contractile ring.<br><br><img src=\"bc10-s62.png\" style=\"width:100%;max-width:700px;height:auto\">"], "sarcomero": ["In a <b>sarcomere</b>, only thin actin filaments lie in the {{c1::I band}}, while thick myosin filaments span the {{c1::A band}}", "Each sarcomere runs from one Z disc to the next, and its center has the H zone, with myosin only, crossed by the M line.<br>Muscle fibers are packed with myofibrils, chains of sarcomeres, which give the striation.<br><br><img src=\"bc10-s64.png\" style=\"width:100%;max-width:700px;height:auto\">"], "instabilidade-dinamica": ["Growing microtubules keep a <b>GTP cap</b> because tubulin is added faster than its GTP is hydrolyzed, and when hydrolysis reaches the tip the tube shrinks fast, a behavior called {{c1::dynamic instability}}", "Each microtubule keeps switching between growth and shrinkage.<br><br><img src=\"bc10-s39.png\" style=\"width:100%;max-width:700px;height:auto\">"], "mt-polaridade": ["A <b>microtubule</b> is a hollow tube of {{c1::13}} protofilaments of αβ-tubulin dimers all pointing the same way, which gives the tube two different ends", "Subunits are held by noncovalent bonds only.<br><br><img src=\"bc10-s33.png\" style=\"width:100%;max-width:700px;height:auto\">"], "fi-polaridade": ["Because two coiled-coil dimers join <b>antiparallel</b> to form the tetramer, intermediate filaments have no {{c1::polarity}}, so no motor protein can walk on them", "Assembly uses no ATP or GTP."], "actina-atp": ["Each <b>actin monomer</b> carries a bound {{c1::ATP}}, hydrolyzed soon after the monomer joins the filament, so older subunits bind less tightly", "Tubulin uses GTP instead, a classic exam trap.<br>Free monomer is G-actin, the filament F-actin. Actin is about 5% of a typical cell's protein and 20% of a skeletal muscle cell's.<br><br><img src=\"bc10-s55.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True

for _c in CARDS:  # organizador: conjunto no mesmo índice (gate de indução, v8+)
    if _c.get('organizador'):
        _c['text'] = _re.sub(r'\{\{c\d+::', '{{c1::', _c['text'])
finalizar(CARDS, HERE, BUSCA)

from nebli.spec_lib import _call as _ac
_srcs = {c["src"]: c for c in CARDS if c["kind"] == "text"}
for _n in _ac("notesInfo", notes=list(_srcs)):
    _t = _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|strong|em)>", "", m.group(2)) + "}}", _t, flags=_re.S)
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
DUPLICACAO = {"golpe-forca": "ganho: golpe de força da miosina no músculo (saída de Pi), não o batimento do cílio de rpe-golpe-potencia", "rpe-golpe-potencia": "ganho: o batimento do cílio (golpe de potência e de recuperação, lâmina 51), não o golpe de força da miosina no músculo", "fi-resistencia": "ganho: o experimento da lâmina 27 (epitélio sem filamento intermediário se rompe ao ser estirado), não a classificação geral do AnKing", "epitelio-citoesqueleto": "ganho: onde cada filamento fica no epitélio (lâmina 24), não a função geral do AnKing nem o diâmetro de tres-filamentos", "cilio-microvilo": "ganho: contraste cílio × microvilo da questão de prova, não a classificação geral do AnKing", "cinesina-dineina": "ganho: aqui a direção pelas extremidades + e − do microtúbulo (o que a prova cobra); nas cópias AnKing, o sentido anterógrado/retrógrado no axônio"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = {"objetivo": "ferramentas da biologia celular (microscopias e sondas) e os três sistemas do citoesqueleto: estrutura, dinâmica, motoras e funções",
          "centrais": [["citoesqueleto", "tres-filamentos", "fi-resistencia", "fi-polaridade", "mt-polaridade", "nucleacao", "instabilidade-dinamica", "cilio-microvilo", "cinesina-dineina", "posicionamento-organelas", "nexina", "actina-atp", "arranjos-actina", "migracao", "miosina-ii", "deslizamento", "anel-contratil", "taxol-colchicina", "sondas", "gfp"]],
          "exemplos": ["ebs", "faloidina", "imunoouro", "sh-1792150763835", "sh-1791576666292"],
          "outras_aulas": ["lâmina nuclear e cromatina (38 Núcleo interfásico)", "fuso e checkpoints (40 Divisão celular)", "excitação-contração e Ca2+ (Fisiologia)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
