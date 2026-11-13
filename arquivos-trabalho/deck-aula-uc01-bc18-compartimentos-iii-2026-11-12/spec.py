# Especificação — Compartimentos intracelulares III (UC01 P1, Biologia Celular; 57 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"ubiquitina": {"Extra": "crédito retirado (C5); conteúdo igual"}, "m6p": {"Extra": "crédito retirado (C5); conteúdo igual"}, "merocrina": {"Extra": "crédito retirado (C5); conteúdo igual"}, "apocrina": {"Extra": "crédito retirado (C5); conteúdo igual"}, "holocrina": {"Extra": "crédito retirado (C5); conteúdo igual"}}
STRIP_IMG = {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bc18-20261112a"
SHORT = "u1bc18"
LESSON = "2026-uc01-biologia-celular-18-compartimentos-intracelulares-iii"
DECK = "NEBLI::UC01::P1::Biologia Celular::18 Compartimentos intracelulares III"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
_FIGS = [20, 23, 28, 30, 32, 34, 37, 38, 45]
MEDIA = {f"bc18-s{n}.png": f"img/bc18-s{n}.png" for n in _FIGS}
IMG = lambda n: f'<img src="bc18-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Palavra-chave (12/11/2026) em AnKing e Referências Externas, 16 consultas (busca/anking.txt: chaperone/Hsp, disulfide isomerase, N-linked/dolichol, O-linked, calnexin, "
         "ubiquitin/proteasome, unfolded protein response, KDEL, mannose-6-phosphate, proinsulin/C-peptide, POMC, secretion, holocrine/merocrine/apocrine, mucin/goblet, GPI, Golgi); "
         "notas NEBLI vivas (cópias AnKing já instaladas e as notas das aulas 03 e 16). ")
EXCLUIDOS = [
 (1468180498878, "fosfotransferase da manose: detalhe; a manose-6-fosfato entra pelo 1468180509631"),
 (1475982685941, "dolicol na síntese de colesterol: Bioquímica de lipídeos; o dolicol da N-glicosilação está no autoral n-glicosilacao"),
 (1554094600128, "definição genérica de glicosilação (MCAT)"),
 (1554077239974, "pontes dissulfeto pela oxidação de cisteínas (MCAT): química de aminoácidos (Bioquímica); a PDI está no autoral pdi"),
 (1495594971635, "inibidores de proteassomo: farmacologia"), (1495595300874, "ubiquitinação recruta o proteassomo: repete 1468101810757"),
 (1462122608618, "peptídeo-sinal da pré-pró-insulina: já instalado como nota NEBLI 1792240365568, associada"),
 (1462122701249, "peptídeo C como marcador clínico: clínica não dada na aula"), (1462122859168, "insulina exógena e peptídeo C: clínica"),
 (1461871709857, "lista da família POMC com quatro itens: a aula dá ACTH e MSH, no autoral pomc"),
 (1523305593012, "exemplos de glândula merócrina: a aula dá o modo de secreção, não os exemplos"), (1523305699223, "mama apócrina: exemplo não dado"), (1523305751823, "sebácea holócrina: exemplo não dado"),
 (1701196119804, "secreção merócrina (Histology): parágrafo longo com muitas lacunas"),
]
FORA_DO_RECORTE = []
A_ = "A-bc18"
LAC_ = ("busquei em AnKing e Referências Externas por palavra (16 termos: chaperonas, PDI, N/O-glicosilação, calnexina, ubiquitina, UPR, KDEL, manose-6-fosfato, insulina, POMC, "
        "secreção, glândulas, mucina, GPI, Golgi) e nas notas NEBLI vivas; nenhum card cobra esta relação do item como a aula ensina")

