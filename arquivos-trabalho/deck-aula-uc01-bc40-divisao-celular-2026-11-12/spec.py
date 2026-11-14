# Especificação — Divisão celular (UC01 P3, Biologia Celular; 151 lâminas: Cella 1–73 e Ortis 1–78 como 74–151). Pipeline v20: todo card aponta os itens da lista.json.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"rpe-p53-apoptose": {"Extra": "crédito/formatação da imagem retirados de baixo da figura (MODELOS C5); conteúdo igual"}} | {k: {"Extra": "crédito da imagem retirado de baixo da figura (MODELOS C5); conteúdo igual"} for k in ("cdkn2a", "rb-sequestra-e2f", "p53-repair", "p53-50", "rb-mutada")}
REESCRITA_MOTIVOS["rb-sequestra-e2f"]["Extra"] += "; figura de largura fixa 271 px retirada (ilegível a 390 px), fica a figura larga"
REESCRITA_MOTIVOS["cdkn2a"]["Extra"] += "; primeira figura (altura fixa, 281 px de largura) retirada, fica a segunda"
STRIP_IMG = {"rb-sequestra-e2f": ["8a6a0355c0c1aaeda35022dcd576d8f5.png"], "cdkn2a": ["edd4ce28ec93c49d2939c863f8c6bef0.webp"]}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bc40-20261113a"
SHORT = "u1bc40"
LESSON = "2026-uc01-biologia-celular-40-divisao-celular"
DECK = "NEBLI::UC01::P3::Biologia Celular::40 Divisão celular"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 13/11/2026"
_FIGS = [16, 18, 19, 22, 28, 39, 46, 47, 52, 58, 60, 66, 67, 69, 80, 88, 97, 113, 131, 149]
MEDIA = {f"bc40-s{n}.png": f"img/bc40-s{n}.png" for n in _FIGS}
IMG = lambda n: f'<img src="bc40-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Significado + palavra (13/11/2026) em AnKing, acervos externos e NEBLI vivo, 39 consultas (busca/semantica.jsonl: fases, massa × número, cromátides, BrdU, citometria, "
         "ciclina-Cdk, tabela de ciclinas, Wee1/Cdc25, CAK, CKIs, ubiquitina, SCF, APC/C, separase, coesina, condensina, Rb/E2F, ponto de restrição, pré-RC, p53/p21, MDM2, p14ARF, HPV, "
         "p16, Ki-67, citocinese, fases da mitose, SAC, mitógenos, G0, aneuploidia, centrossomo, laminas, MPF, fuso) e palavra-chave no Anki (MDM2, Ki-67, p21, Wee1, securin, cohesin, "
         "separase, kinetochore, G0, restriction point, mitogen, p27, CDKN2A, E2F, labile). Notas NEBLI vivas da Patologia 75 e 65 (UC03), Microbiologia 58, Biologia Celular 10, 14 e 38 e Biologia Molecular 21. ")
EXCLUIDOS = [
 (1468101734699, "fase S = síntese: já instalada como nota NEBLI 1794534575459 (Biologia Molecular 21), associada; os 46/92 do verso viram card próprio da prova"),
 (1468101648191, "fase mais curta = M: o autoral duracao-ciclo cobra a mesma ideia com o número da lâmina (1 h de 24 h)"),
 (1468101754043, "M não é intérfase: o inverso do card de intérfase já incluído"),
 (1468101760456, "transcrição na intérfase: não dado na aula"),
 (1496160519741, "Cdks 'constitutively inactive': redação ambígua (são constitutivamente presentes); o autoral ciclina-cofator diz a relação"),
 (1496160478532, "ciclina-Cdk passam pelos checkpoints: genérico, coberto por ciclina-cofator e pelo organizador de checkpoints"),
 (1496160223578, "fator de crescimento × mitógeno: coberto pelo organizador sinais-extracelulares, que traz também o fator de sobrevivência da aula"),
 (1496162102649, "fatores de crescimento aumentam ciclinas: coberto pelo card entrada-g1 (mitógenos ativam G1-Cdk)"),
 (1496161812272, "p53 inibe CDK4: repete o caminho p53 → p21 do autoral p53-p21"),
 (1554010294771, "entrar em G0 se não precisa dividir (MCAT): coberto pelo autoral g0 e pela nota NEBLI 1794475417583"),
 (1468101697168, "células permanentes: coberto pela nota NEBLI 1794475417583 (lábeis, estáveis, permanentes)"),
 (1468101717082, "células estáveis: idem"),
 (1517602052000, "Li-Fraumeni: não está nas lâminas (só na apostila)"),
 (1518966791812, "palbociclibe: farmacologia, fora do básico (UC19)"),
 (1481335477349, "ciclina D1 no linfoma do manto: clínica fora da aula"),
 (1468101742045, "intérfase = G1, S, G2: lacuna de 4 termos; coberto pelo organizador fases"),
 (1469212018293, "cromátides unidas no centrômero: o autoral coesina-condensina diz o que as une (coesina), como a aula ensina"),
 (1554045079353, "quatro fases da mitose (MCAT): o organizador fases-mitose traz as cinco fases da aula, com a prometáfase"),
 (1554045790496, "prófase (MCAT, várias lacunas): coberta pelo organizador fases-mitose"), (1554046067695, "metáfase (MCAT): idem"),
 (1554046170273, "anáfase (MCAT): idem"), (1554046202726, "telófase (MCAT, lacuna de 3 eventos): idem"),
 (1554010329182, "checkpoint G1/S decide dividir (MCAT): coberto pelo organizador checkpoints"), (1554010453996, "checkpoint G2 confere replicação (MCAT): idem"),
 (1554045242999, "intérfase = G1, S, G2 (MCAT): repete o AnKing 1468101742045 incluído"), (1554010061006, "G1 sintetiza organelas (MCAT): coberto pelo organizador fases"),
 (1554048098955, "não disjunção em mitose e meiose (MCAT): a aula fala de aneuploidia por anáfase deficiente, card aneuploidia"),
]
FORA_DO_RECORTE = []
A_ = "A-bc40"
LAC_ = ("busquei em AnKing, acervos externos e notas NEBLI vivas por significado e palavra (39 consultas de ciclo, Cdks, checkpoints, Rb/E2F, pré-RC, coesina, APC/C, separase, "
        "p53/MDM2, mitose, citocinese e sinais extracelulares, mais palavra-chave no Anki); nenhum card cobra esta relação do item como a aula ensina")

