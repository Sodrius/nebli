# Especificação — Compartimentos intracelulares I (UC01 P1, Biologia Celular; 52 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"peroxissomo-vlcfa": {"Extra": "acrescentado o destino do produto (apostila §3.4, item F1-7)"}, "plasmalogenio": {"Extra": "acrescentada a ligação com a mielina (lâmina 45)"}, "zellweger": {"Extra": "acrescentada a RCDP1 da tabela da lâmina 50"}, "gradiente-h": {"Extra": "crédito da imagem retirado de baixo da figura (C5); conteúdo igual"}, "pol-i-nucleolo": {"Extra": "Extra preservado; limpeza de espaços"}}
STRIP_IMG = {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bc14-20261112a"
SHORT = "u1bc14"
LESSON = "2026-uc01-biologia-celular-14-compartimentos-intracelulares-i"
DECK = "NEBLI::UC01::P1::Biologia Celular::14 Compartimentos intracelulares I"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
_FIGS = [3, 11, 36, 37, 13, 15, 23, 24, 25, 27, 30, 33, 38, 42, 44, 46, 49]
MEDIA = {f"bc14-s{n}.png": f"img/bc14-s{n}.png" for n in _FIGS}
IMG = lambda n: f'<img src="bc14-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Palavra-chave (12/11/2026) em AnKing e Referências Externas, 21 consultas (busca/anking.txt: organelle, endosymbiosis, signal sequence, NLS/importin, nuclear pore, "
         "nuclear envelope/lamin, nucleolus, heterochromatin, mitochondria, cristae, mtDNA, fusion/fission, TOM/TIM, chaperone, peroxisome, catalase, VLCFA, plasmalogen, Zellweger, PEX, Cajal); "
         "significado em todos os acervos com 22 consultas (busca/semantica.jsonl); notas NEBLI vivas por palavra (cromatina, nucléolo, organelas). ")
EXCLUIDOS = [
 (1468101834431, "peroxissomo catabolisa VLCFA, ramificados, aminoácidos e etanol: lista longa na lacuna; 1517253383601 cobra a β-oxidação da aula"),
 (1474254023183, "catalase converte etanol no peroxissomo: metabolismo do álcool, não a lâmina 44"),
 (1517254433684, "α-oxidação do ácido fitânico: não dada na aula"),
 (1517254809824, "plasmalogênio, ácidos biliares e esteroides: lista maior que a aula; 1517254977015 cobra o plasmalogênio"),
 (1517255304520, "Zellweger autossômica recessiva por biogênese: duas lacunas com dica; 1517255368067 cobra o PEX da lâmina 50"),
 (1517255547011, "quadro clínico de Zellweger: clínica fora da aula de processo"),
 (1481836324660, "adrenoleucodistrofia: doença não dada na aula"),
 (1487470255062, "catalase e glutationa peroxidase: a aula dá só a catalase do peroxissomo, no autoral peroxissomo"),
 (1468090181130, "definição genérica de chaperona: as chaperonas da importação estão no verso de importacao-mitocondrial; enovelamento é da aula 18"),
 (1554005106779, "cadeia de elétrons na membrana interna (MCAT): dentro do organizador mitocondria-partes"),
 (1553961868233, "nucléolo faz ribossomos (MCAT): repete o autoral nucleolo"),
 (1467682176839, "eucromatina clara na ME: já instalada como nota NEBLI 1791631345990, associada"),
 (1467682160443, "heterocromatina condensada: já há nota NEBLI 1791631345492 na Biologia Molecular; a aula pede o contraste da lâmina 30, coberto pelas associadas"),
 (1469146869487, "doenças mitocondriais em neurônio e músculo: clínica não dada na aula"),
 (1496161930377, "BAX/BAK na membrana externa: apoptose (aula 41)"),
]
FORA_DO_RECORTE = []
A_ = "A-bc14"
LAC_ = ("busquei em AnKing e Referências Externas por palavra (21 termos: organelas, endossimbiose, sequência-sinal, NLS/importina, poro, envelope/lamina, nucléolo, "
        "cromatina, mitocôndria, cristas, mtDNA, fusão/fissão, TOM/TIM, chaperona, peroxissomo, catalase, VLCFA, plasmalogênio, Zellweger, PEX) e por significado "
        "(22 consultas, NEBLI vivo incluído); nenhum card cobra esta relação do item como a aula ensina")