CARDS = [
 # ── B1 modificações pós-traducionais (lâminas 5–11)
 au('mpt-re', ORG('<b>Post-translational</b> changes in the ER:<br><br>- reaching the right 3D shape, helped by chaperones: {{c1::folding}}<br>- covalent links between cysteines: {{c1::disulfide bonds}}<br>- sugar chains that mark the protein: {{c1::glycosylation}}'),
    'V-pilar', A_, 'três modificações no RE', 16, "lâminas 5, 16, 22 e 24 e Alberts",
    extra='They begin in the ER and continue in the Golgi.<br>A newly made protein usually needs this processing before it works.', itens=['L5', 'L16', 'L22', 'L24', 'LV2', 'F13-1'], organizador=True, lacuna=LAC_),
 au('mpt-exemplos', ORG('<b>Post-translational modifications</b> and what they do:<br><br>- tags a protein for degradation by the proteasome: {{c1::polyubiquitylation}}<br>- switches proteins on or off in signaling cascades: {{c1::phosphorylation}}<br>- links a protein to the outer face of the membrane: {{c1::GPI anchor}}'),
    'A-aula', A_, 'exemplos de modificações', 6, "lâminas 6 e 25",
    extra='GPI stands for glycosylphosphatidylinositol, added in the ER.<br>Glycans and the histone code are other examples.', itens=['L6', 'L25'], organizador=True, lacuna=LAC_),
 sh(1794524868709, 'azul', A_, 'âncora lipídica e GPI', 25, "nota NEBLI viva (03 Membrana plasmática) que diz a âncora GPI da lâmina 25", itens=['L25']),
 au('estrutura-funcao', 'A <b>protein</b> works only once it reaches its {{c1::3D conformation}}, which brings amino acids far apart in the sequence together into a binding site',
    'V-pilar', A_, 'estrutura define função', 11, "lâmina 11, P1 2021 e roteiro Q7",
    extra='Many proteins also need processing, such as glycosylation, before they work.', itens=['L11', 'F12-1', 'F64-1'], lacuna=LAC_),
 # ── B2 sequências-sinal (lâminas 12–13)
 au('sinal-posicao', '<b>Sorting signals</b> are not always N-terminal: the peroxisomal SKL lies at the {{c1::C-terminus}}, and some signals sit in the middle of the protein',
    'A-aula', A_, 'posição do sinal', 13, "lâminas 12–13",
    extra='The ER and mitochondrial signals are N-terminal, while the nuclear localization signal can be internal.', itens=['L12', 'L13'], lacuna=LAC_),
 # ── B3 enovelamento (lâminas 16–24)
 au('enovelamento-cotraducional', '<b>Protein folding</b> can begin {{c1::co-translationally}}, while the chain is still coming out of the ribosome',
    'A-aula', A_, 'dobramento cotraducional', 17, "lâmina 17",
    extra='Folding happens in the ER and in the mitochondrial matrix, and chaperones help it.', itens=['L17', 'F13-2', 'F39-1'], lacuna=LAC_),
 sh(1792240994942, 'azul', A_, 'chaperona ajuda o dobramento', 18, "nota NEBLI viva (cópia AnKing) que define chaperona (lâmina 18, roteiro Q6)", itens=['L18', 'F64-1']),
 au('chaperonas', ORG('<b>Chaperones</b>:<br><br>- binds exposed hydrophobic stretches of the growing chain: {{c1::Hsp70}}<br>- closed barrel that folds the finished protein inside: {{c1::Hsp60}}'),
    'V-pilar', A_, 'Hsp70 × Hsp60', 20, "lâminas 18–21, P1 2024 Q4/Q18 e apostila",
    extra='Both hydrolyze ATP with each binding cycle and prevent aggregation.<br>They are not a template for the final shape.<br><br>' + IMG(20), itens=['L18', 'L19', 'L20', 'L21', 'F1-1', 'F13-4', 'F13-1'], organizador=True, lacuna=LAC_),
 au('pdi', 'In the oxidizing <b>ER</b> lumen, {{c1::protein disulfide isomerase}} forms and reshuffles disulfide bonds until the most stable fold is reached',
    'A-aula', A_, 'PDI', 23, "lâmina 23, apostila e resumo dos veteranos",
    extra='The cytosol is reducing, so disulfide bonds form in the ER, and secreted proteins rely on them to stay stable.<br><br>' + IMG(23), itens=['L23', 'F1-2', 'F42-1'], lacuna=LAC_),
 # ── B4 glicosilação no RE (lâminas 25–30)
 sh(1794524869116, 'azul', A_, 'N-glicosilação na asparagina', 26, "nota NEBLI viva (cópia AnKing, 03) para as lâminas 26–28", itens=['L26', 'L27']),
 au('n-glicosilacao', 'In <b>N-linked glycosylation</b>, a preformed 14-sugar block is moved from the lipid {{c1::dolichol}} onto an asparagine by oligosaccharyl transferase beside the translocator',
    'A-aula', A_, 'bloco pré-formado', 28, "lâminas 26–28 e apostila",
    extra='Most proteins made in the ER are glycosylated, its main biosynthetic job.<br>The block has N-acetylglucosamine, mannose and glucose.<br><br>' + IMG(28), itens=['L26', 'L27', 'L28', 'F1-3'], lacuna=LAC_),
 au('calnexina', 'In the <b>ER</b>, the chaperone {{c1::calnexin}} holds glycoproteins that carry one glucose, so the sugar marks whether the protein has finished folding',
    'V-prova', A_, 'açúcar marca o enovelamento', 30, "lâminas 29–30, P1 2024 Q4, P2 da turma 113 e apostila",
    extra='A glucosidase trims the glucose and the protein leaves, or a glucosyl transferase adds it back if still unfolded.<br><br>' + IMG(30), itens=['L29', 'L30', 'F24-1', 'F13-1', 'F1-4'], lacuna=LAC_),
 # ── B5 mal enoveladas (lâminas 31–34)
 au('erad', 'A protein that never folds in the <b>ER</b> is sent back to the {{c1::cytosol}}, tagged with ubiquitin and destroyed by the proteasome',
    'V-prova', A_, 'mal enovelada volta ao citosol', 31, "lâminas 31–32, apostila e Alberts",
    extra='Some proteins misfold up to 80% of the time, so this quality control is constant.<br><br>' + IMG(32), itens=['L31', 'L32', 'F1-4', 'LV1'], lacuna=LAC_),
 ak('ubiquitina', 1468101810757, 'A-aula', A_, 'ubiquitinas levam ao proteassomo', 32, "via ubiquitina-proteassomo (lâmina 32)", itens=['L32']),
 sh(1792240995317, 'azul', A_, 'proteassomo', 32, "nota NEBLI viva (cópia AnKing) do proteassomo (lâmina 32)", itens=['L32']),
 au('upr', 'Misfolded proteins piling up in the <b>ER</b> trigger the {{c1::unfolded protein response}}, which makes more chaperones and slows protein entry into the ER',
    'A-aula', A_, 'UPR', 34, "lâminas 33–34, apostila e Alberts",
    extra='This is ER stress: the cell tries to raise its folding capacity.<br><br>' + IMG(34), itens=['L33', 'L34', 'LV1'], lacuna=LAC_),
 # ── B6 RE → Golgi (lâminas 36–37)
 sh(1794534366958, 'azul', A_, 'RE → Golgi por vesículas', 36, "nota NEBLI viva (16 Compartimentos II) que diz a lâmina 36", itens=['L36']),
 au('kdel', 'ER-resident proteins that escape to the <b>Golgi</b> carry a {{c1::KDEL}} sequence and are returned to the ER in COPI vesicles',
    'A-aula', A_, 'KDEL e COPI', 37, "lâmina 37 e apostila",
    extra='KDEL stands for Lys-Asp-Glu-Leu, at the C-terminus of soluble ER proteins.<br>Membrane residents use KKXX instead.<br><br>' + IMG(37), itens=['L37', 'F1-8'], lacuna=LAC_),
 # ── B7 Golgi (lâminas 38–43)
 au('golgi-cisternas', ORG('<b>Golgi cisternae</b> by modification:<br><br>- phosphorylates oligosaccharides of lysosomal proteins: {{c1::cis}}<br>- removes mannose and adds N-acetylglucosamine: {{c1::medial}}<br>- adds galactose and sialic acid, sulfates tyrosines: {{c1::trans}}'),
    'A-aula', A_, 'modificações por cisterna', 38, "lâminas 38–39, apostila e resumo dos veteranos",
    extra='Glycosidases and glycosyl transferases build complex oligosaccharides.<br>Sorting happens at the trans Golgi network.<br><br>' + IMG(38), itens=['L38', 'L39', 'F1-5', 'F42-2', 'LV3'], organizador=True, lacuna=LAC_),
 sh(1794534367207, 'verde', A_, 'Golgi cis × trans', 38, "nota NEBLI viva (16 Compartimentos II) que diz cis e trans", itens=['L38']),
 ak('m6p', 1468180509631, 'A-aula', A_, 'manose-6-fosfato para lisossomo', 38, "fosforilação de oligossacarídeos lisossômicos (lâmina 38, apostila)", itens=['L38', 'F1-5']),
 au('o-glicosilacao', 'N-linked sugars are added as a preformed block to asparagine in the ER, whereas <b>O-linked</b> sugars are added one at a time to serine or threonine in the {{c1::Golgi}}',
    'A-aula', A_, 'N × O-glicosilação', 41, "lâminas 40–41 e apostila",
    extra='Mucins of mucus and proteoglycan core proteins are heavily O-glycosylated.', itens=['L40', 'L41', 'F1-6'], lacuna=LAC_),
 au('glicosilacao-funcao', 'Adding sugars in the <b>Golgi</b> can change a protein\'s structure, function and {{c1::stability}}, beyond marking it',
    'A-aula', A_, 'para que glicosilar', 42, "P1 2024 Q8 e lâminas 42–43",
    extra='Exposed sugars also serve in cell recognition and shield the surface from chemical and mechanical damage.', itens=['F13-3', 'L42', 'L43', 'F42-1'], lacuna=LAC_),
 sh(1794524870022, 'verde', A_, 'açúcares e reconhecimento', 42, "nota NEBLI viva (03 Membrana plasmática): reconhecimento celular (lâmina 42)", itens=['L42']),
 sh(1794524869642, 'azul', A_, 'glicocálice', 43, "nota NEBLI viva (03 Membrana plasmática): glicocálice e proteção (lâmina 43)", itens=['L43']),
 # ── B8 clivagem (lâminas 44–45)
 au('pomc', 'Cleaving the precursor <b>POMC</b> at different sites gives ACTH in the anterior pituitary and {{c1::MSH}} in the intermediate lobe',
    'A-aula', A_, 'clivagem diferencial', 44, "lâmina 44 e apostila",
    extra='POMC is pro-opiomelanocortin, ACTH is adrenocorticotropic hormone and MSH is melanocyte-stimulating hormone.<br>Proteolytic cleavage is irreversible.', itens=['L44', 'F1-7'], lacuna=LAC_),
 au('insulina', ORG('<b>Insulin processing</b>:<br><br>- loses its signal peptide in the ER: {{c1::preproinsulin}}<br>- loses the C-peptide in Golgi granules: {{c1::proinsulin}}'),
    'A-aula', A_, 'pré-pró-insulina → insulina', 45, "lâmina 45 e apostila",
    extra='Mature insulin is chains A and B joined by disulfide bonds (51 amino acids), made with help from chaperones and PDI.<br><br>' + IMG(45), itens=['L45', 'F1-7'], organizador=True, lacuna=LAC_),
 sh(1792240366169, 'azul', A_, 'peptídeo C clivado nos grânulos', 45, "nota NEBLI viva (cópia AnKing) da clivagem do peptídeo C (lâmina 45)", itens=['L45']),
 sh(1792240365568, 'rosa', A_, 'peptídeo-sinal da pré-pró-insulina', 45, "nota NEBLI viva (UC03 Bioquímica 10) que diz a primeira clivagem", itens=['L45']),
 # ── B9 secreção (lâminas 47–55)
 sh(1794534367459, 'verde', A_, 'vesículas com capa', 48, "nota NEBLI viva (16 Compartimentos II): capas identificam as vesículas (lâmina 48)", itens=['L47', 'L48']),
 sh(1794524872887, 'verde', A_, 'exocitose constitutiva × regulada', 50, "nota NEBLI viva (03 Membrana plasmática) que diz as duas vias da lâmina 50", itens=['L49', 'L50', 'LV4']),
 au('regulada-ca', 'In <b>regulated secretion</b>, cargo waits in secretory granules and is released in a burst when a signal raises cytosolic {{c1::Ca2+}}',
    'V-prova', A_, 'secreção regulada', 50, "lâminas 49–52, P1 2024 Q7 e apostila",
    extra='Only specialized cells do it, for hormones, neurotransmitters and digestive enzymes.<br>Insulin from β cells is the classic case.', itens=['L50', 'L51', 'L52', 'F13-2', 'F1-9', 'F39-1'], lacuna=LAC_),
 au('mucina', 'Goblet cells release <b>mucin</b>, a heavily {{c1::O-glycosylated}} glycoprotein, by regulated secretion',
    'R-detalhe', A_, 'exemplo: célula caliciforme', 53, "lâmina 53 (exemplo)",
    extra='The many sugars make mucus viscous.', itens=['L53'], lacuna=LAC_),
 au('exocrina-endocrina', '<b>Exocrine</b> glands keep a duct and secrete onto a surface, whereas {{c1::endocrine}} glands lose the duct and secrete into the blood',
    'A-aula', A_, 'exócrina × endócrina', 54, "lâmina 54",
    extra='Both develop from an epithelium that grows into the connective tissue.', itens=['L54'], lacuna=LAC_),
 ak('merocrina', 1523305502070, 'A-aula', A_, 'merócrina por exocitose', 55, "modos de secreção (lâmina 55)", itens=['L55']),
 ak('apocrina', 1523305618441, 'A-aula', A_, 'apócrina', 55, "modos de secreção (lâmina 55)", itens=['L55']),
 ak('holocrina', 1523305712126, 'A-aula', A_, 'holócrina', 55, "modos de secreção (lâmina 55)", itens=['L55']),
 au("mpt-exemplos-2", ORG("<b>Post-translational modifications</b> by where they act:<br><br>- plasma-membrane proteins, sugar chain on <b>asparagine</b>: {{c1::N-glycans}}<br>- nuclear and cytoplasmic proteins, sugar chain on <b>serine or threonine</b>: {{c1::O-glycans}}<br>- <b>nuclear processes</b>, set by combined marks on DNA-packaging proteins: {{c1::histone code}}"), "R-detalhe", A_, "mpt-exemplos-2", 6, "falta apontada pelo revisor único", extra="The histone code is a pattern of marks, such as acetylation and methylation, read together.<br>In the cytosol and nucleus the O-linked sugar is a single residue, unlike the Golgi chains.", itens=['L6'], lacuna=LAC_, organizador=True),
 sh(1794533835210, 'verde', A_, 'definição de sequência-sinal', 12, "nota NEBLI viva (14 Compartimentos I) que diz a lâmina 12", itens=['L12']),
 au("degradacao-vias", ORG("<b>Protein degradation</b> routes:<br><br>- tagged with ubiquitin and fed into a barrel-shaped complex: {{c1::proteasome}}<br>- digested by acid hydrolases inside an organelle: {{c1::lysosome}}"), "A-aula", A_, "degradacao-vias", 32, "falta apontada pelo revisor único", extra="The first route needs ubiquitin tagging and ATP.<br>Both clear proteins that fail quality control, which is constant because some proteins misfold up to 80% of the time.", itens=['L32'], lacuna=LAC_, organizador=True),
 au("chaperonas-molde", "<b>Chaperones</b> help proteins fold but do not serve as a {{c1::template}}: the final shape is set by the amino acid sequence", "A-aula", A_, "chaperonas-molde", 19, "falta apontada pelo revisor único", extra="They only prevent wrong contacts and aggregation, then release the protein once it is folded.", itens=['F13-4'], lacuna=LAC_),
 au("enovelamento-compartimentos", "<b>Protein folding</b> does not happen unaided: chaperones assist it in the ER and in the {{c1::mitochondria}}", "A-aula", A_, "enovelamento-compartimentos", 17, "falta apontada pelo revisor único", extra="Both compartments receive chains that cross membranes unfolded.<br>A misfolded protein is not secreted.", itens=['F13-2', 'F39-1'], lacuna=LAC_),
 au("pdi-oxidante", "Disulfide bonds form in the <b>ER</b> lumen but not in the cytosol, because the ER is an {{c1::oxidizing}} environment", "A-aula", A_, "pdi-oxidante", 23, "falta apontada pelo revisor único", extra="The cytosol is reducing and would undo the bonds.<br>Glycosylating enzymes also face the ER lumen, so proteins are not glycosylated in the cytosol.", itens=['F42-1', 'F1-2'], lacuna=LAC_),
 au("golgi-rede-trans", "The {{c1::trans}} <b>Golgi network</b> sulfates tyrosines and carbohydrates and sorts proteins to the lysosome, the plasma membrane or secretory vesicles", "A-aula", A_, "golgi-rede-trans", 38, "falta apontada pelo revisor único", extra="Sulfation gives a strong negative charge, and sugar tags such as mannose-6-phosphate decide the destination.", itens=['L38'], lacuna=LAC_),
 au("zimogenios", "<b>Digestive proteases</b> such as trypsin are made as inactive precursors called {{c1::zymogens}}, so they do not digest the cell that makes them", "R-detalhe", A_, "zimogenios", 45, "falta apontada pelo revisor único", extra="Cleavage in the intestinal lumen activates them.<br>Proteolytic cleavage is irreversible.", itens=['F1-7'], lacuna=LAC_),
]
# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05/07/09, 13/11): achados de auditoria-completude.json; seções AnKing do tema lidas inteiras (First Aid Chaperone, Cell trafficking, Rough ER; Bootcamp Cell Trafficking) antes de autoral.
RPE_ = "revisão pós-entrega: " + LAC_ + ". Seções AnKing de 13/11 (First Aid Chaperone protein, Cell trafficking, Rough/Smooth ER; Bootcamp Cell Trafficking) lidas inteiras: nenhum card diz esta relação."
CARDS += [
 au('rpe-clivagem', 'Activating a protein by <b>proteolytic cleavage</b> of its precursor, as with insulin, is an {{c1::irreversible}} modification', 'A-aula', A_, 'clivagem é irreversível', 44, "lâminas 44-45; apostila (F1-7); P1 2024 Q8", extra='A cut peptide cannot be put back, unlike a phosphate group, which a phosphatase removes.<br>So cleavage works as a one-way step in activation, as in the POMC hormones.', itens=['L44', 'F1-7'], lacuna=RPE_),
 au('rpe-chaperona-ciclo', 'A <b>chaperone</b> binds the exposed {{c1::hydrophobic}} patches of a chain that is still folding, which keeps chains from sticking together', 'A-aula', A_, 'como a chaperona age', 18, "lâminas 18-19; P1 2024 Q4 e Q18; roteiro Q6; resumo de veterano P1", extra='It then hydrolyzes ATP and lets go, giving the chain another chance to fold.<br>Hydrophobic regions are normally buried in the folded protein, so exposed ones make chains stick.', itens=['L18', 'L19'], lacuna=RPE_),
 au('rpe-dissulfeto-porque', 'Proteins to be secreted or placed on the <b>cell surface</b> gain disulfide bonds in the ER, because outside the cell they face {{c1::degrading enzymes}} and pH changes', 'A-aula', A_, 'por que a proteína secretada ganha pontes dissulfeto', 22, "lâminas 22-23; Alberts p. 514; resumo de veterano P2 p48", extra='Insulin chains A and B are held together this way.<br>Cytosolic proteins stay inside the cell and do not face this stress.', itens=['L22', 'F42-1'], lacuna=RPE_),
 au('rpe-sitio-lumen', 'The active site of <b>oligosaccharyl transferase</b>, which adds the N-linked sugar block, faces the {{c1::ER lumen}}', 'A-aula', A_, 'por que o citosol não glicosila', 27, "lâmina 27; Alberts p. 515; resumo de veterano P2 p48", extra='So only the parts of a protein that lie inside the lumen are glycosylated, never cytosolic proteins.<br>The enzyme sits beside the translocator and acts as each asparagine enters the lumen.', itens=['L27'], lacuna=RPE_),
 au('rpe-calnexina-ciclo', ORG('<b>Quality-control cycle</b> of N-glycoproteins in the ER:<br><br>- one glucose left, the protein is <b>held</b> by: {{c1::calnexin}}<br>- last glucose cut off, a <b>folded</b> protein: {{c1::leaves the ER}}<br>- still <b>unfolded</b>, the sugar tag is restored by: {{c1::glucosyl transferase}}'), 'A-aula', A_, 'ciclo da calnexina em etapas', 30, "lâminas 29-30; apostila (F1-4)", extra='The glucose works as a marker: with one glucose the protein stays in the check, without it the protein is released.<br>The transferase recognizes unfolded proteins, so the cycle repeats until the protein folds.', itens=['L29', 'L30', 'F1-4', 'F24-1'], lacuna=RPE_, organizador=True),
 au('rpe-upr-etapas', ORG('<b>Response to ER stress</b>, step by step:<br><br>- <b>sensors</b> in the ER membrane detect an excess of: {{c1::misfolded proteins}}<br>- <b>one arm</b> slows protein entry by blocking: {{c1::translation}}<br>- the <b>other arms</b> turn on genes for more: {{c1::chaperones}}'), 'A-aula', A_, 'UPR em etapas', 34, "lâminas 33-34; Alberts p. 516-517", extra='The three sensors are IRE1, PERK and ATF6, and PERK is the arm that slows translation.<br>The response also expands the ER. If stress persists, the cell dies by apoptosis.', itens=['L33', 'L34'], lacuna=RPE_, organizador=True),
 au('rpe-saida-controle', 'The exit from the <b>ER</b> is a quality-control gate: misfolded or unassembled proteins are held there by resident {{c1::chaperones}}', 'A-aula', A_, 'saída do RE como controle de qualidade', 36, "Alberts p. 516; resumo de veterano P2 p48", extra='An antibody stays in the ER until all four chains have joined.<br>This keeps defective proteins from reaching the Golgi, the cell surface or the outside.', itens=['LV1'], lacuna=RPE_),
 au('rpe-acucar-funcoes', ORG('<b>Oligosaccharides</b> on a protein:<br><br>- shield it from digestion by: {{c1::proteases}}<br>- show whether it has folded: {{c1::quality control}}<br>- let other cells bind it: {{c1::recognition}}'), 'A-aula', A_, 'o que o açúcar faz na proteína', 42, "lâmina 42; Alberts p. 515; resumo de veterano P2 p48", extra='Sugars also help sort proteins into the right vesicles.<br>On the cell surface they form the glycocalyx.', itens=['L42', 'F42-1'], lacuna=RPE_, organizador=True),
 au('rpe-bacteria-glicosila', '<b>Bacteria</b> lack the {{c1::ER and Golgi}} where sugars are added to proteins, so a recombinant human glycoprotein needs a eukaryotic host such as yeast', 'A-aula', A_, 'bactéria não glicosila', 42, "q-0308 item d (glicoproteína recombinante); lâmina 42", extra='A human protein without sugars, such as growth hormone, can still be made in bacteria.<br>Yeast has an ER and a Golgi and glycosylates proteins, though with different sugar chains.', itens=['L42'], lacuna=RPE_),
 au('rpe-secrecao-rer', 'A protein for <b>regulated secretion</b> is translated on ribosomes of the {{c1::rough ER}}, and the secretory vesicle only stores and carries it', 'A-aula', A_, 'onde se faz a proteína de secreção regulada', 48, "lâminas 48-50; P1 2024 Q4; P2 turma 113", extra='The chain enters the ER as it is made, passes through the Golgi and is packed into granules that wait for a signal.', itens=['L48', 'F13-1', 'F1-9'], lacuna=RPE_),
 au('rpe-exocrinas', ORG('<b>Exocrine secretion</b> by what happens to the cell:<br><br>- <b>stays intact</b>, product leaves by exocytosis: {{c1::merocrine}}<br>- <b>apical part</b> pinched off with the product: {{c1::apocrine}}<br>- <b>whole cell</b> breaks down and is replaced: {{c1::holocrine}}'), 'A-aula', A_, 'modos exócrinos pelo critério', 55, "lâmina 55", extra='In holocrine secretion the cell itself becomes the product, so the gland must keep renewing its cells, as sebaceous glands do.', itens=['L55'], lacuna=RPE_, organizador=True),
 sh(1794533834660, 'azul', A_, 'três vias de transporte de proteínas', 36, "nota NEBLI viva (Biologia Celular 14): as três vias (lâmina 35, dona a aula 14) e a saída do RE em vesículas da lâmina 36; P1 2024 Q4", itens=['L36']),
 sh(1794534365286, 'azul', A_, 'mRNA de receptor traduzido no RE rugoso', 48, "nota NEBLI viva (Biologia Celular 16): resolve a q-0339", itens=['L48']),
]

