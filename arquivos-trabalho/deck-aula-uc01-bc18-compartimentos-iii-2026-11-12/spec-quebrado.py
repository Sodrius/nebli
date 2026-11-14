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
 au('mpt-re', ORG('<b>Post-translational</b> changes in the ER, needed before most proteins work:<br><br>- reaching the right <b>3D shape</b>, helped by chaperones: {{c1::folding}}<br>- covalent links between <b>cysteines</b>: {{c1::disulfide bonds}}<br>- <b>sugar chains</b> that mark the protein: {{c1::glycosylation}}'), "R-detalhe", A_, "mpt-exemplos-2", 6, "falta apontada pelo revisor único", extra="Post-translational means after translation.<br>The ER lumen is oxidizing, so cysteines can form disulfide bonds there.<br>Glycosylation begins in the ER and continues in the Golgi.", itens=['L6'], lacuna=LAC_, organizador=True),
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

CORRECOES = {"estrutura-funcao": ["When a <b>protein</b> folds, amino acids far apart in the sequence come together to form its {{c1::binding site}}", "So the 3D arrangement defines function, and a misfolded protein cannot work.<br>Many proteins also need processing, such as glycosylation, before they work."], "sinal-posicao": ["<b>Sorting signals</b> are not always N-terminal: peroxisomal proteins carry {{c1::SKL}} at the <b>C-terminus</b>", "SKL stands for serine-lysine-leucine.<br>Signals can also sit inside the chain, as the nuclear localization signal does.<br>The ER signal peptide is N-terminal, while KDEL, which returns ER residents, is C-terminal."], "mpt-re": ["<div data-nebli-organizacao=\"true\"><b>Post-translational</b> changes in the ER, needed before most proteins work:<br><br>- reaching the right <b>3D shape</b>, helped by chaperones: {{c1::folding}}<br>- covalent links between <b>cysteines</b>: {{c1::disulfide bonds}}<br>- <b>sugar chains</b> that mark the protein: {{c1::glycosylation}}</div>", "Post-translational means after translation.<br>The ER lumen is oxidizing, so cysteines can form disulfide bonds there.<br>Glycosylation begins in the ER and continues in the Golgi."], "chaperonas": ["<div data-nebli-organizacao=\"true\"><b>Chaperones</b> (heat shock proteins, Hsp) by when they act:<br><br>- binds exposed hydrophobic stretches of the growing chain: {{c1::Hsp70}}<br>- closed barrel that folds the finished protein inside: {{c1::Hsp60}}</div>", "Both spend ATP at each cycle: Hsp70 acts during translation and Hsp60 right after it.<br><br><img src=\"bc18-s20.png\" style=\"width:100%;max-width:700px;height:auto\">"], "pdi": ["In the oxidizing <b>ER</b> lumen, an enzyme forms and reshuffles the covalent bonds between cysteines until the most stable fold is reached: {{c1::PDI}}", "PDI is protein disulfide isomerase.<br>The bonds lock the fold, so secreted proteins rely on them.<br><br><img src=\"bc18-s23.png\" style=\"width:100%;max-width:700px;height:auto\">"], "upr": ["When misfolded proteins pile up in the <b>ER</b>, the unfolded protein response (UPR) makes more {{c1::chaperones}} and reduces how many proteins enter the ER", "This pile-up is ER stress, and the response raises the folding capacity of the ER.<br>If it fails, the cell can undergo apoptosis.<br><br><img src=\"bc18-s34.png\" style=\"width:100%;max-width:700px;height:auto\">"], "kdel": ["<div data-nebli-organizacao=\"true\"><b>ER retention signals</b> that return escaped residents from the Golgi in COPI vesicles:<br><br>- <b>soluble</b> ER proteins: {{c1::KDEL}}<br>- <b>transmembrane</b> ER proteins: {{c1::KKXX}}</div>", "KDEL is Lys-Asp-Glu-Leu at the C-terminus and is recognized by a receptor in the Golgi.<br>KKXX is two lysines and any two amino acids, facing the cytosol, and binds the COPI coat directly.<br><br><img src=\"bc18-s37.png\" style=\"width:100%;max-width:700px;height:auto\">"], "golgi-cisternas": ["<div data-nebli-organizacao=\"true\"><b>Golgi stack</b> by modification:<br><br>- phosphorylates oligosaccharides of lysosomal proteins: {{c1::cis}}<br>- removes mannose and adds N-acetylglucosamine: {{c1::medial}}<br>- adds galactose and sialic acid: {{c1::trans}}</div>", "Cis receives from the ER and trans sends on.<br>Glycosidases and glycosyl transferases build complex oligosaccharides.<br><br><img src=\"bc18-s38.png\" style=\"width:100%;max-width:700px;height:auto\">"], "o-glicosilacao": ["<div data-nebli-organizacao=\"true\"><b>Glycosylation</b> by how sugars are added:<br><br>- preformed block on asparagine, in the ER: {{c1::N-linked}}<br>- one sugar at a time on serine or threonine, in the Golgi: {{c1::O-linked}}</div>", "Mucins of mucus and proteoglycan core proteins are heavily O-glycosylated."], "glicosilacao-funcao": ["Sugars added to proteins in the <b>Golgi</b> change their structure, function and stability, and act as {{c1::recognition}} tags between cells", "Glycosylation adds sugars, so it is more than a tag for return to the ER.<br>Exposed sugars also shield the cell surface from chemical and mechanical damage."], "pomc": ["Different cleavage sites of one precursor, <b>pro-opiomelanocortin (POMC)</b>, give ACTH in the anterior pituitary and {{c1::MSH}} in the intermediate lobe", "Each cell type has its own proteases.<br>ACTH is adrenocorticotropic hormone and MSH is melanocyte-stimulating hormone.<br>Cleavage is irreversible."], "insulina": ["<div data-nebli-organizacao=\"true\"><b>Insulin processing</b> by compartment:<br><br>- signal peptide removed, giving proinsulin: {{c1::ER}}<br>- C-peptide removed, giving insulin of 51 amino acids: {{c1::Golgi}}</div>", "Preproinsulin has 110 amino acids and is made at the rough ER.<br>Mature insulin is chains A and B joined by disulfide bonds, built with chaperones and protein disulfide isomerase.<br><br><img src=\"bc18-s45.png\" style=\"width:100%;max-width:700px;height:auto\">"], "exocrina-endocrina": ["<div data-nebli-organizacao=\"true\"><b>Glands</b> by where they secrete:<br><br>- keep the duct, secrete onto a surface: {{c1::exocrine}}<br>- lose the duct, secrete into the blood: {{c1::endocrine}}</div>", "Both develop from an epithelium that grows into the connective tissue."]}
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
