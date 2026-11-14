# Especificação — Morte celular (UC01 P3, Biologia Celular; 90 lâminas da Fernanda Ortis). Pipeline v20: todo card aponta os itens da lista.json.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {k: {"Extra": "crédito da imagem retirado de baixo da figura (MODELOS C5); conteúdo igual"} for k in ("laddering", "t14-18")}
REESCRITA_MOTIVOS["laddering"]["Extra"] += "; figura pequena (178 px a 390 px) retirada"
STRIP_IMG = {"laddering": ["0983cbabea7d322a7456ad7abb392c40.png"]}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bc41-20261113a"
SHORT = "u1bc41"
LESSON = "2026-uc01-biologia-celular-41-morte-celular"
DECK = "NEBLI::UC01::P3::Biologia Celular::41 Morte celular"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 13/11/2026"
_FIGS = [18, 26, 37, 39, 44, 46, 67, 75]
MEDIA = {f"bc41-s{n}.png": f"img/bc41-s{n}.png" for n in _FIGS}
MEDIA["bc41-p3subg1.png"] = "img/bc41-p3subg1.png"
IMG = lambda n: f'<img src="bc41-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Significado + palavra (13/11/2026) em AnKing, acervos externos e NEBLI vivo, 36 consultas (busca/semantica.jsonl: sobrevivência, homeostase, RCD, necrose, apoptose, ATP, "
         "fosfatidilserina, anexina, escada de DNA, caspases, laminas, Fas, FLIP, citocromo c, Bcl-2, Bax/Bak, BH3, tBid, IAP, linfoma, venetoclax, p53, autofagia, mTOR, necroptose, "
         "piroptose, ferroptose, isquemia, DAMPs, dedos, eferocitose, anoikis, senescência, sub-G1, vírus) e palavra-chave no Anki (venetoclax, t(14;18), laddering, anoikis, autosis, "
         "necroptosis, pyroptosis, ferroptosis, efferocytosis, LC3, autophagosome, annexin, propidium iodide, Apaf, apoptosome, FADD, FLIP, Smac, BH3, tBid). Notas NEBLI vivas da "
         "Patologia 09, Imunologia 08, 37 e 45 (UC03), Biologia Celular 03 e 40. ")
EXCLUIDOS = [
 (1487469766823, "necrose nunca é fisiológica: contradiz a lâmina 81 (processos fisiológicos dependem de necrose)"),
 (1487470125519, "apoptose em células isoladas: patologia, não dado na aula"),
 (1487461041752, "atrofia por apoptose: patologia (UC03 Patologia 11)"),
 (1487470130414, "citoplasma eosinofílico: histopatologia, não dado na aula"), (1487470134272, "núcleo basofílico: idem"),
 (1487470156809, "proteases quebram o citoesqueleto: coberto pela nota NEBLI 1792117383346 (caspases ativam proteases e endonucleases)"),
 (1496162832611, "BCL-2 no linfoma folicular e difuso: o AnKing t(14;18) já incluído diz a mesma relação"),
 (1496162849677, "falha de apoptose na hipermutação somática: imunologia, não dado na aula"),
 (1487117308213, "NK e perforina/granzima: imunologia (UC03), a aula só fala de Fas"),
 (1792117372571, "nota NEBLI 'necrose nunca é fisiológica': contradiz a lâmina 81; não associada"),
]
FORA_DO_RECORTE = []
A_ = "A-bc41"
LAC_ = ("busquei em AnKing, acervos externos e notas NEBLI vivas por significado e palavra (36 consultas de morte celular, apoptose, caspases, vias, Bcl-2, IAPs, autofagia, "
        "necroptose, piroptose, ferroptose e detecção, mais palavra-chave no Anki); nenhum card cobra esta relação do item como a aula ensina")