CARDS = [
 # ── B1 crescimento, proliferação e fases (Cella 2–10, Ortis 4–13)
 au('massa-numero', 'Cell {{c1::growth}} increases the <b>mass</b> of a cell, whereas cell {{c1::proliferation}} increases the <b>number</b> of cells',
    'V-pilar', A_, 'crescimento × proliferação', 2, "lâminas 2 e 4 da Cella, apostila",
    extra='They can uncouple: a hepatocyte may grow without dividing, and an early embryo divides without growing.<br>For an organ to grow, its cells must both grow and divide.', itens=['L2', 'L4', 'F3-1', 'L146', 'L147'], lacuna=LAC_),
 au('tres-tarefas', 'To <b>divide</b>, a cell must duplicate its contents, {{c1::segregate}} them equally between the two daughters, and coordinate both steps',
    'A-aula', A_, 'duplicar, repartir, coordenar', 78, "lâminas 4–5 da Ortis",
    extra='Every cell arises from a cell, as Virchow put it in 1858.<br>Coordination is the job of the cell-cycle control system.', itens=['L77', 'L78'], lacuna=LAC_),
 sh(1794533839132, 'azul', A_, 'cromatina condensa em cromossomos na mitose', 3, "nota NEBLI viva (14 Compartimentos I) que diz a lâmina 3", itens=['L3']),
 au('homeostase', 'In adult <b>homeostasis</b>, cell division is balanced by cell {{c1::death}}',
    'A-aula', A_, 'quando as células se dividem', 6, "lâminas 5–6 da Cella",
    extra='Cells divide in the embryo and, in the adult, to replace cells, close wounds and in disease.<br>Cancer is division without this counterweight.', itens=['L5', 'L6'], lacuna=LAC_),
 au('ciclo-embrionario', 'Early <b>embryonic cell cycles</b> alternate only DNA synthesis and mitosis, without gap phases, so each division makes {{c1::smaller}} cells',
    'R-detalhe', A_, 'ciclo embrionário × somático', 8, "lâmina 8 da Cella e lâmina 12 da Ortis",
    extra='The frog egg cleaves without growing because the mass of the embryo is fixed.<br>The somatic cycle has G1, S, G2 and M.', itens=['L8', 'L85'], lacuna=LAC_),
 au('fases', ORG('<b>Cell cycle</b> phases by what happens:<br><br>- cell grows and decides whether to divide: {{c1::G1 phase}}<br>- DNA is replicated: {{c1::S phase}}<br>- cell checks the copy and prepares for mitosis: {{c1::G2 phase}}<br>- nucleus and cytoplasm divide: {{c1::M phase}}<br>- cell has left the cycle: {{c1::G0}}'),
    'V-pilar', A_, 'fases do ciclo', 10, "lâminas 9–10 da Cella e 10 da Ortis",
    extra='S is for synthesis and G for gap.<br>G1, S and G2 together are interphase, and G0 is reached from G1.', itens=['L9', 'L10', 'L83'], organizador=True, lacuna=LAC_),
 au('duracao-ciclo', 'In a cultured mammalian cell the cycle lasts about 24 h, of which <b>mitosis</b> takes only about {{c1::1 hour}}',
    'A-aula', A_, 'duração do ciclo', 84, "lâminas 11 e 13 da Ortis",
    extra='Cycle length varies: frog embryo 30 min, yeast 1.5 to 3 h, intestinal epithelium about 12 h, fibroblast about 20 h, hepatocyte about 1 year.', itens=['L84', 'L86', 'L79'], lacuna=LAC_),
 au('cromatides-46-92', 'A human cell has 46 <b>chromatids</b> in G1 and {{c1::92}} in metaphase, still grouped in 46 chromosomes',
    'V-prova', A_, 'cromátides em G1 × metáfase', 3, "P3 Biocel (q-0294) e lâmina 3 da Cella",
    extra='S phase copies each chromosome into two sister chromatids.<br>They separate only in anaphase, when each becomes a chromosome.', itens=['Q0294', 'L3', 'L80'], lacuna=LAC_),
 # ── B2 como se estuda (Cella 12–19, Ortis 14–16 e 77)
 au('mutantes-cdc', 'Each yeast <b>cdc mutant</b> arrests at {{c1::one specific phase}} of the cycle, which revealed the genes of its control system',
    'R-detalhe', A_, 'mutantes cdc', 13, "lâminas 12–13 da Cella e apostila",
    extra='cdc means cell-division cycle.<br>cdc28 turned out to be Cdk1, and cdc25 mutants stop at entry into mitosis.<br>Hartwell, Hunt and Nurse won the Nobel Prize in 2001.', itens=['L12', 'L13', 'F3-2'], lacuna=LAC_),
 au('mpf', 'Cytoplasm from an M-phase cell injected into a frog <b>oocyte</b> drives it into M phase, revealing the {{c1::maturation-promoting factor}}',
    'A-aula', A_, 'experimento do MPF', 88, "lâminas 14–16 da Ortis e 14 da Cella",
    extra='Maturation-promoting factor (MPF) is M-Cdk, activated cyclically and so conserved that human Cdk works in yeast.<br>Frog egg extracts even run mitotic cycles without cells.<br><br>' + IMG(88), itens=['L87', 'L88', 'L89', 'L14'], lacuna=LAC_),
 au('brdu', 'Cells in <b>S phase</b> incorporate {{c1::BrdU}}, a thymidine analog later detected with an antibody',
    'A-aula', A_, 'BrdU marca a fase S', 16, "lâminas 15–16 da Cella",
    extra='BrdU is bromodeoxyuridine.<br>Injected 2 to 3 h before collecting the tissue, it marks the cells that were replicating DNA.<br><br>' + IMG(16), itens=['L15', 'L16'], lacuna=LAC_),
 au('citometria', ORG('<b>DNA content histogram</b> (propidium iodide) by peak:<br><br>- left peak, 2n: {{c1::G1 phase}}<br>- between the peaks: {{c1::S phase}}<br>- right peak, 4n: {{c1::G2 or mitosis}}'),
    'V-pilar', A_, 'citometria de fluxo', 18, "lâminas 17–19 da Cella, 77 da Ortis e P3 Biocel (q-0295)",
    extra='DNA dyes such as DAPI, Hoechst and propidium iodide glow in proportion to DNA content.<br>G2 and M share one peak because both have 4n.<br><br>' + IMG(18), itens=['L17', 'L18', 'L19', 'L150', 'Q0295', 'F58-1'], organizador=True, lacuna=LAC_),
 au('ki67', 'The nuclear protein <b>Ki-67</b> marks cells in every active phase of the cycle but is absent in {{c1::G0}}',
    'V-prova', A_, 'Ki-67', 18, "P3 Biocel (q-0298)",
    extra='So it measures proliferation better than the mitotic index, which only sees the short M phase.<br>More Ki-67-positive cells after a drug means the drug did not stop proliferation.', itens=['Q0298'], lacuna=LAC_),
 # ── B5 tudo-ou-nada e checkpoints (Cella 20–22, Ortis 27, 30, 33, 43)
 au('tudo-ou-nada', '<b>Cell-cycle transitions</b> are {{c1::all-or-none}}, so each step is completed, and {{c1::irreversible}}, so the cycle runs one way',
    'A-aula', A_, 'tudo-ou-nada e irreversível', 20, "lâmina 20 da Cella e resumo manuscrito",
    extra='No cell ends with half of its DNA replicated or half of its chromosomes segregated.', itens=['L20', 'F45-2'], lacuna=LAC_),
 au('checkpoints', ORG('<b>Cell-cycle checkpoints</b> by what each one checks:<br><br>- cell size, mitogens, nutrients and intact DNA before replication: {{c1::G1 checkpoint}}<br>- complete replication and repaired DNA before mitosis: {{c1::G2 checkpoint}}<br>- every chromosome attached to the spindle before anaphase: {{c1::spindle checkpoint}}'),
    'V-pilar', A_, 'checkpoints', 22, "lâmina 22 da Cella, 27, 30, 33 e 43 da Ortis, resumos",
    extra='They sit at the G1/S and G2/M transitions and between metaphase and anaphase.<br>A failed check keeps the relevant Cdk inactive and the cycle waits.<br><br>' + IMG(22), itens=['L21', 'L22', 'L100', 'L103', 'L106', 'L115', 'L116', 'F57-1', 'F45-1'], organizador=True, lacuna=LAC_),
 sh(1794420135379, 'azul', A_, 'o que cada checkpoint confere', 22, "nota NEBLI viva (UC03 Patologia 75)", itens=['L22', 'L100']),
 au('checkpoint-via', 'A <b>checkpoint</b> is not a physical gate but a {{c1::signaling pathway}} that keeps the relevant Cdk inactive until the problem is solved',
    'A-aula', A_, 'checkpoint é via de sinalização', 22, "lâmina 22 da Cella e apostila",
    extra='Sensors detect broken DNA, stalled forks or a free kinetochore and switch on Cdk inhibitors.', itens=['L22'], lacuna=LAC_),
 # ── B3 motor ciclina-Cdk (Cella 23–33, Ortis 17–26)
 au('reguladores', ORG('<b>Cell-cycle regulators</b> by role:<br><br>- kinase that drives each phase: {{c1::Cdk}}<br>- partner whose level rises and falls: {{c1::cyclin}}<br>- kinase that adds the activating phosphate: {{c1::CAK}}<br>- proteins that block the complex: {{c1::CKIs}}<br>- ubiquitin ligases that destroy regulators: {{c1::APC and SCF}}'),
    'V-pilar', A_, 'principais reguladores', 23, "lâminas 23 e 30 da Cella, resumo manuscrito",
    extra='Cdk is cyclin-dependent kinase, CAK is Cdk-activating kinase and CKI is Cdk inhibitor.<br>APC (also APC/C) is the anaphase-promoting complex and SCF is Skp1-Cullin-F-box.', itens=['L23', 'L30', 'F45-1'], organizador=True, lacuna=LAC_),
 au('ciclina-cofator', 'In the <b>cyclin-Cdk complex</b> the catalytic subunit is the {{c1::Cdk}}, while the cyclin activates it and picks its targets',
    'A-aula', A_, 'ciclina ativa, Cdk catalisa', 90, "lâminas 17–18 da Ortis, apostila, livro e resumo",
    extra='Cyclins have no enzymatic activity of their own.<br>The same Cdk bound to a different cyclin phosphorylates different proteins.', itens=['L90', 'L91', 'F3-3', 'LV1', 'F57-2'], lacuna=LAC_),
 au('ciclinas-oscilam', 'Cdk levels stay constant through the cycle, but each Cdk works only while its <b>cyclin</b> is present, because cyclins are made and then destroyed after {{c1::ubiquitination}}',
    'A-aula', A_, 'acúmulo e destruição das ciclinas', 97, "lâminas 19 e 23–25 da Ortis, 29 e 32 da Cella",
    extra='The cyclins rise and fall in successive waves, like a timer, each wave switching on the next phase.<br><br>' + IMG(97), itens=['L92', 'L96', 'L97', 'L98', 'L29', 'L32'], lacuna=LAC_),
 au('tabela-ciclinas', ORG('<b>Cyclin</b> of each Cdk complex:<br><br>- G1-Cdk (Cdk4 or Cdk6): {{c1::D-type cyclins}}<br>- G1/S-Cdk (Cdk2): {{c1::E-type cyclins}}<br>- S-Cdk (Cdk2): {{c1::A-type cyclins}}<br>- M-Cdk (Cdk1): {{c1::B-type cyclins}}'),
    'V-pilar', A_, 'tabela ciclina-Cdk', 28, "lâmina 28 da Cella, 26 da Ortis, P3 Biocel (q-0297)",
    extra='So G1-Cdk is cyclin D with Cdk4/6, G1/S-Cdk cyclin E with Cdk2, S-Cdk cyclin A with Cdk2 and M-Cdk cyclin B with Cdk1.<br>Cdk1 was first called Cdc2, and mammals have three D cyclins.<br><br>' + IMG(28), itens=['L28', 'L99', 'Q0297'], organizador=True, lacuna=LAC_),
 au('ciclina-g1', 'Unlike the other cyclins, the <b>G1 cyclin</b> does not oscillate: it builds up as the cell {{c1::grows}} and is degraded only when the cell enters G0',
    'R-detalhe', A_, 'ciclina G1 não oscila', 33, "lâmina 33 da Cella",
    extra='So the amount of G1 cyclin tracks cell growth and helps decide when to divide.', itens=['L33'], lacuna=LAC_),
 # ── B4 controle fino da Cdk (Cella 25–31, Ortis 20–22, 28)
 au('fosforilacao-cdk', ORG('<b>Cdk phosphorylation</b> by enzyme:<br><br>- adds the activating phosphate: {{c1::CAK}}<br>- adds the inhibitory phosphate: {{c1::Wee1}}<br>- removes the inhibitory phosphate: {{c1::Cdc25}}'),
    'V-pilar', A_, 'CAK, Wee1 e Cdc25', 26, "lâminas 25–26 da Cella, 20–22 da Ortis, apostila",
    extra='A Cdk works only with its cyclin, the activating phosphate and no inhibitory phosphate.<br>CAK is Cdk-activating kinase.<br><br>' + IMG(52), itens=['L25', 'L26', 'L93', 'L94', 'L95', 'F2-1'], organizador=True, lacuna=LAC_),
 au('cki-familias', ORG('<b>Cdk inhibitors</b> (CKIs) by family:<br><br>- p15, p16, p18 and p19, which block Cdk4 and Cdk6: {{c1::INK4}}<br>- p21, p27 and p57, which block assembled cyclin-Cdk complexes: {{c1::Cip/Kip}}'),
    'A-aula', A_, 'famílias de CKI', 27, "lâmina 27 da Cella",
    extra='p21 is the one switched on by p53 after DNA damage.<br>p27 is high in G0 and early G1.', itens=['L27'], organizador=True, lacuna=LAC_),
 au('p27', 'The <b>Cdk inhibitor</b> {{c1::p27}} binds G1/S-Cdk and keeps it inactive in early G1, until it is destroyed when mitogens arrive',
    'A-aula', A_, 'p27 inibe G1/S-Cdk', 101, "lâmina 28 da Ortis e apostila",
    extra='The ubiquitin ligase SCF tags p27 for the proteasome.', itens=['L101', 'F3-4'], lacuna=LAC_),
 sh(1792240995317, 'azul', A_, 'proteassomo degrada proteínas com ubiquitina', 31, "nota NEBLI viva (18 Compartimentos III)", itens=['L31']),
 au('ups-e3', 'In the <b>ubiquitin-proteasome system</b>, the {{c1::E3}} ubiquitin ligase chooses which protein is tagged',
    'A-aula', A_, 'E3 escolhe o substrato', 31, "lâmina 31 da Cella",
    extra='E1 activates ubiquitin using ATP and E2 conjugates it.<br>Deubiquitinating enzymes (DUBs) can remove the tag.', itens=['L31'], lacuna=LAC_),
 au('scf-apc', 'Two <b>ubiquitin ligases</b> drive the cycle: {{c1::SCF}} destroys Cdk inhibitors such as p27 at the G1-to-S transition, and the {{c1::anaphase-promoting complex}} destroys securin and the mitotic cyclin',
    'V-pilar', A_, 'SCF × APC/C', 40, "lâmina 40 da Cella e apostila",
    extra='APC/C bound to Cdh1 keeps early G1 free of mitotic cyclins.<br>Destroying a cyclin, unlike dephosphorylation, cannot be undone, which keeps the cycle one way.', itens=['F3-4', 'L40', 'L23'], lacuna=LAC_),
 # ── B6 G1 e ponto de restrição (Cella 34–40, Ortis 31–34)
 au('entrada-g1', 'In early <b>G1</b>, S-Cdk and M-Cdk are kept off by Cdk inhibitors and repressed cyclin genes, until {{c1::mitogens}} switch on G1-Cdk',
    'A-aula', A_, 'entrada em G1', 35, "lâminas 34–35 da Cella e 70 da Ortis",
    extra='Nutrients are also needed.<br>Mitogens act mainly by releasing these intracellular brakes on the passage from G1 to S.', itens=['L34', 'L35', 'L143', 'L144'], lacuna=LAC_),
 ak('rb-sequestra-e2f', 1496162213476, 'V-pilar', A_, 'Rb hipofosforilada segura E2F', 36, "Rb e E2F (lâminas 36 da Cella, 34 e 71 da Ortis)", itens=['L36', 'L107', 'L144']),
 sh(1794420134830, 'azul', A_, 'ciclina-Cdk hiperfosforila Rb', 36, "nota NEBLI viva (UC03 Patologia 75)", itens=['L36', 'L107']),
 sh(1794420135127, 'verde', A_, 'Rb fosforilada solta E2F', 37, "nota NEBLI viva (UC03 Patologia 75)", itens=['L37', 'L107', 'L144']),
 au('e2f-feedback', '<b>E2F</b> released from Rb turns on the cyclin of G1/S-Cdk, which phosphorylates more Rb, a {{c1::positive feedback}} that makes the activation of S-Cdk all-or-none',
    'A-aula', A_, 'feedback positivo de E2F', 39, "lâminas 37–39 da Cella",
    extra='E2F also turns on the S cyclin and replication enzymes.<br><br>' + IMG(39), itens=['L37', 'L38', 'L39'], lacuna=LAC_),
 au('restricao', 'After the {{c1::restriction point}} in late <b>G1</b>, the cell completes the cycle even if mitogens are withdrawn',
    'V-pilar', A_, 'ponto de restrição', 40, "lâmina 40 da Cella, 31–32 e 67 da Ortis, apostila",
    extra='Beyond it G1/S-Cdk inhibits APC/C, so cyclins accumulate, and SCF destroys Cdk inhibitors, freeing the Cdks.<br>Before it, a cell without mitogens can still withdraw into G0.', itens=['L40', 'F2-4', 'L104', 'L105', 'L140'], lacuna=LAC_),
 sh(1794420135631, 'azul', A_, 'checkpoint G1 por p53 e Rb', 40, "nota NEBLI viva (UC03 Patologia 75)", itens=['L40', 'L104']),
 # ── B7 fase S: replicar uma vez (Cella 41–48, Ortis 35–41)
 sh(1794534575459, 'azul', A_, 'replicação na fase S', 42, "nota NEBLI viva (Biologia Molecular 21)", itens=['L42', 'L109']),
 au('pre-rc-g1', '<b>Pre-replicative complexes</b> assemble on origins only in {{c1::G1}}, when Cdk activity is low, so each origin fires once per cycle',
    'V-pilar', A_, 'licenciamento só em G1', 46, "lâminas 42–46 da Cella, 35–36 da Ortis, livro",
    extra='At each origin the origin recognition complex (ORC) recruits Cdc6 to form the complex.<br>S-Cdk then fires the licensed origins, and high Cdk activity blocks new licensing until the next G1.<br><br>' + IMG(46), itens=['L42', 'L43', 'L44', 'L45', 'L46', 'L108', 'L109', 'LV2'], lacuna=LAC_),
 au('cdc6-degradado', 'S-Cdk starts replication and phosphorylates <b>Cdc6</b>, which is then {{c1::degraded}}, so no new pre-replicative complex can form',
    'A-aula', A_, 'S-Cdk e Cdc6', 111, "lâminas 37–39 da Ortis e resumo",
    extra='Cdc6 rises in G1 and binds the origin recognition complex.<br>This is how replication happens only once.', itens=['L110', 'L111', 'L112', 'F57-3'], lacuna=LAC_),
 au('re-replicacao', 'Copying DNA with errors causes mutations, whereas replicating part of the genome <b>twice</b> in one cycle causes gene {{c1::amplification}}',
    'R-detalhe', A_, 'consequência de replicar duas vezes', 42, "lâminas 42 e 47 da Cella",
    extra='Origins that fire twice leave extra copies of that stretch of DNA.<br>A defective pre-replicative complex leaves broken, abnormal chromosomes, as in the right panel.<br><br><img src="bc40-s47.png" style="width:100%;max-width:700px;height:auto">' + IMG(47), itens=['L42', 'L47'], lacuna=LAC_),
 au('coesina-condensina', ORG('<b>Protein rings</b> on chromosomes by job:<br><br>- hold the two sister chromatids together from S phase until anaphase: {{c1::cohesins}}<br>- compact each chromatid at the start of mitosis: {{c1::condensins}}'),
    'V-pilar', A_, 'coesina × condensina', 113, "lâminas 40 e 47–50 da Ortis e resumo",
    extra='Cohesins encircle both chromatids, condensins each one alone.<br>M-Cdk phosphorylates the condensins to load them on DNA.<br><br>' + IMG(113), itens=['L113', 'L120', 'L121', 'L122', 'L123', 'F57-4'], organizador=True, lacuna=LAC_),
 au('centrossomo', 'The <b>centrosome</b> is duplicated once per cycle, starting at the G1-to-S transition under {{c1::G1/S-Cdk}} and S-Cdk',
    'R-detalhe', A_, 'duplicação do centrossomo', 114, "lâmina 41 da Ortis",
    extra='In mitosis the two centrosomes move apart and nucleate the spindle.', itens=['L114'], lacuna=LAC_),
 # ── B8 entrada em M (Cella 48–56, Ortis 42–53)
 au('m-cdk-gatilho', 'The mitotic cyclin builds up through G2 while Wee1 keeps <b>M-Cdk</b> off, and then active M-Cdk activates Cdc25 and inhibits Wee1, so M-Cdk switches on {{c1::all at once}}',
    'A-aula', A_, 'M-Cdk dispara de uma vez', 52, "lâminas 48–53 da Cella, 50 da Ortis e resumo",
    extra='The cyclin rises slowly, but the activity jumps like a trigger.<br><br>' + IMG(52), itens=['L48', 'L49', 'L50', 'L51', 'L52', 'L53', 'L123', 'F57-5'], lacuna=LAC_),
 au('g2-dano', '<b>DNA damage</b> or incomplete replication keeps {{c1::Cdc25}} inactive, so M-Cdk stays off and the cell waits in G2',
    'A-aula', A_, 'checkpoint G2/M', 54, "lâmina 54 da Cella, 43 da Ortis e apostila",
    extra='Damage also activates Wee1.<br>Once the DNA is repaired, Cdc25 removes the inhibitory phosphate and mitosis starts.', itens=['L54', 'L116', 'F2-2'], duplicacao_ok="Cdc25 também é resposta no organizador fosforilacao-cdk; aqui o ganho é o checkpoint (o que o dano faz), não a enzima", lacuna=LAC_),
 au('m-cdk-eventos', ORG('<b>Active M-Cdk</b> phosphorylates targets, and:<br><br>- with condensins, the chromosomes {{c1::condense}}<br>- with lamins and pore proteins, the nuclear envelope {{c1::breaks down}}<br>- with microtubule proteins, the {{c1::mitotic spindle}} assembles'),
    'V-pilar', A_, 'eventos disparados pela M-Cdk', 55, "lâminas 55–56 da Cella, 44–53 da Ortis, apostila",
    extra='M-Cdk also blocks new pre-replicative complexes, rearranges actin and finally activates APC/C.', itens=['L55', 'L56', 'L117', 'L118', 'L119', 'L124', 'L125', 'L126'], organizador=True, lacuna=LAC_),
 sh(1794533838133, 'azul', A_, 'laminas fosforiladas na mitose', 125, "nota NEBLI viva (14 Compartimentos I) que diz a lâmina 52 da Ortis", itens=['L125', 'L126']),
 # ── B9 metáfase-anáfase (Cella 57–60, Ortis 54–64)
 sh(1794532776187, 'azul', A_, 'microtúbulos do fuso', 57, "nota NEBLI viva (10 Técnicas e citoesqueleto)", itens=['L57', 'LV3']),
 au('motores-fuso', 'In the <b>mitotic spindle</b>, {{c1::kinesin-5}} on overlapping interpolar microtubules pushes the poles apart, while dynein at the cortex pulls them',
    'R-detalhe', A_, 'motores do fuso', 58, "lâmina 58 da Cella",
    extra='Kinesins 4, 10 and 14 act on the chromosomes and spindle.<br><br>' + IMG(58), itens=['L58'], lacuna=LAC_),
 au('sac', '<b>Anaphase</b> waits until every chromosome is attached to microtubules from {{c1::both poles}}, because the spindle checkpoint keeps the anaphase-promoting complex inactive',
    'V-pilar', A_, 'checkpoint do fuso', 131, "lâmina 59 da Cella e 54–59 da Ortis",
    extra='One unattached kinetochore is enough to delay anaphase.<br><br>' + IMG(131), itens=['L59', 'L127', 'L128', 'L129', 'L130', 'L131', 'L132'], lacuna=LAC_),
 au('securina-separase', 'The anaphase-promoting complex tags <b>securin</b> for destruction, freeing {{c1::separase}}, which cuts the cohesin and lets the sister chromatids separate',
    'V-pilar', A_, 'securina e separase', 60, "lâmina 60 da Cella, 56 da Ortis e apostila",
    extra='APC/C only triggers it: the spindle, already under tension, pulls the chromatids apart.<br><br>' + IMG(60), itens=['L60', 'L129', 'F2-3'], lacuna=LAC_),
 au('apc-ciclina-b', 'The <b>anaphase-promoting complex</b> also destroys the {{c1::mitotic cyclin}}, so M-Cdk falls and the cell exits mitosis',
    'A-aula', A_, 'saída da mitose', 133, "lâminas 60–62 da Ortis e resumo",
    extra='The mitotic cyclin is cyclin B.<br>Without M-Cdk, phosphatases dephosphorylate the lamins, the envelope re-forms and the chromosomes decondense.', itens=['L133', 'L134', 'L135', 'F57-2'], lacuna=LAC_),
 au('apc-prerc', 'Low <b>Cdk activity</b> at the end of mitosis and in early G1 lets the daughter cells assemble new {{c1::pre-replicative complexes}}',
    'A-aula', A_, 'pré-RC nas células filhas', 136, "lâminas 63–64 da Ortis",
    extra='APC/C keeps Cdks low by destroying their cyclins.', itens=['L136', 'L137'], lacuna=LAC_),
 # ── B10 fases da mitose e citocinese (Cella 61–67, Ortis 6–9)
 au('fases-mitose', ORG('<b>Mitosis</b> stages by event:<br><br>- chromosomes condense and the spindle starts to form: {{c1::prophase}}<br>- envelope breaks down and kinetochores capture microtubules: {{c1::prometaphase}}<br>- chromosomes line up at the equator: {{c1::metaphase}}<br>- sister chromatids separate to the poles: {{c1::anaphase}}<br>- envelope re-forms and chromatin decondenses: {{c1::telophase}}'),
    'V-pilar', A_, 'fases da mitose', 80, "lâminas 61–65 da Cella e 6–9 da Ortis",
    extra='Cytokinesis then divides the cytoplasm.<br><br>' + IMG(80), itens=['L61', 'L62', 'L63', 'L64', 'L65', 'L79', 'L80', 'L81', 'L82'], organizador=True, lacuna=LAC_),
 sh(1794532775864, 'azul', A_, 'anáfase A e B', 64, "nota NEBLI viva (10 Técnicas e citoesqueleto)", itens=['L64']),
 sh(1794532778210, 'verde', A_, 'anel contrátil de actina e miosina II', 66, "nota NEBLI viva (10 Técnicas e citoesqueleto) que responde à q-0333", itens=['L66', 'Q0333', 'F14-1', 'LV4']),
 au('anel-posicao', 'The contractile ring of <b>cytokinesis</b> forms where the {{c1::mitotic spindle}} signals, but it contracts by actin and myosin II, not dynein',
    'V-prova', A_, 'microtúbulos posicionam o anel', 66, "P1 composta 2021 Q26 e q-0333",
    extra='Dynein is a microtubule motor and myosin II an actin motor.<br>So microtubules stimulate cytokinesis, while actomyosin does the pinching.<br><br>' + IMG(66), itens=['Q0333', 'F14-1', 'L66'], lacuna=LAC_),
 au('aneuploidia', 'When a faulty <b>anaphase</b> missegregates chromatids, the daughter cells get the wrong number of chromosomes: {{c1::aneuploidy}}',
    'A-aula', A_, 'anáfase deficiente', 67, "lâmina 67 da Cella",
    extra='Aneuploidy is almost universal in tumor cells.<br><br>' + IMG(67), itens=['L67'], lacuna=LAC_),
 # ── B11 p53 e dano (Cella 68–70, Ortis 29)
 au('p53-p21', 'DNA damage stabilizes <b>p53</b>, which turns on the gene for the Cdk inhibitor {{c1::p21}}, halting the cycle in G1 for repair',
    'V-pilar', A_, 'p53 → p21', 102, "lâminas 68–69 da Cella, 29 da Ortis, apostilas",
    extra='If the damage cannot be repaired, p53 leads to permanent arrest or cell death.<br>p53 does not repair DNA itself.<br><br>' + IMG(69), itens=['L68', 'L69', 'L102', 'F2-2', 'F3-6'], lacuna=LAC_),
 ak('p53-repair', 1496161844947, 'A-aula', A_, 'p53 para o ciclo e facilita reparo', 69, "resposta da p53 ao dano (lâmina 69 da Cella)", itens=['L69', 'F3-6']),
 au('mdm2', 'Without DNA damage <b>p53</b> stays low because the ubiquitin ligase {{c1::MDM2}} marks it for the proteasome',
    'V-prova', A_, 'MDM2 degrada p53', 69, "apostila e P3 Biocel (q-0299, q-0303)",
    extra='After damage, ATM or ATR kinases phosphorylate p53, MDM2 lets go and p53 rises within minutes.', itens=['F3-6', 'Q0303', 'Q0299'], lacuna=LAC_),
 ak('cdkn2a', 1517958608575, 'A-aula', A_, 'p16 e p14ARF (CDKN2A)', 27, "p16 inibe Cdk4/6 e p14ARF libera p53 (lâmina 27 da Cella, q-0299, q-0303, q-0301)", itens=['L27', 'Q0299', 'Q0303', 'Q0301']),
 au('p14arf', 'A tumor with normal <b>p53</b> can still ignore DNA damage if it loses {{c1::p14ARF}} or amplifies MDM2, because both leave p53 degraded',
    'V-prova', A_, 'p53 selvagem sem efeito', 70, "P3 Biocel (q-0303, q-0299)",
    extra='p14ARF normally sequesters MDM2.<br>Losing MDM2 or amplifying p14ARF would raise p53 instead.', itens=['Q0303', 'Q0299'], lacuna=LAC_),
 ak('p53-50', 1496162073167, 'R-detalhe', A_, 'p53 perdida em metade dos cânceres', 70, "lâminas 70 da Cella e 29 da Ortis", itens=['L70', 'L102']),
 ak('rb-mutada', 1496162289144, 'R-detalhe', A_, 'Rb mutada deixa E2F sempre livre', 71, "reguladores mestres (lâmina 71 da Cella)", itens=['L71']),
 sh(1792695029189, 'rosa', A_, 'HPV E6 destrói p53', 71, "nota NEBLI viva (UC03 Microbiologia 58)", itens=['Q0301', 'L71']),
 sh(1792695028840, 'rosa', A_, 'HPV E7 destrói Rb', 71, "nota NEBLI viva (UC03 Microbiologia 58)", itens=['Q0301', 'L71']),
 au('hpv-p16', 'In <b>HPV</b>-driven tumors, E7 inactivates Rb, so E2F activity rises and the Cdk inhibitor {{c1::p16}} is overexpressed',
    'V-prova', A_, 'p16 alto no HPV', 71, "P3 Biocel (q-0301)",
    extra='Rb normally represses p16, so losing Rb lifts that brake.<br>E6 destroys p53, so p21 falls.', itens=['Q0301'], lacuna=LAC_),
 # ── B12 G0 e sinais extracelulares (Ortis 65–76)
 au('g0', 'In {{c1::G0}} a cell has dismantled its <b>cycle control system</b>, unlike a cell paused at a checkpoint, whose machinery stays assembled',
    'A-aula', A_, 'G0 × parada em checkpoint', 140, "lâminas 65–67 da Ortis e apostila",
    extra='Neurons leave the cycle for good, while fibroblasts and hepatocytes can return when stimulated.', itens=['L138', 'L139', 'L140', 'F2-5'], duplicacao_ok="G0 também é linha do organizador fases; aqui o ganho é a diferença para a parada em checkpoint", lacuna=LAC_),
 sh(1794475417583, 'azul', A_, 'lábeis, estáveis e permanentes', 141, "nota NEBLI viva (UC03 Patologia 65)", itens=['L140', 'L141']),
 au('sinais-extracelulares', ORG('<b>Extracellular signals</b> by effect:<br><br>- stimulate division by releasing the G1 brakes: {{c1::mitogens}}<br>- stimulate growth, with more protein synthesis and less breakdown: {{c1::growth factors}}<br>- suppress apoptosis: {{c1::survival factors}}'),
    'V-pilar', A_, 'mitógenos, fatores de crescimento e de sobrevivência', 142, "lâminas 69–76 da Ortis",
    extra='Animal cells need such signals to divide, grow and survive.<br>Examples of mitogens are PDGF, FGF and HGF.', itens=['L142', 'L143', 'L145', 'L146', 'L147'], organizador=True, lacuna=LAC_),
 au('pdgf', 'The signal {{c1::PDGF}} acts both as a <b>mitogen</b> and as a growth factor',
    'A-aula', A_, 'PDGF faz os dois', 148, "lâminas 72 e 75 da Ortis",
    extra='PDGF is platelet-derived growth factor.<br>Fibroblast growth factor (FGF) and hepatocyte growth factor (HGF) are also mitogens.', itens=['L145', 'L148'], lacuna=LAC_),
 au('sobrevivencia-neuronios', 'Developing <b>neurons</b> survive only if they receive survival factors from their {{c1::target cells}}, which matches neuron number to targets',
    'A-aula', A_, 'neurônios e fator de sobrevivência', 149, "lâmina 76 da Ortis",
    extra='The neurons that get too little factor die by apoptosis.<br><br>' + IMG(149), itens=['L149'], lacuna=LAC_),
 au('curso-tempo', 'In cells released together from G1, the <b>DNA-content peak</b> moves from 2n toward {{c1::4n}} as they pass through S phase, and goes back to 2n after they divide',
    'A-aula', A_, 'curso temporal do histograma', 19, "lâmina 19 da Cella (falta apontada pelo revisor)",
    extra='Each histogram is a later time point of the same population.<br>S phase raises DNA from 2n to 4n and division halves it again.<br><br>' + IMG(19), itens=['L19'], lacuna=LAC_),
 au('duracao-tabela', ORG('<b>Cell-cycle length</b> by cell type:<br><br>- young frog embryo cell: {{c1::30 min}}<br>- intestinal epithelium: {{c1::about 12 h}}<br>- cultured mammalian fibroblast: {{c1::about 20 h}}<br>- human hepatocyte: {{c1::about 1 year}}'),
    'R-detalhe', A_, 'tabela de duração do ciclo', 86, "lâminas 13 e 68 da Ortis (falta apontada pelo revisor)",
    extra='Yeast cycles take 1.5 to 3 h.<br>The same machinery runs at very different speeds, and neurons do not divide at all.', itens=['L86', 'L141'], organizador=True, lacuna=LAC_),
 au('orc-cdc6', 'In G1 the origin recognition complex binds each replication origin and recruits {{c1::Cdc6}} to form the <b>pre-replicative complex</b>',
    'A-aula', A_, 'ORC e Cdc6', 108, "lâminas 35–36 da Ortis (falta apontada pelo revisor)",
    extra='ORC is the origin recognition complex.<br>With the complex built the origin is licensed, and S-Cdk later fires it.', itens=['L108', 'L109', 'F57-3'], lacuna=LAC_),
 au('golgi-mitose', 'During <b>M phase</b> the stacked cisternae of the {{c1::Golgi apparatus}} break into many small fragments, so each daughter cell inherits an even share',
    'R-detalhe', A_, 'Golgi na mitose', 82, "livro, Conceitos essenciais (falta apontada pelo revisor)",
    extra='Fragments are shared at random, so each daughter inherits enough Golgi to rebuild it.', itens=['LV4'], lacuna=LAC_),
 au('ras-myc', 'Rb and p53 are two of the four <b>master regulators</b> altered in cancer, and the other two are {{c1::Ras}} and {{c1::Myc}}',
    'R-detalhe', A_, 'reguladores mestres', 71, "lâmina 71 da Cella (falta apontada pelo revisor)",
    extra='Mitogen signals run through Ras and Myc to raise cyclin D, so these two push the cycle while Rb and p53 brake it.', itens=['L71'], lacuna=LAC_),
 au('ciclinas-tumor', 'Many <b>tumors</b> overexpress the G1 cyclins, {{c1::D-type and E-type}}, which keeps Rb phosphorylated and E2F free',
    'A-aula', A_, 'ciclinas em excesso no tumor', 72, "P3 Biocel (q-0299, falta apontada pelo revisor)",
    extra='Loss of the Cdk inhibitors p16 or p27, or extra Cdk4 and Cdk6, has the same effect.<br>So a tumor that keeps dividing is checked for p53, MDM2, p16 and cyclins.', itens=['Q0299'], lacuna=LAC_),
]
# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05/07/09, 13/11): achados de auditoria-completude.json; seções AnKing do ciclo celular lidas inteiras (B&B Cell Cycle, First Aid Cell cycle phases, Bootcamp Mitosis/Cell Cycle) antes de autoral.
RPE_ = "revisão pós-entrega: " + LAC_ + ". Seções AnKing de 13/11 (B&B Cell Cycle, First Aid Cell cycle phases/Regulation, Bootcamp Mitosis e Cell Cycle) lidas inteiras: nenhum card diz esta relação."
CARDS += [
 ak('rpe-p53-apoptose', 1496161914384, 'A-aula', A_, 'dano irreparável: p53 induz apoptose', 69, "lâminas 68-69: ramo irreparável do p53", itens=['L68', 'L69']),
 au('rpe-p53-entradas', ORG('What activates <b>p53</b> besides UV and radiation:<br><br>- signals from a mutated growth gene: {{c1::oncogene signaling}}<br>- too little oxygen: {{c1::hypoxia}}<br>- too few DNA building blocks: {{c1::nucleotide shortage}}'), 'A-aula', A_, 'o que ativa o p53', 69, "lâmina 69", extra='Each stress signals that the cell could copy or pass on a damaged genome.<br>p53 gathers these signals and holds the cycle until the problem is solved.', itens=['L69', 'L68'], lacuna=RPE_, organizador=True),
 au('rpe-apc-desliga', 'Late in mitosis, <b>M-Cdk</b> activates APC/C, which destroys securin and the mitotic cyclin, separating the chromatids and shutting M-Cdk off in a {{c1::negative feedback}}', 'A-aula', A_, 'para que a M-Cdk ativa a APC/C', 55, "lâmina 55 (ativação da APC/C: pra quê?)", extra='The cell needs no outside timer, since the kinase that starts mitosis also ends it.<br>Without cyclin B destruction the cell cannot leave mitosis.', itens=['L55'], lacuna=RPE_),
 au('rpe-actina-arredonda', 'Entering mitosis, <b>M-Cdk</b> reorganizes actin so the cell {{c1::rounds up}} and loosens its adhesion, preparing the cortex for division', 'A-aula', A_, 'para que a M-Cdk rearranja a actina', 55, "lâmina 55 (rearranjo da actina: pra quê?); Alberts p. 635-636", extra='A rounded cell gives the spindle room and lets the contractile ring form evenly.', itens=['L55'], lacuna=RPE_),
 au('rpe-quem-faz', ORG('<b>What each regulator drives</b>:<br><br>- starts replication, duplicates centrosomes: {{c1::S-Cdk}}<br>- condenses chromosomes, builds the spindle: {{c1::M-Cdk}}<br>- separates sister chromatids, turns Cdks off: {{c1::APC/C}}'), 'A-aula', A_, 'eventos por regulador', 56, "lâminas 29 e 56", extra='S-Cdk also shuts off the G1/S cyclins, so the earlier step is not repeated.<br>Cdk is cyclin-dependent kinase and APC/C is the anaphase-promoting complex.', itens=['L56', 'L29'], lacuna=RPE_, organizador=True),
 au('rpe-duracao-g1', 'Most of the difference in <b>cycle length</b> between adult cell types comes from the time spent in {{c1::G1}}', 'A-aula', A_, 'por que a duração do ciclo varia', 86, "lâminas 86 e 141; Alberts p. 624", extra='S, G2 and M take similar times in different cells.<br>A hepatocyte, with a cycle of about 1 year, waits in G1 or G0 until mitogens call it back.', itens=['L86', 'L141'], lacuna=RPE_),
 au('rpe-ki67-leitura', '<b>Ki-67</b> is present in every cell outside G0, so a higher fraction of positive nuclei after treatment means proliferation was {{c1::not reduced}}', 'A-aula', A_, 'leitura do Ki-67', 15, "P3 Biocel (q-0298)", extra='The mitotic index would miss this, because M phase lasts only about an hour.', itens=['Q0298'], lacuna=RPE_),
 sh(1794545464862, 'rosa', A_, 'pico sub-G1 = células mortas', 18, "nota NEBLI viva (Biologia Celular 41): resolve a q-0296 com a citometria das lâminas 18-19", itens=['L18', 'L19']),
]