CORRECOES = {"estrutura-funcao": ["When a <b>protein</b> folds, amino acids <b>far apart</b> in the sequence come together and form the {{c1::tertiary}} level of structure", "Amino acids close in the sequence form α helices and β sheets instead.<br>Far-apart residues meeting each other build the binding site, so a misfolded protein cannot work.<br>Many proteins also need processing, such as glycosylation, before they work."], "sinal-posicao": ["<b>Sorting signals</b> are not always N-terminal: the <b>SKL</b> signal of peroxisomal proteins sits at the {{c1::C-terminus}}", "SKL stands for serine-lysine-leucine.<br>Signals can also sit inside the chain, as the nuclear localization signal does.<br>The ER signal peptide is N-terminal, while KDEL, which returns ER residents, is C-terminal."], "mpt-re": ["<div data-nebli-organizacao=\"true\"><b>Post-translational</b> changes in the ER, needed before most proteins work:<br><br>- reaching the right <b>3D shape</b>, helped by chaperones: {{c1::folding}}<br>- covalent links between <b>cysteines</b>: {{c1::disulfide bonds}}<br>- <b>sugar chains</b> that mark the protein: {{c1::glycosylation}}</div>", "Post-translational means after translation.<br>The ER lumen is oxidizing, so cysteines can form disulfide bonds there.<br>Glycosylation begins in the ER and continues in the Golgi."], "chaperonas": ["<div data-nebli-organizacao=\"true\"><b>Chaperones</b> (heat shock proteins, Hsp) by when they act:<br><br>- binds exposed hydrophobic stretches of the growing chain: {{c1::Hsp70}}<br>- closed barrel that folds the finished protein inside: {{c1::Hsp60}}</div>", "Hsp70 keeps hydrophobic patches from sticking while the chain is made, and Hsp60 gives it a protected chamber to fold in.<br>Both spend ATP at each cycle.<br><br><img src=\"bc18-s20.png\" style=\"width:100%;max-width:700px;height:auto\">"], "pdi": ["In the oxidizing <b>ER</b> lumen, an enzyme forms and reshuffles the covalent bonds between cysteines until the most stable fold is reached: {{c1::PDI}}", "PDI is protein disulfide isomerase.<br>The bonds lock the fold, so secreted proteins rely on them.<br><br><img src=\"bc18-s23.png\" style=\"width:100%;max-width:700px;height:auto\">"], "upr": ["When misfolded proteins pile up in the <b>ER</b>, the unfolded protein response (UPR) makes more {{c1::chaperones}} and reduces how many proteins enter the ER", "This pile-up is ER stress, and the response raises the folding capacity of the ER.<br>If it fails, the cell can undergo apoptosis.<br><br><img src=\"bc18-s34.png\" style=\"width:100%;max-width:700px;height:auto\">"], "kdel": ["<div data-nebli-organizacao=\"true\"><b>ER retention signals</b> that return escaped residents from the Golgi in COPI vesicles:<br><br>- <b>soluble</b> ER proteins: {{c1::KDEL}}<br>- <b>transmembrane</b> ER proteins: {{c1::KKXX}}</div>", "KDEL is Lys-Asp-Glu-Leu at the C-terminus and is recognized by a receptor in the Golgi.<br>KKXX is two lysines and any two amino acids, facing the cytosol, and binds the COPI coat directly.<br><br><img src=\"bc18-s37.png\" style=\"width:100%;max-width:700px;height:auto\">"], "golgi-cisternas": ["<div data-nebli-organizacao=\"true\"><b>Golgi stack</b> by modification:<br><br>- adds galactose and sialic acid: {{c1::trans}}<br>- phosphorylates oligosaccharides of lysosomal proteins: {{c1::cis}}<br>- removes mannose and adds N-acetylglucosamine: {{c1::medial}}</div>", "Cis receives from the ER and trans sends on.<br>Glycosidases trim sugars first and glycosyl transferases build them up last, as cargo crosses the stack.<br><br><img src=\"bc18-s38.png\" style=\"width:100%;max-width:700px;height:auto\">"], "o-glicosilacao": ["<div data-nebli-organizacao=\"true\"><b>Glycosylation</b> by how sugars are added:<br><br>- preformed block on asparagine, in the ER: {{c1::N-linked}}<br>- one sugar at a time on serine or threonine, in the Golgi: {{c1::O-linked}}</div>", "Mucins of mucus and proteoglycan core proteins are heavily O-glycosylated."], "glicosilacao-funcao": ["Sugars added to proteins in the <b>Golgi</b> change their structure, function and stability, and act as {{c1::recognition}} tags between cells", "Glycosylation adds sugars, so it is more than a tag for return to the ER.<br>Exposed sugars also shield the cell surface from chemical and mechanical damage."], "pomc": ["Different cleavage sites of one precursor, <b>pro-opiomelanocortin (POMC)</b>, give ACTH in the anterior pituitary and {{c1::MSH}} in the intermediate lobe", "Each cell type has its own proteases.<br>ACTH is adrenocorticotropic hormone and MSH is melanocyte-stimulating hormone.<br>Cleavage is irreversible."], "insulina": ["<div data-nebli-organizacao=\"true\"><b>Insulin processing</b> by compartment:<br><br>- signal peptide removed, giving proinsulin: {{c1::ER}}<br>- C-peptide removed, giving insulin of 51 amino acids: {{c1::Golgi}}</div>", "Preproinsulin has 110 amino acids and is made at the rough ER.<br>Mature insulin is chains A and B joined by disulfide bonds, built with chaperones and protein disulfide isomerase.<br><br><img src=\"bc18-s45.png\" style=\"width:100%;max-width:700px;height:auto\">"], "exocrina-endocrina": ["<div data-nebli-organizacao=\"true\"><b>Glands</b> by where they secrete:<br><br>- keep the duct, secrete onto a surface: {{c1::exocrine}}<br>- lose the duct, secrete into the blood: {{c1::endocrine}}</div>", "Both develop from an epithelium that grows into the connective tissue."], "enovelamento-cotraducional": ["<b>Protein folding</b> can begin {{c1::co-translationally}}, while the chain is still coming out of the ribosome", "Chaperones bind the emerging chain during translation.<br>They cover the exposed hydrophobic patches, so the chain does not stick to others before it folds."], "n-glicosilacao": ["In <b>N-linked glycosylation</b>, oligosaccharyl transferase moves a preformed 14-sugar block from the lipid {{c1::dolichol}} onto asparagine", "Most proteins made in the ER are glycosylated, its main biosynthetic job.<br>The enzyme sits beside the translocator, so the block is added as the chain enters the ER.<br>The block has N-acetylglucosamine, mannose and glucose.<br><br><img src=\"bc18-s28.png\" style=\"width:100%;max-width:700px;height:auto\">"], "calnexina": ["In the <b>ER</b>, <b>calnexin</b> holds glycoproteins that carry a single {{c1::glucose}}, so this sugar marks proteins that have not finished folding", "Once a glucosidase trims that glucose, a folded protein leaves.<br>If it is still unfolded, a glucosyl transferase adds the glucose back and calnexin holds it again.<br>Soluble calreticulin works the same way.<br><br><img src=\"bc18-s30.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True
ESCOPO_ = {"objetivo": "modificações pós-traducionais no RE e no Golgi, controle de qualidade do enovelamento e secreção",
          "centrais": [["modificações", "mpt-re", "estrutura-funcao", "chaperonas", "calnexina", "erad", "kdel", "o-glicosilacao", "insulina", "regulada-ca"]],
          "exemplos": ["mucina", "sh-1792240365568"],
          "outras_aulas": ["estrutura de proteínas (Bioquímica 08)", "tradução (Biologia Molecular 36)", "SRP e vesículas (16, associadas)", "agregação e amiloide (Bioquímica 09)"]}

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
DUPLICACAO = {"rpe-exocrinas": "ganho: o critério que compara os três modos (lâmina 55), não cada definição AnKing", "rpe-calnexina-ciclo": "ganho: as etapas do ciclo, não só a calnexina", "rpe-saida-controle": "ganho: a saída do RE como controle, não o mecanismo da chaperona"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = ESCOPO_
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