CARDS = [
 # ── B1 sinais de sobrevivência e homeostase (lâminas 4–12)
 sh(1794544529365, 'verde', A_, 'mitógenos, fatores de crescimento e de sobrevivência', 4, "nota NEBLI viva (40 Divisão celular)", itens=['L4', 'L5', 'L6', 'L7']),
 sh(1794544529617, 'azul', A_, 'PDGF faz os dois', 8, "nota NEBLI viva (40 Divisão celular)", itens=['L8']),
 sh(1794544529925, 'azul', A_, 'neurônios e fator de sobrevivência', 9, "nota NEBLI viva (40 Divisão celular)", itens=['L9', 'L55', 'F62-2']),
 sh(1794544516414, 'azul', A_, 'checkpoints do ciclo', 10, "nota NEBLI viva (40 Divisão celular)", itens=['L10']),
 au('morte-padrao', 'Without extracellular <b>survival factors</b>, an animal cell dies by {{c1::apoptosis}} even when nutrients are available',
    'V-pilar', A_, 'morrer é o padrão', 9, "lâminas 4 e 9, apostila e conceitos essenciais",
    extra='So a cell lives only where its neighbors tell it to.<br>This guards against cells surviving out of place.', itens=['F1-1', 'L90', 'L4'], lacuna=LAC_),
 sh(1794544514087, 'azul', A_, 'divisão equilibrada por morte', 11, "nota NEBLI viva (40 Divisão celular)", itens=['L11']),
 sh(1792117387896, 'azul', A_, 'pouca ou muita apoptose', 11, "nota NEBLI viva (UC03 Patologia 09)", itens=['L11']),
 au('morte-funcoes', 'During development and in homeostasis, <b>cell death</b> sculpts organs, controls cell number and removes {{c1::abnormal}} cells',
    'A-aula', A_, 'para que serve a morte celular', 12, "lâminas 12 e 17",
    extra='For example, regulated death removes cells carrying mutations, such as loss of p53, before they proliferate.', itens=['L12', 'L17'], lacuna=LAC_),
 au('inibidoras-tamanho', 'Extracellular {{c1::inhibitory}} proteins also limit <b>cell and tissue size</b>, opposing the signals for growth, division and survival',
    'R-detalhe', A_, 'sinais inibidores', 90, "conceitos essenciais (lâmina 90 e PDF completo)",
    extra='Cancer cells fail to obey these social controls, so they grow, divide and survive more than their neighbors.', itens=['F62-3', 'L90'], lacuna=LAC_),
 # ── B2 tipos de morte (lâminas 14–28)
 au('c-elegans', 'Genes for a built-in <b>cell suicide</b> program were first found in the nematode {{c1::C. elegans}}',
    'R-detalhe', A_, 'descoberta em C. elegans', 14, "lâmina 14",
    extra='Death can follow acute injury or this internally coded program.<br>It was once split into passive necrosis and programmed cell death.', itens=['L14'], lacuna=LAC_),
 au('rcd-pcd', '<b>Cell death</b> set off through specific pathways by stress or physiological signals is {{c1::regulated}} cell death, and the subset that occurs only in physiological settings is {{c1::programmed}} cell death',
    'V-pilar', A_, 'RCD × PCD', 15, "lâminas 15–16 e apostila",
    extra='RCD is regulated cell death and PCD programmed cell death.<br>PCD used to mean apoptosis only, but today it is an umbrella term.', itens=['L15', 'L16', 'L14'], lacuna=LAC_),
 au('acidental', 'Instant, uncontrollable <b>cell death</b> from extreme physical, chemical or mechanical injury is {{c1::accidental}} cell death',
    'A-aula', A_, 'morte acidental', 16, "lâmina 16 e glossário",
    extra='It runs no program, so it cannot be blocked by drugs or genes.', itens=['L16', 'L86'], lacuna=LAC_),
 au('dedos', 'In the developing <b>mouse paw</b>, apoptosis removes the tissue between the digits, an example of {{c1::programmed cell death}}',
    'A-aula', A_, 'apoptose esculpe os dedos', 18, "lâminas 18–20 e livro",
    extra='The green dots in the left panel are dying cells, gone one day later.<br>In the nervous system more than half of the neurons made die soon after.<br><br>' + IMG(18), itens=['L18', 'L19', 'L20', 'LV1'], lacuna=LAC_),
 sh(1792117382745, 'azul', A_, 'apoptose fisiológica × patológica', 19, "nota NEBLI viva (UC03 Patologia 09)", itens=['L19', 'L20']),
 au('tipos-morte', ORG('<b>Programmed cell death</b> types:<br><br>- type 1, caspases dismantle the cell: {{c1::apoptosis}}<br>- type 2, the cell digests itself in vacuoles: {{c1::autophagy}}<br>- type 3, nonlysosomal death with necrotic look: {{c1::regulated necrosis}}'),
    'V-pilar', A_, 'tipos de morte programada', 28, "lâminas 21, 28, 63, 72 e 83, resumo",
    extra='Apoptosis is the most common and the best studied.', itens=['L21', 'L28', 'L63', 'L72', 'L83', 'L29', 'F56-1', 'L73', 'L76', 'L74'], organizador=True, lacuna=LAC_),
 # ── B3 necrose × apoptose (lâminas 22–23)
 sh(1792117387149, 'verde', A_, 'necrose × apoptose (tabela)', 22, "nota NEBLI viva (UC03 Patologia 09)", itens=['L22', 'L23', 'L74']),
 sh(1792117373322, 'azul', A_, 'apoptose depende de ATP', 22, "nota NEBLI viva (UC03 Patologia 09)", itens=['L22']),
 au('necrose-sem-atp', 'Unlike apoptosis, <b>necrosis</b> needs neither gene expression nor {{c1::ATP}}',
    'A-aula', A_, 'necrose independe de ATP', 22, "lâmina 22 e apostila",
    extra='Apoptosis uses ATP and cytoplasmic factors already present in the cell.', itens=['L22'], lacuna=LAC_),
 au('isquemia', 'In <b>ischemia</b>, lack of ATP stops the sodium-potassium pump, so sodium and water enter and the cell {{c1::swells}} and bursts',
    'A-aula', A_, 'necrose por isquemia', 80, "apostila e lâmina 80",
    extra='Neurons and cardiomyocytes, which do not divide, are the classic victims.<br>Cytokines, nitric oxide and reactive oxygen species also cause necrosis.', itens=['F1-3', 'L80'], lacuna=LAC_),
 au('damps', 'Contents leaking from a <b>necrotic</b> cell, such as HMGB1 and ATP, act as {{c1::DAMPs}} that activate macrophages and cause inflammation',
    'A-aula', A_, 'DAMPs da necrose', 23, "lâmina 23 e apostila",
    extra='DAMP means damage-associated molecular pattern.<br>Apoptotic cells keep their contents, so the tissue stays quiet.', itens=['L23', 'F1-2'], lacuna=LAC_),
 # ── B4 detecção (lâminas 24–27, 37)
 au('hoechst-pi', ORG('<b>DNA dyes</b> by which cells they enter:<br><br>- every cell, live or dead: {{c1::Hoechst}}<br>- only cells with a broken membrane: {{c1::propidium iodide}}'),
    'A-aula', A_, 'Hoechst × iodeto de propídio', 24, "lâminas 24–27",
    extra='Hoechst shows apoptotic nuclei as condensed, fragmented chromatin.<br><br>' + IMG(26), itens=['L24', 'L25', 'L26', 'L27'], organizador=True, lacuna=LAC_),
 au('anexina', ORG('<b>Annexin A5</b> and propidium iodide staining:<br><br>- both negative: {{c1::live cell}}<br>- annexin A5 positive only: {{c1::early apoptosis}}<br>- propidium iodide positive only: {{c1::necrosis}}<br>- both positive: {{c1::late apoptosis}}'),
    'V-pilar', A_, 'anexina V e PI', 37, "lâmina 37 e apostila",
    extra='Annexin A5 (annexin V) binds exposed phosphatidylserine.<br>In the body, a late apoptotic cell would already have been eaten.<br><br>' + IMG(37), itens=['L37', 'L27', 'F1-4'], organizador=True, lacuna=LAC_),
 au('sub-g1', 'After DNA damage by <b>doxorubicin</b>, apoptotic cells with fragmented DNA appear as a {{c1::sub-G1}} peak in the DNA-content histogram',
    'V-prova', A_, 'pico sub-G1', 37, "P3 Biocel (q-0296)",
    extra='They hold less DNA than G1 cells, so they fall to the left of the 2n peak.<br><br><img src="bc41-p3subg1.png" style="width:100%;max-width:700px;height:auto">', itens=['Q0296', 'F57-1'], lacuna=LAC_),
 # ── B5 morfologia da apoptose (lâminas 29–38)
 sh(1792117385246, 'verde', A_, 'morfologia da apoptose', 31, "nota NEBLI viva (UC03 Patologia 09)", itens=['L30', 'L31', 'L38']),
 sh(1792117383645, 'azul', A_, 'endonucleases cortam o DNA', 31, "nota NEBLI viva (UC03 Patologia 09)", itens=['L31']),
 ak('laddering', 1487470222716, 'A-aula', A_, 'escada de DNA', 31, "DNA em múltiplos de 180 pb (lâmina 31)", itens=['L31'], extra_add='Nucleosomes protect the DNA they wrap, so endonucleases cut only the linker between them and the fragments run as a ladder on a gel.'),
 sh(1792117385544, 'azul', A_, 'corpos apoptóticos fagocitados', 32, "nota NEBLI viva (UC03 Patologia 09)", itens=['L32', 'L33']),
 sh(1794524865973, 'verde', A_, 'fosfatidilserina exposta', 34, "nota NEBLI viva (03 Membrana plasmática)", itens=['L34']),
 au('fagocitose-silenciosa', 'Engulfing <b>apoptotic bodies</b> makes the macrophage {{c1::suppress}} pro-inflammatory cytokines, so apoptosis causes no inflammation',
    'V-pilar', A_, 'fagocitose sem inflamação', 36, "lâminas 35–36 e apostila",
    extra='The cell is eaten before it leaks, a clean way to die.', itens=['L35', 'L36', 'L33'], lacuna=LAC_),
 sh(1792117373619, 'azul', A_, 'apoptose sem inflamação', 36, "nota NEBLI viva (UC03 Patologia 09)", itens=['L36']),
 # ── B6 caspases (lâminas 39–43, 88)
 au('cascata', '<b>Caspases</b> are made as inactive {{c1::procaspases}} and are activated by cleavage by other caspases, so the cascade amplifies and becomes irreversible',
    'V-pilar', A_, 'cascata de caspases', 39, "lâminas 39–41 e 88, livro",
    extra='One active caspase cleaves many procaspases, so the signal grows explosively.<br>Initiator caspases activate the executioners.<br><br>' + IMG(39), itens=['L39', 'L40', 'L41', 'L88', 'LV2', 'F44-1'], lacuna=LAC_),
 sh(1792117384646, 'verde', A_, 'caspases 9, 8 e 3', 42, "nota NEBLI viva (UC03 Patologia 09)", itens=['L42', 'L43']),
 sh(1792117383346, 'azul', A_, 'caspases ativam proteases e endonucleases', 42, "nota NEBLI viva (UC03 Patologia 09)", itens=['L42', 'F44-1']),
 au('laminas-caspase', 'An <b>executioner caspase</b> cleaves the nuclear {{c1::lamins}}, so the nuclear lamina breaks down irreversibly',
    'A-aula', A_, 'caspase cliva laminas', 42, "lâmina 42, livro e questão V/F",
    extra='At mitosis the lamins are only phosphorylated, which can be undone.<br>In apoptosis they are cut.', itens=['F62-1', 'L42', 'F44-1'], lacuna=LAC_),
 # ── B7 via extrínseca (lâminas 44–45, 60)
 sh(1791625429657, 'azul', A_, 'Fas-L e TNF na via extrínseca', 44, "nota NEBLI viva (UC03 Imunologia 45)", itens=['L44', 'F1-5']),
 au('disc', 'In the extrinsic pathway, Fas bound by Fas ligand recruits the adaptor {{c1::FADD}} and procaspase 8, forming the death-inducing signaling complex (<b>DISC</b>)',
    'V-pilar', A_, 'DISC', 44, "lâmina 44 e apostila",
    extra='Clustered procaspase 8 molecules cut each other and start the cascade.<br>Killer lymphocytes use this route against infected or transformed cells.<br><br>' + IMG(44), itens=['L44', 'L43', 'F1-5'], lacuna=LAC_),
 au('flip', 'The <b>extrinsic pathway</b> is blocked by decoy receptors and by {{c1::FLIP}}, a procaspase-like protein without a protease domain',
    'A-aula', A_, 'receptores armadilha e FLIP', 45, "lâminas 45 e 60, apostila",
    extra='Some tumors use these brakes to escape killer lymphocytes.', itens=['L45', 'L60', 'F1-5'], lacuna=LAC_),
 # ── B8 via intrínseca (lâminas 46–47)
 au('apoptossomo', 'In the <b>intrinsic pathway</b>, cytochrome c released from mitochondria binds {{c1::Apaf1}}, forming the apoptosome that activates caspase 9',
    'V-pilar', A_, 'apoptossomo', 46, "lâminas 46–47 e apostila",
    extra='Apaf1 is apoptotic protease activating factor 1, and it recruits procaspase 9 through its CARD domain.<br>Internal signals such as DNA breaks or lack of oxygen or nutrients start this pathway.<br><br>' + IMG(46), itens=['L46', 'L47'], lacuna=LAC_),
 sh(1792117371171, 'azul', A_, 'citocromo c ativa caspases iniciadoras', 46, "nota NEBLI viva (UC03 Patologia 09)", itens=['L46']),
 au('citc-dois-papeis', 'Inside mitochondria, <b>cytochrome c</b> carries electrons in the respiratory chain, but in the {{c1::cytosol}} it triggers apoptosis',
    'A-aula', A_, 'citocromo c em dois lugares', 46, "apostila",
    extra='Same molecule, two compartments, two fates.', itens=['F1-6'], lacuna=LAC_),
 # ── B9 família Bcl2 (lâminas 48–51)
 au('bcl2-familia', ORG('<b>Bcl2 family</b> proteins by role:<br><br>- block cytochrome c release, such as Bcl-2 and Bcl-xL: {{c1::anti-apoptotic}}<br>- form pores in the outer mitochondrial membrane: {{c1::Bax and Bak}}<br>- sense stress and inhibit Bcl-2: {{c1::BH3-only proteins}}'),
    'V-pilar', A_, 'família Bcl2', 48, "lâmina 48 e livro",
    extra='Bcl2 stands for B-cell lymphoma 2, and the family shares Bcl homology (BH) domains.<br>The balance between pro and anti members decides if the cell dies.', itens=['L48', 'LV3'], organizador=True, lacuna=LAC_),
 sh(1792117384397, 'azul', A_, 'BCL-2 mantém a membrana impermeável', 48, "nota NEBLI viva (UC03 Patologia 09)", itens=['L48', 'L49']),
 au('bax-migra', 'After an apoptotic stimulus, <b>Bax</b> moves from the cytosol to the outer mitochondrial membrane, where it clusters with {{c1::Bak}}',
    'A-aula', A_, 'Bax migra para a mitocôndria', 50, "lâminas 49–50",
    extra='The clusters release cytochrome c.<br>Bax and Bak can also act on the nuclear envelope and ER, releasing calcium.', itens=['L49', 'L50'], lacuna=LAC_),
 au('bh3-only', 'An apoptotic stimulus activates <b>BH3-only</b> proteins, which {{c1::inhibit Bcl-2}} and so free Bax and Bak',
    'A-aula', A_, 'BH3-only liberam Bax/Bak', 51, "lâmina 51 e livro",
    extra='Bad is one of them, and Puma and Bim also belong here.', itens=['L51', 'LV3'], lacuna=LAC_),
 au('venetoclax', 'The drug <b>venetoclax</b> blocks {{c1::BCL-2}} and frees Bax and Bak, so it triggers apoptosis even in tumor cells with mutant p53',
    'V-prova', A_, 'venetoclax', 48, "P3 Biocel (q-0300) e apostila",
    extra='The mitochondrial pathway does not need p53, so it bypasses the usual resistance of p53-mutant leukemias.', itens=['Q0300', 'F1-7'], lacuna=LAC_),
 # ── B10 interação das vias (lâminas 52–54)
 au('tbid', '<b>Caspase 8</b> of the extrinsic pathway cleaves {{c1::Bid}}, and truncated Bid turns on the intrinsic pathway at the mitochondria',
    'V-pilar', A_, 'tBid liga as vias', 53, "lâminas 52–54",
    extra='This amplifies the death signal.', itens=['L52', 'L53', 'L54'], lacuna=LAC_),
 # ── B11 reguladores (lâminas 55–62)
 au('sobrevivencia-mecanismos', ORG('<b>Survival factors</b> block apoptosis by:<br><br>- raising the amount of {{c1::Bcl2}}<br>- inactivating the BH3-only protein {{c1::Bad}}<br>- inactivating the {{c1::anti-IAPs}}'),
    'A-aula', A_, 'como os fatores de sobrevivência agem', 56, "lâminas 56 e 62",
    extra='Bad is inactivated by phosphorylation through Akt.', itens=['L56', 'L62'], organizador=True, lacuna=LAC_),
 au('iap', '<b>IAPs</b> (inhibitors of apoptosis proteins) block active caspases, and the mitochondrial protein {{c1::Smac/Diablo}} neutralizes them',
    'A-aula', A_, 'IAPs e anti-IAPs', 57, "lâmina 57",
    extra='Omi is another anti-IAP released from the mitochondria.', itens=['L57'], lacuna=LAC_),
 au('sensibilidade', 'The combined activity of Bcl2 proteins, IAPs and anti-IAPs sets how <b>sensitive</b> a cell is to apoptosis, and a high {{c1::Bax/Bcl-2}} ratio pushes it toward death',
    'A-aula', A_, 'razão Bax/Bcl-2', 58, "lâminas 58–59",
    extra='IAPs dominate in flies, while Bcl2 proteins dominate in mammals.', itens=['L58', 'L59'], lacuna=LAC_),
 # ── B12 p53 (lâmina 61)
 sh(1794625149527, 'azul', A_, 'p53 induz apoptose', 61, "nota NEBLI viva (Biologia Celular 40): troca da nota da UC03 de frente idêntica (conferência de fim de UC)", itens=['L61', 'L17']),
 sh(1792117386797, 'azul', A_, 'p53 ativa Bax e Bak', 61, "nota NEBLI viva (UC03 Patologia 09)", itens=['L61']),
 sh(1794544527041, 'azul', A_, 'p53 → p21', 61, "nota NEBLI viva (40 Divisão celular)", itens=['L61']),
 # ── B13 autofagia (lâminas 63–71)
 au('autofagossomo', 'In <b>autophagy</b>, a double membrane wraps cell components into an {{c1::autophagosome}}, which fuses with a lysosome to digest them',
    'V-pilar', A_, 'autofagossomo', 64, "lâminas 64 e 67, apostila",
    extra='The digested building blocks return to the cytosol for reuse.<br>The micrograph shows an autophagosome and a forming phagophore.<br><br>' + IMG(67), itens=['L64', 'L67', 'F1-9'], lacuna=LAC_),
 au('lc3', 'Autophagy genes are called Atg, and Atg8, also named {{c1::LC3}}, marks the <b>autophagosome</b> membrane',
    'A-aula', A_, 'Atg e LC3', 65, "lâmina 65 e apostila",
    extra='LC3 is the standard experimental marker of autophagy.', itens=['L65'], lacuna=LAC_),
 au('autofagia-sobrevive', 'In starving cells <b>autophagy</b> mainly helps them {{c1::survive}}, and only past a point of no return does the stressed cell die',
    'V-pilar', A_, 'autofagia protege', 66, "lâminas 66, 69 e 70, apostila",
    extra='Lack of growth factor or nutrients triggers it, and mTOR, which normally holds autophagy back, is turned off.<br>Autophagy is also seen in many dying cells.', itens=['L66', 'L69', 'L70', 'F1-9'], lacuna=LAC_),
 au('autose', '<b>Autophagy</b>-dependent cell death that relies on the sodium-potassium pump is called {{c1::autosis}}',
    'R-detalhe', A_, 'autose', 71, "lâmina 71 e glossário",
    extra='It is a minor form, and most cells full of autophagic vacuoles are trying to survive.', itens=['L71'], lacuna=LAC_),
 # ── B14 necrose regulada (lâminas 72–82)
 au('necroptose', 'When caspase 8 is blocked, RIP1 and RIP3 form the necrosome and activate {{c1::MLKL}}, which opens the plasma membrane in <b>necroptosis</b>',
    'V-pilar', A_, 'necroptose', 75, "lâminas 75 e 77, apostila",
    extra='RIP1 and RIP3 are receptor-interacting protein kinases, and MLKL is mixed lineage kinase domain-like protein.<br>Active caspase 8 normally cuts this pathway off.<br><br>' + IMG(75), itens=['L75', 'L77', 'F1-10'], lacuna=LAC_),
 sh(1792117388247, 'azul', A_, 'necroptose sem caspase 8', 77, "nota NEBLI viva (UC03 Patologia 09)", itens=['L77']),
 au('necrose-armadilha', 'Many <b>pathogens</b> carry {{c1::caspase inhibitors}}, so infected cells switch to regulated necrosis, which alerts the immune system',
    'A-aula', A_, 'necrose contra patógenos', 79, "lâminas 78–79 e apostila",
    extra='In barriers such as the gut mucosa, necrosis removes infected cells and induces local inflammation.<br>Cytomegalovirus is the classic caspase 8 blocker.', itens=['L78', 'L79', 'F1-10'], lacuna=LAC_),
 au('necrose-fisiologica', 'Besides apoptosis, intestinal <b>cell renewal</b>, follicle maturation and the death of primary T cells also rely on {{c1::regulated necrosis}}',
    'R-detalhe', A_, 'necrose fisiológica', 81, "lâmina 81",
    extra='So necrosis is not only pathological.', itens=['L81'], lacuna=LAC_),
 au('vias-necrose', 'In <b>necrosis</b>, excitotoxins, cytokines, ischemia and oxidative stress converge on ATP loss, reactive oxygen species and calcium, until the {{c1::plasma membrane}} is permeabilized',
    'R-detalhe', A_, 'vias da necrose', 82, "lâmina 82",
    extra='Proteases and Bcl-2 family proteins also take part.', itens=['L82'], lacuna=LAC_),
 # ── B15 outras formas (lâminas 83–87)
 au('estresse-respostas', 'Under <b>stress</b> a cell may proliferate, differentiate, enter {{c1::senescence}} or die, and that permanent arrest is not a form of regulated cell death',
    'A-aula', A_, 'respostas ao estresse', 84, "lâminas 84 e 86",
    extra='Senescence is an irreversible loss of the ability to divide.', itens=['L84', 'L86'], lacuna=LAC_),
 au('outras-formas', ORG('<b>Other regulated deaths</b> by mechanism:<br><br>- caspase 1 and gasdermin pores, inflammatory: {{c1::pyroptosis}}<br>- iron-driven lipid peroxidation: {{c1::ferroptosis}}<br>- loss of integrin anchorage, an apoptosis variant: {{c1::anoikis}}'),
    'V-pilar', A_, 'piroptose, ferroptose, anoikis', 85, "lâminas 85–86 e apostila",
    extra='In pyroptosis, caspase 1 also matures interleukin 1β, which leaves through the pores.<br>In ferroptosis the enzyme GPX4 normally removes the lipid peroxides.', itens=['L85', 'L86', 'F1-11', 'F1-12'], organizador=True, lacuna=LAC_),
 sh(1791780343873, 'azul', A_, 'caspase 1 e piroptose', 85, "nota NEBLI viva (UC03 Imunologia 08)", itens=['L85', 'F1-11']),
 sh(1791743349458, 'azul', A_, 'eferocitose', 85, "nota NEBLI viva (UC03 Imunologia 37)", itens=['L85']),
 au('vias-gatilho', ORG('<b>Apoptosis</b> pathways by what starts them:<br><br>- a killer cell ligand binds a death receptor: {{c1::extrinsic}}<br>- internal stress such as DNA breaks or lack of oxygen: {{c1::intrinsic}}'),
    'V-pilar', A_, 'extrínseca × intrínseca', 47, "lâminas 43 e 47 (falta apontada pelo revisor)",
    extra='Extrinsic: the death-inducing signaling complex and caspase 8, from outside.<br>Intrinsic: mitochondria, apoptosome and caspase 9, from inside.<br>Both end with executioner caspases.', itens=['L47', 'L43'], organizador=True, lacuna=LAC_),
 au('flipase-atp', 'Cells that run out of <b>ATP</b>, such as necrotic cells, also expose phosphatidylserine because the {{c1::flippase}} needs ATP to keep it inside',
    'A-aula', A_, 'flipase precisa de ATP', 37, "apostila 2.1 (falta apontada pelo revisor)",
    extra='So annexin A5 alone cannot tell apoptosis from necrosis.<br>Propidium iodide separates them: it enters only when the membrane has broken.', itens=['F1-4'], lacuna=LAC_),
]
# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05/07/09, 13/11): achados de auditoria-completude.json; seções AnKing lidas inteiras (B&B Apoptosis e Necrosis, First Aid Apoptosis, OME, Physeo) antes de autoral; clínica delas fica fora.
RPE_ = "revisão pós-entrega: " + LAC_ + ". Seções AnKing de 13/11 (B&B Apoptosis/Necrosis, First Aid Apoptosis, OME Apoptosis, Physeo Apoptosis) lidas inteiras: nenhum card diz esta relação."
CARDS += [
 ak('rpe-inchaco-reversivel', 1487463887140, 'A-aula', A_, 'inchaço = lesão reversível', 22, "lâminas 22-23: necrose começa por inchaço reversível", itens=['L22', 'L23']),
 ak('rpe-membrana-irreversivel', 1487463907439, 'A-aula', A_, 'dano de membrana = irreversível', 23, "lâminas 22-23: passagem para o inchaço irreversível", itens=['L23']),
 au('rpe-apoptose-tardia', 'In culture nothing removes the <b>apoptotic bodies</b>, so their membrane eventually breaks and the cell, now <u>annexin A5 and propidium iodide positive</u>, is in {{c1::late apoptosis}}', 'A-aula', A_, 'apoptose tardia in vitro', 23, "lâminas 23, 27, 33 e 37", extra='In the body macrophages remove the bodies first, so late apoptosis is mostly seen in a dish.<br>Propidium iodide enters only through a broken membrane.', itens=['L23', 'L33'], lacuna=RPE_),
 au('rpe-apoptose-etapas', ORG('<b>Apoptosis</b>, in order:<br><br>- the cytoskeleton collapses: {{c1::cell shrinks}}<br>- the lamina breaks down and chromatin clumps: {{c1::nuclear fragmentation}}<br>- the cell buds off membrane-wrapped pieces: {{c1::apoptotic bodies}}'), 'A-aula', A_, 'morfologia da apoptose em ordem', 30, "lâminas 30-33; resumo de veterano P2 p54 e P3 p33-34; Alberts p. 640", extra='Shrinkage and blebbing come first, and each body then carries a piece of the broken nucleus.' + '<br><br>' + IMG(26) + '', itens=['L30', 'L31', 'L32', 'L33'], lacuna=RPE_, organizador=True),
 au('rpe-alvos-executoras', ORG('<b>Executioner caspases</b> and what they hit:<br><br>- DNA is broken into fragments: activate {{c1::DNases}}<br>- the cell loses its shape: cleave the {{c1::cytoskeleton}}<br>- the nuclear envelope breaks down: cleave the {{c1::lamins}}'), 'A-aula', A_, 'o que as executoras cortam', 42, "lâmina 42 (painel C); resumo de veterano P2 p55; apostila §2.2", extra='The executioners are caspases 3, 6 and 7, so one active enzyme takes apart structure, nucleus and DNA at once.', itens=['L42', 'F44-1'], lacuna=RPE_, organizador=True),
 au('rpe-ativacao-caspases', '<b>Executioner</b> caspases 3, 6 and 7 are activated by cleavage, but <b>initiator</b> caspases 8 and 9 are activated on a platform by {{c1::dimerization}}', 'A-aula', A_, 'como iniciadoras e executoras se ativam', 43, "lâminas 42-43", extra='Brought close together on the DISC or the apoptosome, the procaspases cut each other, so no upstream caspase is needed.', itens=['L42', 'L43'], lacuna=RPE_),
 au('rpe-p53-cancer', 'Because a cell without <b>p53</b> neither arrests nor dies after DNA damage, its mutations accumulate, and p53 is mutated in about {{c1::half}} of human cancers', 'A-aula', A_, 'p53 em metade dos cânceres', 61, "lâmina 61", extra='p53 is nicknamed the guardian of the genome.<br>It is the most frequently mutated gene in human cancer.', itens=['L61'], lacuna=RPE_),
 au('rpe-piroptose', '<b>Pyroptosis</b>: an inflammasome activates {{c1::caspase 1}}, which matures interleukin 1β and cuts gasdermin into a fragment that perforates the plasma membrane', 'A-aula', A_, 'etapas da piroptose', 85, "lâmina 85; apostila §3.3; glossário da lâmina 86", extra='IL-1β leaves through the pores before the cell bursts, so the death alerts the immune system, unlike silent apoptosis.', itens=['L85', 'F1-11'], lacuna=RPE_),
]