CARDS = [
 # ── B1 compartimentalização (lâminas 3–13)
 au('organelas-endomembrana', ORG('<b>Endomembrane organelles</b> by job:<br><br>- makes membrane lipids and proteins for secretion: {{c1::endoplasmic reticulum}}<br>- modifies and sorts those proteins: {{c1::Golgi apparatus}}<br>- receives material taken up by the cell: {{c1::endosomes}}<br>- digests macromolecules at acidic pH: {{c1::lysosomes}}'),
    'A-aula', A_, 'organelas e funções', 3, "lâminas 3 e 35 e resumo dos veteranos",
    extra='They exchange material by vesicles, the topic of Compartments II and III.<br><br>' + IMG(3), itens=['L3', 'L35', 'F43-1'], organizador=True, lacuna=LAC_),
 au('membranas-organelas', ORG('<b>Organelle boundaries</b>:<br><br>- two membranes, the outer one continuous with the ER: {{c1::nucleus}}<br>- two membranes, the inner one folded into cristae: {{c1::mitochondrion}}<br>- one membrane, continuous with the nuclear envelope: {{c1::endoplasmic reticulum}}<br>- one membrane, no DNA, full of catalase: {{c1::peroxisome}}'),
    'V-pilar', A_, 'membrana simples × dupla', 9, "lâminas 8–9, prova P1 2024 Q4 e P2 da turma 113",
    extra='Two membranes do not mean more importance: they come from invagination in the nucleus and from endosymbiosis in the mitochondrion.', itens=['L8', 'L9', 'F14-1', 'F14-2', 'F25-1'], organizador=True, lacuna=LAC_),
 au('origem-compartimentos', 'The nuclear double membrane arose by {{c1::invagination}} of the plasma membrane, whereas the <b>mitochondrial</b> double membrane comes from {{c1::endosymbiosis}} of an aerobic bacterium',
    'V-prova', A_, 'invaginação × endossimbiose', 8, "lâminas 8–9 e resumo dos veteranos",
    extra='Mitochondria keep a bacteria-like circular genome and their own ribosomes, and stay outside vesicular traffic.', itens=['L8', 'L9', 'F43-2'], lacuna=LAC_),
 au('compartimentalizacao', '<b>Membrane-bound compartments</b> let a cell run reactions that need {{c1::incompatible}} conditions at the same time, like acid hydrolysis in lysosomes and synthesis in the neutral cytosol',
    'V-pilar', A_, 'por que compartimentalizar', 10, "lâminas 10–11 e apostila",
    extra='Each compartment keeps its own concentrations, so reactions are more efficient and each can specialize.<br><br>' + IMG(11), itens=['L10', 'L11', 'F1-1'], lacuna=LAC_),
 au('nucleo-regulacao', 'Because the <b>nuclear envelope</b> separates transcription from {{c1::translation}}, eukaryotic cells can process mRNA before it is used',
    'V-pilar', A_, 'núcleo separa transcrição de tradução', 12, "lâminas 12–13",
    extra='This protects the genome and adds levels of gene regulation absent in bacteria, where ribosomes start on mRNA still being made.<br><br>' + IMG(13), itens=['L12', 'L13'], lacuna=LAC_),
 # ── B2 transporte de proteínas e sequências-sinal (lâminas 15–17)
 au('tres-vias', ORG('<b>Protein transport into organelles</b>:<br><br>- through nuclear pores, without unfolding: {{c1::gated}} transport<br>- across a membrane by protein translocators: {{c1::transmembrane}} transport<br>- inside vesicles between ER, Golgi, lysosomes and cell surface: {{c1::vesicular}} transport'),
    'V-pilar', A_, 'três vias de transporte', 15, "lâmina 15, prova P1 2024 Q4 e resumo dos veteranos",
    extra='A protein with no signal stays in the cytosol.<br>The ER is the gateway to vesicular transport: proteins for the Golgi, endosomes and lysosomes always pass through it first.<br><br><img src="bc14-s15.png" style="width:100%;max-width:700px;height:auto">' + IMG(15), itens=['L15', 'F14-4', 'F43-3'], organizador=True, lacuna=LAC_),
 au('sequencia-sinal', 'A <b>sorting signal</b> is a stretch of {{c1::amino acids}} in the protein itself, necessary and sufficient to send it to one organelle',
    'V-prova', A_, 'sequência-sinal de aminoácidos', 17, "lâminas 16–17, P2 da turma 113 e Alberts cap. 15",
    extra='Without a signal a protein stays in the cytosol.<br>Attached to another protein, the signal sends it to the same organelle.<br>Blobel won the 1999 Nobel for this idea.', itens=['L16', 'L17', 'F39-1', 'LV1', 'F14-4'], lacuna=LAC_),
 au('sinal-clivado', 'Mitochondrial and ER <b>signal sequences</b> are {{c1::cleaved}} after import, whereas nuclear localization signals stay, so nuclear proteins can be reimported after mitosis',
    'A-aula', A_, 'sinal clivado × mantido', 17, "apostila, resumo dos veteranos e Alberts 15-14",
    extra='Different signals can lead to the same organelle, as long as the receptor recognizes them.', itens=['F1-3', 'LV3', 'F43-4'], lacuna=LAC_),
 # ── B3 núcleo (lâminas 20–31)
 au('estruturas-subnucleares', '<b>Subnuclear bodies</b> such as the nucleolus, Cajal bodies and interchromatin granules have no {{c1::membrane}} and mostly process RNA',
    'A-aula', A_, 'estruturas sub-nucleares sem membrana', 21, "lâminas 20–22",
    extra='They are dynamic, forming and dissolving as the RNA they handle changes.', itens=['L21', 'L22'], lacuna=LAC_),
 au('nucleolo', '<b>Cells</b> that make a lot of <b>protein</b> have larger or more {{c1::nucleoli}}',
    'V-prova', A_, 'nucléolo e síntese proteica', 23, "lâmina 23, roteiro Q2 e P2 da turma 113",
    extra='Nucleoli make ribosomal RNA and assemble ribosomes, so more protein synthesis needs more of them.<br><br>' + IMG(23), itens=['L23', 'F25-2', 'F3-1', 'F39-1'], lacuna=LAC_),
 ak('pol-i-nucleolo', 1520275798321, 'A-aula', A_, 'RNA polimerase I no nucléolo', 23, "síntese de rRNA no nucléolo (lâmina 23)", itens=['L23']),
 au('envelope-nuclear', 'The <b>nuclear envelope</b> has two membranes: the outer one is continuous with the {{c1::endoplasmic reticulum}} and bears ribosomes, while the inner one rests on the nuclear lamina',
    'V-pilar', A_, 'envelope de duas membranas', 24, "lâmina 24, P2 da turma 113 e resumo dos veteranos",
    extra='The perinuclear space is continuous with the ER lumen.<br>Nuclear pores cross both membranes.<br><br>' + IMG(24), itens=['L24', 'F25-1'], lacuna=LAC_),
 au('laminas-mitose', 'At mitosis, {{c1::phosphorylation}} of the <b>lamins</b> takes the nuclear lamina and envelope apart, and their dephosphorylation in telophase rebuilds them',
    'A-aula', A_, 'laminas fosforiladas na mitose', 25, "lâmina 25 e apostila",
    extra='Lamins are intermediate filaments under the inner nuclear membrane, where they also anchor chromatin.<br><br>' + IMG(25), itens=['L25'], lacuna=LAC_),
 au('poro-nuclear', 'Small molecules diffuse freely through <b>nuclear pores</b>, but proteins larger than about {{c1::20 kDa}} cross only by active transport through the nucleoporins',
    'V-prova', A_, 'poro: difusão × transporte ativo', 27, "lâminas 26–27 e resumo dos veteranos",
    extra='The same pores export mRNA and ribosomal subunits.<br><br>' + IMG(27), itens=['L26', 'L27', 'F43-6'], lacuna=LAC_),
 au('nls-importina', 'A protein with a <b>nuclear localization signal</b>, rich in lysine and arginine, is carried through the pore by an {{c1::importin}}, still folded',
    'A-aula', A_, 'NLS + importina', 27, "resumo dos veteranos, apostila e P1 2024 Q6",
    extra='GTP-bound Ran, abundant in the nucleus, makes the importin release its cargo.<br>Exportins use the same pores to carry cargo out.', itens=['F43-5', 'F1-2', 'F14-6'], lacuna=LAC_),
 au('cromatina-interfase', '<b>Chromatin</b>, DNA bound to histone and nonhistone proteins, exists in every phase: loosened in {{c1::interphase}} and maximally condensed into chromosomes in mitosis',
    'A-aula', A_, 'cromatina sempre existe', 30, "lâminas 20, 30–31, roteiro Q1 e apostila",
    extra='Heterochromatin stays condensed and silent near the nuclear lamina, euchromatin is open and transcribed.<br><br>' + IMG(30), itens=['L30', 'L31', 'L20', 'F3-1', 'F1-9'], lacuna=LAC_),
 sh(1794532900709, 'azul', A_, 'cromatina = DNA + proteínas', 30, "nota NEBLI viva (Biologia Molecular 20, UC01) que diz a cromatina da lâmina 30", itens=['L30', 'L20']),
 sh(1794623200028, 'azul', A_, 'heterocromatina inativa', 30, "nota NEBLI viva (Biologia Celular 38): troca da nota da UC03 de mesma pergunta e resposta (conferência de fim de UC)", itens=['L30', 'F7-1', 'F1-9']),
 sh(1791631345867, 'azul', A_, 'heterocromatina escura na ME', 30, "nota NEBLI viva (UC03 Biologia Molecular 52) para a figura da lâmina 30", itens=['L30', 'F7-1']),
 sh(1791631345990, 'azul', A_, 'eucromatina clara na ME', 30, "nota NEBLI viva (UC03 Biologia Molecular 52) para a figura da lâmina 30", itens=['L30', 'F7-1']),
 # ── B4 mitocôndrias (lâminas 33–38)
 au('mitocondria-partes', ORG('<b>Mitochondrion</b>:<br><br>- leaky membrane with porins, open up to about 5 kDa: {{c1::outer membrane}}<br>- membrane folded into cristae, holding the respiratory complexes: {{c1::inner membrane}}<br>- compartment where pumped H+ accumulate: {{c1::intermembrane space}}<br>- interior with mtDNA and the Krebs cycle: {{c1::matrix}}'),
    'V-pilar', A_, 'partes da mitocôndria', 33, "lâminas 33–34 e P2 da turma 113",
    extra='The nearly impermeable inner membrane is what keeps the H+ gradient used to make ATP.<br><br>' + IMG(33), itens=['L33', 'L34', 'F25-1'], organizador=True, lacuna=LAC_),
 ak('gradiente-h', 1474253493451, 'A-aula', A_, 'gradiente de H+ na membrana interna', 33, "gradiente eletroquímico da lâmina 33", itens=['L33']),
 au('cristas-atividade', '<b>Mitochondria</b> of very active cells, like heart muscle, have more {{c1::cristae}}, which add inner-membrane area for ATP synthesis',
    'A-aula', A_, 'cristas acompanham a atividade', 34, "lâmina 34",
    extra='The number and shape of mitochondria also vary with cell type.', itens=['L34'], lacuna=LAC_),
 au('mito-importa', '<b>Mitochondrial DNA</b> encodes only 13 proteins, so most of the about 1,500 mitochondrial proteins are made in the {{c1::cytosol}} and imported',
    'V-prova', A_, 'mitocôndria não é autossuficiente', 34, "lâmina 34, prova P1 2024 Q4, P2 da turma 113 e apostila",
    extra='So mitochondria are not self-sufficient, even with their own DNA and ribosomes.', itens=['F14-3', 'F1-5', 'F25-2', 'L34'], lacuna=LAC_),
 ak('ribossomo-livre', 1468101794395, 'A-aula', A_, 'ribossomos livres fazem proteínas mitocondriais e peroxissomais', 40, "onde nascem as proteínas importadas (P1 2024 Q6, resumo dos veteranos)", itens=['F14-6', 'F43-3']),
 au('fusao-fissao', '<b>Mitochondria</b> constantly fuse, through {{c1::mitofusins}} on the outer membrane, and divide by fission at sites wrapped by ER tubules, mixing their genomes',
    'A-aula', A_, 'mitocôndrias dinâmicas', 38, "lâminas 36–38 e apostila",
    extra='A contracting Drp1 ring cuts the tube, and OPA1 fuses the inner membranes.<br>Mitochondria also travel along microtubules.<br><br>' + IMG(38), itens=['L38', 'L37', 'L36', 'F1-4'], lacuna=LAC_),
 # ── B5 importação mitocondrial (lâminas 40–42)
 au('importacao-mitocondrial', 'In <b>mitochondrial import</b>, an N-terminal signal binds an import receptor, the {{c1::unfolded}} chain threads through the outer and inner membrane translocators at a contact site, and the signal is cut off in the matrix',
    'V-pilar', A_, 'importação mitocondrial', 41, "lâminas 40–42, roteiro Q3, resumo dos veteranos e apostila",
    extra='The translocators are TOM (outer) and TIM (inner).<br>Matrix Hsp70 pulls the chain in with ATP, and Hsp60 refolds it.<br><br>' + IMG(42), itens=['L40', 'L41', 'L42', 'F43-7', 'F1-6', 'F3-2', 'F39-1'], lacuna=LAC_),
 au('nuclear-vs-mito', '<b>Nuclear proteins</b> pass the pore already {{c1::folded}}, whereas <b>mitochondrial proteins</b> must cross the translocators {{c1::unfolded}}',
    'V-prova', A_, 'enovelada × desenovelada', 41, "prova P1 2024 Q6 e Alberts cap. 15",
    extra='Translocator channels are too narrow for a folded chain, so chaperones keep it unfolded, while the nuclear pore is wide enough for a folded protein.<br>Both are made complete on free ribosomes and imported after translation.', itens=['F14-6', 'LV2'], lacuna=LAC_),
 # ── B6 peroxissomos (lâminas 44–50)
 au('peroxissomo', 'The <b>peroxisome</b>, with a single membrane and no DNA, makes H2O2 in oxidative reactions and destroys it with {{c1::catalase}}',
    'V-pilar', A_, 'peroxissomo e catalase', 44, "lâmina 44, prova P1 2024 Q4 e P2 da turma 113",
    extra='H2O2 is toxic, so making and destroying it inside one membrane keeps it away from the cytosol.<br>Urate oxidase is another of its oxidative enzymes.<br><br><img src="bc14-s44.png" style="width:100%;max-width:700px;height:auto">' + IMG(44), itens=['L44', 'F14-2', 'F39-1'], lacuna=LAC_),
 ak('peroxissomo-vlcfa', 1517253383601, 'A-aula', A_, 'β-oxidação de VLCFA', 44, "β-oxidação da lâmina 44 e apostila", itens=['L44', 'F1-7'], extra_add='It shortens these chains and hands the products to mitochondria.'),
 ak('plasmalogenio', 1517254977015, 'A-aula', A_, 'plasmalogênio', 45, "lâmina 45", itens=['L45'], extra_add='Plasmalogen is the main phospholipid of myelin, so peroxisome defects cause neurological disease.'),
 au('formacao-peroxissomo', 'New <b>peroxisomes</b> form when vesicles from the {{c1::endoplasmic reticulum}}, carrying membrane proteins, fuse with vesicles from mitochondria and then grow and divide',
    'A-aula', A_, 'formação do peroxissomo', 46, "lâmina 46",
    extra='Existing peroxisomes can also grow and split in two.<br><br>' + IMG(46), itens=['L46'], lacuna=LAC_),
 au('pex19', 'Peroxisomal <b>membrane proteins</b> are delivered by the cytosolic receptor {{c1::PEX19}}, with PEX3 and PEX16 in the membrane',
    'R-detalhe', A_, 'PEX19 e proteínas de membrana', 47, "lâminas 47 e 49",
    extra='Peroxins, encoded by about 22 PEX genes, build the peroxisome and import its proteins.', itens=['L47'], lacuna=LAC_),
 au('pts', 'Peroxisomal <b>matrix proteins</b> carry a peroxisomal targeting signal, PTS1, the C-terminal tripeptide {{c1::SKL}}, or PTS2, and can be imported already folded',
    'A-aula', A_, 'PTS1/PTS2', 48, "lâminas 48–49 e apostila",
    extra='PEX5 reads PTS1 and PEX7 reads PTS2, and these receptors recycle.<br>PEX19 handles membrane proteins instead.<br><br>' + IMG(49), itens=['L48', 'L49', 'F1-8'], lacuna=LAC_),
 ak('zellweger', 1517255368067, 'A-aula', A_, 'Zellweger por mutação PEX', 50, "doenças peroxissomais (lâmina 50) e apostila", itens=['L50', 'F1-10'], extra_add='Rhizomelic chondrodysplasia punctata (PEX7) blocks plasmalogen synthesis.'),
 au("corpos-subnucleares", ORG("<b>Subnuclear bodies</b> by RNA handled:<br><br>- ribosomal RNA synthesis and ribosome assembly: {{c1::nucleolus}}<br>- processing of small nuclear and nucleolar RNAs: {{c1::Cajal bodies}}<br>- storage of splicing factors: {{c1::interchromatin granules}}"), "A-aula", A_, "o que cada corpo sub-nuclear faz", 22, "falta apontada pelo revisor único", extra="Interchromatin granules are also called speckles.<br>GEMS (gemini of Cajal bodies) is a fourth membraneless body, found next to Cajal bodies.", itens=['L21', 'L22'], lacuna=LAC_, organizador=True),
 au("nucleolo-mitose", "The <b>nucleolus</b> is present in the nucleus during {{c1::interphase}} and disappears in mitosis", "A-aula", A_, "nucléolo na interfase", 23, "falta apontada pelo revisor único", extra="It re-forms when the cell leaves mitosis, so it is not found only in dividing cells.", itens=['F39-1', 'L23'], lacuna=LAC_),
 au("ran-gtp", "In the <b>nucleus</b>, {{c1::Ran}}-GTP binds the importin and makes it release its cargo, so import is one-way", "A-aula", A_, "Ran-GTP solta a carga", 27, "falta apontada pelo revisor único", extra="In the cytosol Ran carries GDP, and the importin returns empty to be reused.", itens=['F1-2'], lacuna=LAC_),
 au("fissao-re-drp1", "<b>Mitochondrial fission</b> starts where tubules of the {{c1::endoplasmic reticulum}} wrap the organelle, and a ring of {{c2::Drp1}} then cuts it using GTP", "A-aula", A_, "fissão marcada pelo RE", 37, "falta apontada pelo revisor único", extra="The ER marks the cutting site like a ruler, and Drp1 is the scissors.<br><br><img src=\"bc14-s37.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L37', 'F1-4'], lacuna=LAC_),
 au("mito-microtubulos", "<b>Mitochondria</b> are distributed through the cell along {{c1::microtubules}}", "R-detalhe", A_, "mitocôndrias nos microtúbulos", 36, "falta apontada pelo revisor único", extra="Organelles either move freely through the cytosol or are anchored by the cytoskeleton.<br><br><img src=\"bc14-s36.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L36'], lacuna=LAC_),
 au("importacao-energia", "<b>Mitochondrial import</b> is powered by the inner-membrane H+ gradient, which pulls the positive signal in, and by {{c1::Hsp70}} in the matrix, which pulls the chain through using ATP", "A-aula", A_, "energia da importação mitocondrial", 42, "falta apontada pelo revisor único", extra="Without the gradient, import stops even if ATP is available.", itens=['F1-6'], lacuna=LAC_),
 au("sinal-receptor", ORG("<b>Receptor</b> that reads each signal:<br><br>- nuclear localization signal, in the cytosol: {{c1::importin}}<br>- N-terminal mitochondrial signal, on the outer membrane: {{c1::TOM20}}<br>- peroxisomal targeting signal 1 (PTS1), the C-terminal SKL: {{c1::PEX5}}<br>- peroxisomal targeting signal 2 (PTS2), N-terminal: {{c1::PEX7}}"), "A-aula", A_, "receptor de cada sinal", 41, "falta apontada pelo revisor único", extra="No receptor, no import: the signal alone does not target the protein.<br>TOM20 is part of the translocase of the outer mitochondrial membrane.", itens=['F1-8', 'L41'], lacuna=LAC_, organizador=True),
 au("peroxissomo-figado-rim", "<b>Peroxisomes</b>, the site of H2O2-generating oxidative reactions, are found in nearly all cells and are most abundant in {{c1::liver}} and kidney cells", "R-detalhe", A_, "peroxissomo no fígado e rim", 44, "falta apontada pelo revisor único", extra="Liver and kidney handle heavy loads of lipids and toxic molecules, which peroxisomes oxidize.<br>Their catalase can pile up as a crystal.", itens=['F39-1', 'L44'], lacuna=LAC_),
]
# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05/07, 13/11): achados de auditoria-completude.json; NEBLI vivo e AnKing antes de autoral (busca/semantica.jsonl, chaves rev-*).
RPE_ = "revisão pós-entrega: " + LAC_ + ". Busca de 13/11 por significado em todos os acervos (rev-tom, rev-mrna, rev-import, rev-mitosig, rev-pex, rev-mitolipid, rev-organelle-grow, rev-perox-liver): nenhum card AnKing, MCAT ou NEBLI vivo diz esta relação."
CARDS += [
 au('rpe-funcoes-organelas', ORG('<b>Cell compartments by job</b>:<br><br>- holds the genome, makes DNA and RNA: {{c1::nucleus}}<br>- makes most ATP by oxidative phosphorylation: {{c1::mitochondrion}}<br>- oxidizes very-long-chain fatty acids and toxic molecules: {{c1::peroxisome}}<br>- protein synthesis and glycolysis, in the fluid between organelles: {{c1::cytosol}}'), 'A-aula', A_, 'o que cada compartimento faz', 3, "lâminas 3 e 35; resumo de veterano P2 p42; Alberts Tabela 15-1", extra='Mitochondria also oxidize fatty acids, but they capture the energy as ATP, whereas peroxisomes pass electrons to O2 and make H2O2.', itens=['L3', 'L35'], lacuna=RPE_, organizador=True),
 au('rpe-protecao-genoma', 'Separating the <b>genome</b> from cytosolic nucleases and reactive oxygen species is a protective role of the {{c1::nuclear envelope}}', 'A-aula', A_, 'envelope protege o genoma', 12, "lâmina 12; resumo de veterano P2; apostila §1.1", extra='DNA is one very long molecule, so a break in it can damage a gene.<br>Keeping it in its own compartment keeps those threats away.', itens=['L12'], lacuna=RPE_),
 sh(1794542269025, 'azul', A_, 'splicing alternativo multiplica proteínas', 12, "nota NEBLI viva (Biologia Molecular 22): a maior complexidade da lâmina 12", itens=['L12']),
 au('rpe-mrna-etapas', ORG('<b>Eukaryotic mRNA</b> before translation:<br><br>- 5\' end modified: {{c1::capping}}<br>- introns removed: {{c1::splicing}}<br>- tail added: {{c1::polyadenylation}}<br>- moved through the pores: {{c1::export}}'), 'A-aula', A_, 'etapas do mRNA entre transcrição e tradução', 13, "lâminas 12-13; Alberts cap. 15", extra='The cap and the poly-A tail protect the mRNA from degradation, and export lets only processed mRNA reach the ribosomes.', itens=['L13', 'L12'], lacuna=RPE_, organizador=True),
 sh(1794541908016, 'azul', A_, 'exportação nuclear: exportina e Ran', 17, "nota NEBLI viva (Biologia Celular 38): o sinal de exportação da tabela da lâmina 17", itens=['L17']),
 sh(1794535363452, 'azul', A_, 'KDEL devolve proteínas ao RE', 17, "nota NEBLI viva (Biologia Celular 18): o sinal de retorno ao RE da tabela da lâmina 17", itens=['L17']),
 sh(1794543746693, 'azul', A_, 'sinal do RE hidrofóbico', 17, "nota NEBLI viva (Biologia Molecular 23): o sinal de importação ao RE da tabela da lâmina 17", itens=['L17']),
 sh(1794541906451, 'azul', A_, 'envelope em vesículas na mitose, fusão na telófase', 25, "nota NEBLI viva (Biologia Celular 38): o ciclo do envelope da lâmina 25", itens=['L25']),
 sh(1794541907453, 'azul', A_, 'emaranhado de nucleoporinas no poro', 26, "nota NEBLI viva (Biologia Celular 38): o porquê do limite de 20 kDa (lâminas 26-27)", itens=['L26', 'L27']),
 au('rpe-importacao-etapas', ORG('Protein with a <b>nuclear signal</b>, in order:<br><br>- binds the signal in the cytosol: {{c1::importin}}<br>- crosses the pore by interacting with: {{c1::nucleoporins}}<br>- releases the cargo inside the nucleus: {{c1::Ran-GTP}}'), 'A-aula', A_, 'importação nuclear em etapas', 27, "lâmina 27; resumo de veterano P2 p44", extra='The empty importin returns to the cytosol to be reused, so one receptor can carry many cargos.', itens=['L27', 'L26'], lacuna=RPE_, organizador=True),
 au('rpe-porina-tom', 'Porins open the <b>outer mitochondrial membrane</b> to molecules up to 5 kDa, but proteins cross only through the {{c1::TOM}} complex', 'A-aula', A_, 'porina × TOM', 33, "lâmina 33; prova P2 turma 113 (importação mitocondrial não depende de poros)", extra='TOM stands for translocase of the outer membrane.<br>Porins are open channels with a size limit, whereas TOM recognizes the signal and threads the chain through unfolded.<br><br><img src="bc14-s33.png" style="width:100%;max-width:700px;height:auto">', itens=['L33', 'F39-1'], lacuna=RPE_),
 au('rpe-lipidios-mito', 'Because mitochondria stay outside vesicular traffic, they get most of their membrane <b>phospholipids</b> one by one, on water-soluble carrier proteins, from the {{c1::endoplasmic reticulum}}', 'A-aula', A_, 'lipídeos da mitocôndria vêm do RE', 37, "lâmina 37; resumo de veterano P2 p45; Alberts p. 505", extra='The transfer happens at contact sites between the two membranes, the same sites where the ER marks mitochondrial fission.', itens=['L37'], lacuna=RPE_),
 au('rpe-helice-mito', 'A <b>mitochondrial signal</b> at the N-terminus folds into an amphipathic {{c1::α-helix}}, positive on one face and hydrophobic on the other', 'A-aula', A_, 'sinal mitocondrial: hélice anfipática', 41, "lâmina 41; apostila §3.3", extra='The import receptor recognizes this shape, not an exact sequence.<br>The negative potential of the inner membrane then pulls the positive face into the matrix.', itens=['L41'], lacuna=RPE_),
]

CORRECOES = {"organelas-endomembrana": ["<div data-nebli-organizacao=\"true\"><b>Endomembrane organelles</b> by job:<br><br>- makes membrane lipids and proteins for secretion: {{c1::endoplasmic reticulum}}<br>- modifies and sorts those proteins: {{c1::Golgi apparatus}}<br>- receives material taken up by the cell: {{c1::endosomes}}<br>- digests macromolecules at acidic pH: {{c1::lysosomes}}</div>", "The ER and Golgi are separate organelles, not one continuous membrane: they exchange material by vesicles, the topic of Compartments II and III.<br><br><img src=\"bc14-s3.png\" style=\"width:100%;max-width:700px;height:auto\">"], "membranas-organelas": ["<div data-nebli-organizacao=\"true\"><b>Organelle boundaries</b>:<br><br>- two membranes, with pores for traffic: {{c1::nucleus}}<br>- two membranes, the inner one folded into cristae: {{c1::mitochondrion}}<br>- one membrane, rough form carries ribosomes: {{c1::endoplasmic reticulum}}<br>- one membrane, no DNA, full of catalase: {{c1::peroxisome}}</div>", "Two membranes do not mean more importance: they come from invagination in the nucleus and from endosymbiosis in the mitochondrion."], "compartimentalizacao": ["<b>Membrane-bound compartments</b> let a cell run reactions that need incompatible conditions side by side, like <u>acid hydrolysis</u> in {{c1::lysosomes}} and synthesis in the neutral cytosol", "Each compartment keeps its own concentrations, so reactions are more efficient and each can specialize.<br><br><img src=\"bc14-s11.png\" style=\"width:100%;max-width:700px;height:auto\">"], "tres-vias": ["<div data-nebli-organizacao=\"true\"><b>Protein transport routes</b>:<br><br>- nucleus, through its pores: {{c1::gated}} transport<br>- mitochondria, peroxisomes and ER, through protein translocators: {{c1::transmembrane}} transport<br>- Golgi, lysosomes and endosomes, fed by the ER: {{c1::vesicular}} transport</div>", "A protein with no signal stays in the cytosol.<br>Golgi, lysosomes, endosomes and even the nuclear membranes get their proteins through the ER, while the nuclear interior, mitochondria and peroxisomes get them straight from the cytosol.<br><br><img src=\"bc14-s15.png\" style=\"width:100%;max-width:700px;height:auto\">"], "sinal-clivado": ["Mitochondrial and ER <b>signal sequences</b> are cut off after import, but {{c1::nuclear localization}} signals stay, so nuclear proteins can be reimported after mitosis", "Peroxisomal PTS signals also stay and can be reused.<br>Different signals can lead to the same organelle, as long as the receptor recognizes them."], "estruturas-subnucleares": ["<b>Subnuclear bodies</b> such as the nucleolus, Cajal bodies and interchromatin granules have no {{c1::membrane}} and mostly process RNA", "They are dynamic protein and RNA assemblies that form by phase separation, with no lipid bilayer."], "envelope-nuclear": ["The <b>nuclear envelope</b> has two membranes: the outer one is continuous with the {{c1::endoplasmic reticulum}}, while the inner one rests on the nuclear lamina", "So the outer membrane bears ribosomes, and the perinuclear space is continuous with the ER lumen.<br>Nuclear pores cross both membranes.<br><br><img src=\"bc14-s24.png\" style=\"width:100%;max-width:700px;height:auto\">"], "laminas-mitose": ["At the start of mitosis the <b>lamins</b> are {{c1::phosphorylated}}, so the nuclear lamina and envelope disassemble, and in telophase the reverse change lets them re-form", "Lamins are intermediate filaments under the inner nuclear membrane, where they also anchor chromatin.<br><br><img src=\"bc14-s25.png\" style=\"width:100%;max-width:700px;height:auto\">"], "nls-importina": ["A protein with a <b>nuclear localization signal</b>, rich in lysine and arginine, is carried through the pore by an {{c1::importin}}, still folded", "Transport through the pore spends GTP.<br>Exportins use the same pores to carry cargo out."], "cromatina-interfase": ["<b>Chromatin</b>, DNA bound to histone and nonhistone proteins, exists in every phase of the cell cycle: loosened in interphase and condensed into {{c1::chromosomes}} for mitosis", "Heterochromatin stays condensed and silent near the nuclear lamina, euchromatin is open and transcribed.<br><br><img src=\"bc14-s30.png\" style=\"width:100%;max-width:700px;height:auto\">"], "mito-importa": ["<b>Mitochondrial DNA</b> encodes only {{c1::13}} proteins, so most of the about 1,500 mitochondrial proteins are made in the {{c2::cytosol}} and imported", "So mitochondria are not self-sufficient, even with their own DNA and ribosomes."], "fusao-fissao": ["<b>Mitochondria</b> constantly fuse, which mixes their genomes, through {{c1::mitofusins}} in the outer membrane and {{c2::OPA1}} in the inner one, and also divide by fission", "Fusion lets healthy mitochondrial DNA complement damaged copies.<br><br><img src=\"bc14-s38.png\" style=\"width:100%;max-width:700px;height:auto\">"], "importacao-mitocondrial": ["In <b>mitochondrial import</b>, an N-terminal signal binds a receptor, and the {{c1::unfolded}} chain crosses the outer and inner membrane translocators (TOM and TIM) at a contact site", "Cytosolic chaperones keep the chain unfolded.<br>In the matrix a peptidase cuts off the signal and Hsp60 refolds the protein.<br><br><img src=\"bc14-s42.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True
ESCOPO_ = {"objetivo": "por que a célula eucarionte tem compartimentos, como as proteínas chegam a cada um e a estrutura de núcleo, mitocôndria e peroxissomo",
          "centrais": [["compartimentos", "compartimentalizacao", "nucleo-regulacao", "tres-vias", "sequencia-sinal", "envelope-nuclear", "poro-nuclear", "nucleolo", "membranas-organelas", "origem-compartimentos", "mitocondria-partes", "mito-importa", "importacao-mitocondrial", "nuclear-vs-mito", "peroxissomo"]],
          "exemplos": ["zellweger"],
          "outras_aulas": ["RE, tradução associada a membrana e vesículas (16 Compartimentos II)", "modificações, enovelamento e secreção (18 Compartimentos III)", "cromatina e nucleossomo (Biologia Molecular 20, associado)", "cadeia respiratória (Bioquímica)"]}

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
DUPLICACAO = {"rpe-lipidios-mito": "ganho: de onde vêm os fosfolipídeos da mitocôndria (transferência por proteínas, fora do tráfego vesicular), não o envelope nuclear contínuo com o RE", "formacao-peroxissomo": "ganho: o RE como fonte das vesículas que formam o peroxissomo (lâmina 46), não a continuidade com o envelope nuclear"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = ESCOPO_
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# formatação final (revisor independente, 14/11)
FMT_FIMUC = {"peroxissomo": [None, "H2O2 is toxic, so making and destroying it inside one membrane keeps it away from the cytosol.<br>Urate oxidase is another of its oxidative enzymes.<br><br><img src=\"bc14-s44.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c["key"] in FMT_FIMUC:
        _t, _x = FMT_FIMUC[_c["key"]]
        if _t: _c["text"] = _t
        if _x: _c["extra"] = _x