CORRECOES = {"ciclo-embrionario": ["Early <b>embryonic cell cycles</b> have no gap phases and alternate only {{c1::S phase}} and {{c1::M phase}}, so the cells divide without growing", "The frog egg cleaves without growing because the mass of the embryo is fixed, so each division makes smaller cells.<br>The somatic cycle has G1, S, G2 and M."], "fases": ["<div data-nebli-organizacao=\"true\"><b>Cell cycle</b> phases by what happens:<br><br>- cell grows and decides whether to divide: {{c1::G1 phase}}<br>- DNA is replicated: {{c1::S phase}}<br>- cell checks the copy and prepares for mitosis: {{c1::G2 phase}}<br>- nucleus and cytoplasm divide: {{c2::M phase}}<br>- cell has left the cycle: {{c2::G0}}</div>", "S is for synthesis and G for gap.<br>G1, S and G2 together are interphase, and G0 is reached from G1."], "mutantes-cdc": ["Each yeast <b>cdc mutant</b> arrests at one specific phase of the cycle, and the gene mutated in <b>cdc28</b> turned out to encode {{c1::Cdk1}}", "cdc means cell-division cycle.<br>cdc25 mutants stop at entry into mitosis.<br>Hartwell, Hunt and Nurse won the Nobel Prize in 2001."], "citometria": ["<div data-nebli-organizacao=\"true\"><b>DNA content histogram</b> (propidium iodide) by peak:<br><br>- left peak, 2n: {{c1::G1 phase}}<br>- between the peaks: {{c1::S phase}}<br>- right peak, 4n: {{c1::G2 or mitosis}}</div>", "DNA dyes such as DAPI, Hoechst and propidium iodide glow in proportion to DNA content.<br>G2 and M share one peak because both have 4n.<br><br><img src=\"bc40-s18.png\" style=\"width:100%;max-width:700px;height:auto\">"], "checkpoints": ["<div data-nebli-organizacao=\"true\"><b>Cell-cycle checkpoints</b> by what each one checks:<br><br>- cell size, mitogens, nutrients and intact DNA before replication: {{c1::G1 checkpoint}}<br>- complete replication and repaired DNA before mitosis: {{c1::G2 checkpoint}}<br>- every chromosome bound to microtubules from both poles before anaphase: {{c1::spindle checkpoint}}</div>", "They sit at the G1/S and G2/M transitions and between metaphase and anaphase.<br>A failed check keeps the relevant Cdk inactive and the cycle waits.<br><br><img src=\"bc40-s22.png\" style=\"width:100%;max-width:700px;height:auto\">"], "reguladores": ["<div data-nebli-organizacao=\"true\"><b>Cell-cycle regulators</b> by role:<br><br>- kinase that drives each phase: {{c1::Cdk}}<br>- partner whose level rises and falls: {{c1::cyclin}}<br>- kinase that adds the activating phosphate: {{c1::CAK}}<br>- proteins that block the complex: {{c2::CKIs}}</div>", "Cdk is cyclin-dependent kinase, CAK is Cdk-activating kinase and CKI is Cdk inhibitor.<br>Ubiquitin ligases such as SCF and the anaphase-promoting complex destroy cyclins and other regulators."], "ups-e3": ["<div data-nebli-organizacao=\"true\"><b>Ubiquitin tagging</b> by enzyme:<br><br>- activates ubiquitin, using ATP: {{c1::E1}}<br>- conjugates ubiquitin: {{c1::E2}}<br>- ligase that picks the protein to tag: {{c1::E3}}</div>", "The tagged protein is then degraded by the proteasome.<br>Deubiquitinating enzymes (DUBs) can remove the tag."], "m-cdk-gatilho": ["The mitotic cyclin builds up through G2 but <b>M-Cdk</b> stays off, and once active, M-Cdk <u>activates</u> {{c1::Cdc25}} and <u>inhibits</u> {{c2::Wee1}}, a positive feedback that switches it on all at once", "Wee1 puts the inhibitory phosphate on Cdk1 and Cdc25 removes it.<br>The cyclin rises slowly, but the activity jumps like a trigger.<br><br><img src=\"bc40-s52.png\" style=\"width:100%;max-width:700px;height:auto\">"], "m-cdk-eventos": ["<div data-nebli-organizacao=\"true\"><b>Active M-Cdk</b> phosphorylates targets, so that:<br><br>- chromosomes compact, loaded with {{c1::condensins}}<br>- the nuclear envelope breaks down as {{c1::lamins}} and pore proteins are phosphorylated<br>- microtubules reorganize into a bipolar {{c1::spindle}}</div>", "M-Cdk also blocks new pre-replicative complexes, rearranges actin and finally activates APC/C."], "tres-tarefas": ["To <b>divide</b>, a cell must duplicate its contents, distribute them equally between the two daughters, and {{c1::coordinate}} the two steps so they happen in the right order", "Every cell arises from a cell, as Virchow put it in 1858.<br>Coordination is the job of the cell-cycle control system."], "fases-mitose": ["<div data-nebli-organizacao=\"true\"><b>Mitosis</b> stages by event:<br><br>- chromosomes condense and the spindle starts to form: {{c1::prophase}}<br>- envelope breaks down and kinetochores capture microtubules: {{c1::prometaphase}}<br>- chromosomes line up at the equator: {{c1::metaphase}}<br>- sister chromatids separate to the poles: {{c2::anaphase}}<br>- envelope re-forms and chromatin decondenses: {{c2::telophase}}</div>", "Cytokinesis then divides the cytoplasm.<br><br><img src=\"bc40-s80.png\" style=\"width:100%;max-width:700px;height:auto\">"], "ciclina-cofator": ["In a <b>cyclin-Cdk complex</b> only the Cdk is an enzyme, and the cyclin switches it on, so the same Cdk with a different cyclin phosphorylates different {{c1::substrates}}", "The Cdk is the catalytic subunit and the cyclin the regulatory subunit.<br>Cyclins have no enzymatic activity of their own."], "sinais-extracelulares": ["<div data-nebli-organizacao=\"true\"><b>Extracellular signals</b> by effect:<br><br>- stimulate division by releasing the G1 brakes: {{c1::mitogens}}<br>- build more protein and break down less, so the cell enlarges: {{c1::growth factors}}<br>- suppress apoptosis: {{c1::survival factors}}</div>", "Animal cells need such signals to divide, grow and survive.<br>Examples of mitogens are PDGF, FGF and HGF."], "pdgf": ["In animal cells, the signal {{c1::PDGF}} acts both as a <b>mitogen</b> and as a growth factor", "PDGF is platelet-derived growth factor.<br>As a growth factor it also keeps cell size after repeated divisions and takes part in differentiation.<br>FGF and HGF are also mitogens."]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True
FORMATACAO = {"mutantes-cdc": {"extra": "cdc means cell-division cycle, and Cdk is cyclin-dependent kinase.<br>cdc25 mutants stop at entry into mitosis.<br>Hartwell, Hunt and Nurse won the Nobel Prize in 2001."}, "tabela-ciclinas": {"extra": "Cdk is cyclin-dependent kinase: each phase uses its own cyclin to switch it on.<br>Cdk1 was first called Cdc2, and mammals have three D cyclins.<br><br><img src=\"bc40-s28.png\" style=\"width:100%;max-width:700px;height:auto\">"}, "scf-apc": {"extra": "SCF is named for its parts: Skp, Cullin and F-box protein.<br>APC/C bound to Cdh1 keeps early G1 free of mitotic cyclins.<br>Destroying a cyclin, unlike dephosphorylation, cannot be undone, which keeps the cycle one way."}, "duracao-ciclo": {"extra": "Mitosis is brief because most of the cycle is spent in interphase, growing and copying DNA.<br>Cycle length varies widely between cell types."}, "ciclina-cofator": {"extra": "The Cdk is the catalytic subunit and the cyclin the regulatory subunit.<br>Alone, a Cdk is inactive: the cyclin reshapes its active site and helps choose the substrate."}, "centrossomo": {"extra": "Cdk is cyclin-dependent kinase.<br>In mitosis the two centrosomes move apart and nucleate the spindle."}, "tres-tarefas": {"extra": "Every cell arises from a cell, as Virchow put it in 1858.<br>Without this control, a cell could divide before it had copied its DNA.", "text": "To <b>divide</b>, a cell must duplicate its contents and distribute them equally between the two daughters, in an order set by the {{c1::cell-cycle control system}}"}}
for _c in CARDS:
    if _c['key'] in FORMATACAO:
        _c.update(FORMATACAO[_c['key']])
ESCOPO_ = {"objetivo": "ciclo celular e divisão: fases, como se estuda, motor ciclina-Cdk e seus controles, checkpoints, Rb/E2F, replicação única, entrada em M, metáfase-anáfase, mitose e citocinese, p53, sinais extracelulares",
          "centrais": [["ciclo", "massa-numero", "fases", "cromatides-46-92", "citometria", "ki67", "checkpoints", "reguladores", "tabela-ciclinas", "fosforilacao-cdk", "scf-apc", "restricao", "pre-rc-g1", "coesina-condensina", "m-cdk-eventos", "sac", "securina-separase", "fases-mitose", "anel-posicao", "p53-p21", "mdm2", "p14arf", "hpv-p16", "sinais-extracelulares"]],
          "exemplos": ["p53-50", "rb-mutada", "sh-1792695029189", "sh-1792695028840"],
          "outras_aulas": ["morte celular, apoptose e necrose (41; lâminas 79–147 da Ortis)", "replicação do DNA (Biologia Molecular 21, associada)", "fuso e citocinese (10, associadas)", "envelope na mitose (14 e 38, associadas)", "câncer e oncogenes (UC03 Patologia 75, associadas)"]}

for _c in CARDS:  # organizador: conjunto no mesmo índice (gate de indução, v8+)
    if _c.get('organizador'):
        _c['text'] = _re.sub(r'\{\{c\d+::', '{{c1::', _c['text'])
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
DUPLICACAO = {"rpe-duracao-g1": "ganho: por que a duração do ciclo varia entre células (G1/G0), não o pré-RC montado em G1", "rpe-ki67-leitura": "ganho: a leitura da prova (Ki-67 maior depois do tratamento = proliferação não caiu), não o marcador em si", "rpe-quem-faz": "ganho: o que cada regulador faz (lâmina 56), não a sequência de ciclinas"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = ESCOPO_
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# bloco anexado ao spec: tira do Extra de cópias AnKing as linhas clínicas/erradas apontadas na conferência de fim de UC (F-09)
LIMPA_EXTRA = {"p53-50": [["e\\.g\\., in sporadic endometrial carcinoma, <b>Li-Fraumeni syndrome, etc\\.</b>(<br>)*"], "exemplos de doença retirados do verso na conferência de fim de UC (sem clínica na UC01); resto igual"]}
for _c in CARDS:
    if _c["key"] in LIMPA_EXTRA and _c["kind"] == "text":
        _base = _ac("notesInfo", notes=[_c["src"]])[0]["fields"].get("Extra", {}).get("value", "")
        _novo = _base
        for _pad in LIMPA_EXTRA[_c["key"]][0]:
            _novo = _re.sub(_pad, "", _novo, flags=_re.S | _re.I)
        if _novo != _base:
            _novo = _re.sub(r"(?:<br>\s*)*<(?:i|em)[^>]*>(?:(?!</(?:i|em)>).)*?(?:licensed|[Cc]redit)(?:(?!</(?:i|em)>).)*?</(?:i|em)>(?:</span>|</i>)*", "", _novo, flags=_re.S)
            for _f in STRIP_IMG.get(_c["key"], []):
                _novo = _re.sub(r'<img[^>]*src="%s"[^>]*>' % _re.escape(_f), "", _novo)
            _c["extra"] = _novo
            REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = LIMPA_EXTRA[_c["key"]][1]

# formatação final (revisor independente, 14/11)
FMT_FIMUC = {"re-replicacao": [None, "Origins that fire twice leave extra copies of that stretch of DNA.<br>A defective pre-replicative complex leaves broken, abnormal chromosomes, as in the right panel.<br><br><img src=\"bc40-s47.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c["key"] in FMT_FIMUC:
        _t, _x = FMT_FIMUC[_c["key"]]
        if _t: _c["text"] = _t
        if _x: _c["extra"] = _x