CORRECOES = {"morte-funcoes": ["During development and in homeostasis, <b>cell death</b> sculpts organs, removes abnormal cells and keeps {{c1::cell number}} under control", "Death balances division, so tissue size stays constant: the liver returns to normal size after a growth stimulus.<br>It also removes mutant cells, such as ones that lost p53, before they proliferate."], "dedos": ["In the developing <b>mouse paw</b>, the cells between the digits die by {{c1::apoptosis}}, which sculpts the fingers", "The green dots in the left panel are dying cells, gone one day later.<br>This is a classic example of programmed cell death. In the nervous system more than half of the neurons made die soon after.<br><br><img src=\"bc41-s18.png\" style=\"width:100%;max-width:700px;height:auto\">"], "necrose-sem-atp": ["Unlike apoptosis, passive <b>necrosis</b> needs neither gene expression nor {{c1::ATP}}", "Apoptosis uses ATP and cytoplasmic factors already present in the cell.<br>Regulated necrosis, covered below, is the exception."], "damps": ["Contents leaking from a <b>necrotic</b> cell, such as ATP and mitochondrial DNA, act as {{c1::DAMPs}} that activate macrophages and cause inflammation", "DAMP means damage-associated molecular pattern.<br>Apoptotic cells keep their contents, so the tissue stays quiet."], "hoechst-pi": ["<div data-nebli-organizacao=\"true\"><b>DNA dyes</b> by which cells they enter:<br><br>- every cell, live or dead: {{c1::Hoechst}}<br>- only cells with a broken membrane: {{c1::propidium iodide}}</div>", "Hoechst shows apoptotic nuclei as condensed, fragmented chromatin.<br>In the right panel some nuclei have broken into bright fragments. The left panel has intact round nuclei.<br><br><img src=\"bc41-s26.png\" style=\"width:100%;max-width:700px;height:auto\">"], "tipos-morte": ["<div data-nebli-organizacao=\"true\"><b>Programmed cell death</b> types:<br><br>- type 1, caspases dismantle the cell: {{c1::apoptosis}}<br>- type 2, the cell digests itself in vacuoles: {{c1::autophagy}}<br>- type 3, nonlysosomal death with necrotic look: {{c1::regulated necrosis}}</div>", "Apoptosis is the most common and the best studied.<br>Necrosis, once seen as purely passive, is now known to be regulated too.<br>Autophagy mostly keeps cells alive and only rarely kills them."], "fagocitose-silenciosa": ["Phagocytosis of <b>apoptotic bodies</b> inhibits production of {{c1::pro-inflammatory cytokines}} by the macrophage", "So the cell is eaten before it leaks and the tissue does not become inflamed: a clean way to die."], "laminas-caspase": ["<b>Nuclear lamins</b> are cut by the {{c1::executioner}} caspases in apoptosis, so the nuclear lamina breaks down irreversibly", "At mitosis the lamins are only phosphorylated, which can be undone.<br>In apoptosis they are cut."], "bcl2-familia": ["<div data-nebli-organizacao=\"true\"><b>Bcl2 family</b> proteins by role:<br><br>- anti-apoptotic, block cytochrome c release: {{c1::Bcl-2}} and Bcl-xL<br>- pro-apoptotic, form pores in the outer mitochondrial membrane: {{c1::Bax}} and {{c1::Bak}}<br>- pro-apoptotic, sense stress and inhibit the anti-apoptotic members: {{c1::BH3-only}} proteins</div>", "Bcl2 stands for B-cell lymphoma 2, and the family shares Bcl homology (BH) domains.<br>The balance between pro and anti members decides if the cell dies."], "venetoclax": ["The drug <b>venetoclax</b> blocks {{c1::BCL-2}}, so it triggers apoptosis even in tumor cells with mutant {{c2::p53}}", "BCL-2 holds Bax and Bak in check, and freeing them acts downstream of p53.<br>So p53-mutant leukemias, resistant to DNA-damaging drugs, can still respond."], "bh3-only": ["<div data-nebli-organizacao=\"true\"><b>BH3-only</b> proteins by target:<br><br>- sensitizers (Bad, Noxa) inhibit the {{c1::anti-apoptotic}} Bcl-2 proteins<br>- activators (Puma, Bim, tBid) turn on {{c1::Bax and Bak}}</div>", "tBid is truncated Bid, made by caspase 8.<br>Both routes end in Bax and Bak pores, cytochrome c release and caspase 9.<br>Survival signals switch Bad off through Akt."], "tbid": ["<b>Caspase 8</b> of the extrinsic pathway cleaves the BH3-only protein {{c1::Bid}}, and the cleaved fragment turns on the intrinsic pathway at the mitochondria", "The fragment is called tBid, truncated Bid.<br>It links the two pathways and amplifies the death signal."], "iap": ["<b>IAPs</b> (inhibitors of apoptosis proteins) block active caspases, and the anti-IAPs {{c1::Smac/Diablo}} and {{c1::Omi}}, released from mitochondria, neutralize them", "Cells hold caspases back with IAPs.<br>When mitochondria leak, the brake is lifted."], "autofagossomo": ["In <b>autophagy</b>, a growing double membrane, the {{c1::phagophore}}, wraps cell components and closes into an autophagosome that fuses with a lysosome", "The lysosome digests the cargo, and the building blocks return to the cytosol for reuse.<br>The micrograph shows an autophagosome and a forming phagophore.<br><br><img src=\"bc41-s67.png\" style=\"width:100%;max-width:700px;height:auto\">"], "autofagia-sobrevive": ["<b>Under stress</b> such as lack of nutrients, a cell first turns on {{c1::autophagy}} as a <u>reversible survival response</u>, and only past a point of no return does it die", "Lack of growth factor or nutrients switches off mTOR, which normally holds autophagy back.<br>Digesting its own parts feeds the cell until conditions improve.<br>Past the point of no return it dies, by apoptosis or type 2 death."], "isquemia": ["In <b>ischemia</b>, lack of {{c1::ATP}} stops the sodium-potassium pump, so sodium and water enter and the cell swells and bursts", "Neurons and cardiomyocytes, which do not divide, are the classic victims.<br>Cytokines, nitric oxide and reactive oxygen species also cause necrosis."], "vias-necrose": ["Very different necrotic insults, such as <b>ischemia</b> and oxidative stress, converge on ATP loss, reactive oxygen species and {{c1::calcium}} overload, ending in plasma membrane permeabilization", "Proteases and Bcl-2 family proteins also take part."], "inibidoras-tamanho": ["<b>Extracellular inhibitory signals</b> can limit tissue size: {{c1::myostatin}} restrains the growth and proliferation of muscle precursor cells (myoblasts)", "Without myostatin, mice and some cattle breeds grow muscles several times larger.<br>Cancer cells ignore these social controls, so they grow, divide and survive more than their neighbors."], "bax-migra": ["After an apoptotic stimulus, <b>Bax</b> moves from the {{c1::cytosol}} to the outer mitochondrial membrane, where it clusters with Bak and makes the membrane leaky to cytochrome c", "Bak already sits in the outer membrane. The Bax and Bak clusters cause mitochondrial outer membrane permeabilization (MOMP), the step that defines intrinsic apoptosis.<br>At the ER and nuclear envelope, the same pair releases calcium."], "sub-g1": ["In a flow-cytometry histogram of DNA content, the <b>sub-G1</b> peak, <u>left of the 2n peak</u>, holds {{c1::apoptotic}} cells", "Apoptosis cuts the DNA into small pieces that leak out, so these cells carry less than 2n DNA and stain weakly with propidium iodide.<br><br><img src=\"bc41-p3subg1.png\" style=\"width:100%;max-width:700px;height:auto\">"], "flip": ["<b>FLIP</b> blocks the extrinsic pathway by entering the DISC in place of {{c1::procaspase 8}}, but it has no <u>protease domain</u>, so nothing is cleaved", "DISC is the death-inducing signaling complex.<br>FLIP is FLICE-inhibitory protein, and FLICE is an old name for caspase 8.<br>Decoy receptors, the other brake, bind the ligand but send no signal.<br>Some tumors make extra FLIP to escape killer lymphocytes."], "disc": ["Bound by Fas ligand, <b>Fas</b> uses its <u>death domain</u> to recruit the adaptor {{c1::FADD}} and procaspase 8 into the DISC, where procaspase 8 cleaves itself", "DISC is the death-inducing signaling complex, and FADD is Fas-associated death domain protein.<br>Active caspase 8 then cleaves the executioner caspases.<br>Killer lymphocytes use this route against infected or transformed cells.<br><br><img src=\"bc41-s44.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True
FORMATACAO = {"disc": {"extra": "FADD is Fas-associated death domain protein.<br>Clustered procaspase 8 molecules cut each other and start the cascade.<br>Killer lymphocytes use this route against infected or transformed cells.<br><br><img src=\"bc41-s44.png\" style=\"width:100%;max-width:700px;height:auto\">"}, "flip": {"extra": "FLIP is FLICE-inhibitory protein, and FLICE is an old name for caspase 8.<br>Some tumors use these brakes to escape killer lymphocytes."}, "bcl2-familia": {"text": "<div data-nebli-organizacao=\"true\"><b>Mitochondrial apoptosis regulators</b> by role:<br><br>- anti-apoptotic, block cytochrome c release: {{c1::Bcl-2}}<br>- pro-apoptotic, form pores in the outer mitochondrial membrane: {{c1::Bax}} and {{c1::Bak}}<br>- pro-apoptotic, sense stress and inhibit the anti-apoptotic members: {{c1::BH3-only}} proteins</div>", "extra": "These are the Bcl2 family (B-cell lymphoma 2), which shares Bcl homology (BH) domains, and Bcl-xL is another anti-apoptotic member.<br>The balance between pro and anti members decides if the cell dies."}, "sobrevivencia-mecanismos": {"extra": "Bcl2 is B-cell lymphoma 2, IAPs are inhibitors of apoptosis proteins, and anti-IAPs counter them.<br>Bad is inactivated by phosphorylation through Akt."}, "iap": {"extra": "Smac is second mitochondria-derived activator of caspases.<br>Cells hold caspases back with IAPs.<br>When mitochondria leak, the brake is lifted."}, "sensibilidade": {"text": "The combined activity of Bcl2 proteins, IAPs and anti-IAPs sets how <b>sensitive</b> a cell is to apoptosis, and a high {{c1::Bax}} to Bcl-2 ratio pushes it toward death", "extra": "IAPs are inhibitors of apoptosis proteins, and anti-IAPs counter them.<br>IAPs dominate in flies, while Bcl2 proteins dominate in mammals."}, "lc3": {"extra": "LC3 is microtubule-associated protein 1 light chain 3, the standard experimental marker of autophagy."}, "estresse-respostas": {"text": "Under <b>stress</b> a cell may proliferate, differentiate, die or enter {{c1::senescence}}, which is not a form of regulated cell death"}}
for _c in CARDS:
    if _c['key'] in FORMATACAO:
        _c.update(FORMATACAO[_c['key']])
_central = [c['key'] for c in CARDS if c['kind'] == 'autoral' and c['cod'] in ('V-pilar', 'V-prova')]
ESCOPO_ = {"objetivo": "morte celular regulada: sobrevivência e homeostase, tipos de morte, necrose × apoptose, detecção, morfologia, caspases, vias extrínseca e intrínseca, Bcl2, IAPs, autofagia, necrose regulada e outras formas",
          "centrais": [["morte"] + _central],
          "exemplos": ["venetoclax", "dedos"],
          "outras_aulas": ["sinais extracelulares e checkpoints (40, associadas)", "fosfatidilserina e flipase (03, associada)", "lesão celular e apoptose patológica (UC03 Patologia 09, associadas)", "inflamassoma e piroptose (UC03 Imunologia 08, associada)"]}

for _c in CARDS:  # organizador: conjunto no mesmo índice (gate de indução, v8+)
    if _c.get('organizador'):
        _c['text'] = _re.sub(r'\{\{c\d+::', '{{c1::', _c['text'])
CARDS.append(au('fimuc-decoy', 'A <b>decoy receptor</b> binds the death ligand but lacks a {{c1::death domain}}, so the extrinsic pathway is not triggered', 'A-aula', A_, 'receptor armadilha', 45, "lâmina 45",
    extra='Decoy receptors act outside the cell, before the ligand reaches a working receptor.<br>FLIP acts inside, at the DISC.', itens=['L45'], lacuna=LAC_))
for _c in CARDS:
    if _c['key'] == 'flip': _c['extra'] = 'FLIP is FLICE-inhibitory protein, and FLICE is an old name for caspase 8.<br>It is a brake on the extrinsic pathway, acting inside the cell.'
finalizar(CARDS, HERE, BUSCA)

from nebli.spec_lib import _call as _ac
_srcs = {c["src"]: c for c in CARDS if c["kind"] == "text"}
for _n in _ac("notesInfo", notes=list(_srcs)):
    _t = _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|strong|em)>", "", m.group(2)) + "}}", _t, flags=_re.S)
    if _novo != _t:
        _c = _srcs[_n["noteId"]]
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "formatação tirada de dentro da lacuna para a lacuna ficar curta (gate 7); texto igual"
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"})

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"bax-migra": "ganho: Bax e Bak tornam a membrana externa permeável (o passo), não os dois papéis do citocromo c", "dedos": "apoptosis também responde morte-padrao; aqui o ganho é o exemplo da lâmina 18 (dedos esculpidos), com figura", "isquemia": "ATP também responde necrose-sem-atp; aqui o ganho é o mecanismo da isquemia (bomba de sódio, inchaço, lise)", "laddering": "a resposta apoptosis repete morte-padrao, mas o ganho é a escada de DNA em múltiplos de 180 pb (lâmina 31)"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = ESCOPO_
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
