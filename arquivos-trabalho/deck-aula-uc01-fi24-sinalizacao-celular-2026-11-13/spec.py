# Especificação — Sinalização celular I e II (UC01 P2, Fisiologia de membranas; 55 lâminas). Pipeline v20: todo card aponta os itens da lista.json.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {k: {"Extra": "crédito da imagem retirado de baixo da figura (MODELOS C5); conteúdo igual"} for k in ("galpha-gtpase", "pertussis-ak", "no-gc", "cgmp-pkg", "rtk-dimero", "ser-thr")}
REESCRITA_MOTIVOS.update({"rpe-ras-gtp": {"Extra": "figura de 164 px retirada (ilegível a 390 px, gate 8); texto igual"}, "rpe-autocrina": {"Text": "lacuna longa encurtada para itself (gate 7); sentido igual"}, "rpe-jak": {"Text": "negrito reduzido ao termo discriminante JAK (gate 7); texto igual"}})
STRIP_IMG = {"rpe-ras-gtp": ["55572d790456ccf51c8b487ac945cd41.jpg"]}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-fi24-20261113a"
SHORT = "u1fi24"
LESSON = "2026-uc01-fisiologia-24-sinalizacao-celular"
DECK = "NEBLI::UC01::P2::Fisiologia::24 Sinalização celular"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 13/11/2026"
_FIGS = [5, 14, 17, 24, 36, 54]
MEDIA = {f"fi24-s{n}.png": f"img/fi24-s{n}.png" for n in _FIGS}
IMG = lambda n: f'<img src="fi24-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Significado + palavra (13/11/2026) em AnKing, acervos externos e NEBLI vivo, 38 consultas (busca/semantica.jsonl: comunicação, gap, integrina, classes, ionotrópico, GPCR, GDP/GTP, Gs, CREB, "
         "Gi, Gq, IP3, CaMKII, cólera, pertussis, PDE, RTK, insulina, PI3K, Ras, NO, esteroide, colesterol, cortisol, catecolaminas, adrenérgicos, dopamina, POMC, cálcio, NMDA, "
         "dessensibilização, ubiquitina, muscarínico, serotonina, GABA-B, amplificação, receptor sensorial) e palavra-chave no Anki (cholera, pertussis, nitric oxide, G protein, "
         "second messenger, ligand-gated, tyrosine kinase, JAK, guanylyl cyclase, calmodulin, PKC, arrestin). Notas NEBLI vivas da UC03 Bioquímica 10 e 25, Fisiologia 23 e 02, "
         "Biologia Celular 03 e 40. ")
EXCLUIDOS = [
 (1555122098231, "proteína G heterotrimérica (MCAT, lacuna longa): o autoral gpcr-ciclo e o AnKing da GTPase cobrem"),
 (1461857134573, "GAPs: não dado na aula"), (1461867008556, "JAK-STAT: não está nas lâminas"), (1463875484080, "GH e tirosina quinase não receptora: não dado na aula"),
 (1461864718849, "ANP e guanilil ciclase de membrana: não dado na aula (a aula dá o NO)"), (1461865790194, "ANP: idem"),
 (1510259626416, "cólera e CFTR no intestino: microbiologia; o mecanismo na proteína G é o autoral colera"),
 (1506206343821, "pertussis desabilita Gi (nome da bactéria): o AnKing do AMPc aumentado e o autoral pertussis cobrem"),
 (1506206848992, "pertussis e quimiocinas em linfócitos: imunologia, não dado na aula"),
 (1461866925105, "RTK monomérico que dimeriza: o AnKing do RTK dimérico e a nota NEBLI da insulina cobrem; a lâmina 31 está no autoral rtk-egf"),
 (1555083517363, "ionotrópico é direto (MCAT): coberto pela nota NEBLI 1794534418509"),
]
FORA_DO_RECORTE = []
A_ = "A-fi24"
LAC_ = ("busquei em AnKing, acervos externos e notas NEBLI vivas por significado e palavra (38 consultas de comunicação, receptores, proteína G, AMPc, IP3/DAG, Ca2+, toxinas, "
        "RTK, NO, esteroides, catecolaminas, modulação e dessensibilização, mais palavra-chave no Anki); nenhum card cobra esta relação do item como a aula ensina")

CARDS = [
 # ── B1 comunicação (lâminas 2–6)
 au('comunicacao', '<b>Coordination</b> within one tissue uses local communication, while coordination between organs uses the {{c1::nervous}} and {{c1::endocrine}} systems',
    'A-aula', A_, 'local × a distância', 2, "lâmina 2 e P3 (q-0337)",
    extra='Cells also signal through gap junctions, contact proteins and electrical signals.<br>Signals can come from inside the body, such as hormones, or from outside, such as nutrients.', itens=['L2', 'Q0337'], lacuna=LAC_),
 sh(1791743348682, 'azul', A_, 'parácrina', 4, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L3', 'L4']),
 sh(1791743348861, 'azul', A_, 'endócrina', 4, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L3', 'L4']),
 sh(1794534410309, 'azul', A_, 'junções gap com conexons', 5, "nota NEBLI viva (Fisiologia 23)", itens=['L5']),
 au('gap-fecham', '<b>Gap junctions</b> let ions and small molecules pass in both directions, and they close when intracellular {{c1::Ca2+}} rises',
    'A-aula', A_, 'junções gap', 5, "lâmina 5 e resumo",
    extra='They couple heart muscle cells, smooth muscle of the gut during peristalsis and neurons at electrical synapses.<br><br>' + IMG(5), itens=['L5'], lacuna=LAC_),
 au('integrinas', 'Without signals from <b>integrins</b> bound to the matrix, many cells undergo {{c1::apoptosis}}',
    'A-aula', A_, 'sinal de contato', 6, "lâmina 6",
    extra='Integrins signal through kinases such as FAK and Src to the cytoskeleton and to proliferation.', itens=['L6'], lacuna=LAC_),
 # ── B2 classes de receptores (lâminas 7–9)
 au('familias-receptores', ORG('<b>Receptor families</b> by how they act:<br><br>- the receptor is a pore, milliseconds: {{c1::ion channel}}<br>- it activates a G-protein, seconds: {{c1::G-protein-coupled}}<br>- it is itself an enzyme, minutes: {{c1::enzyme-linked}}<br>- inside the cell, changes transcription, hours: {{c1::intracellular}}'),
    'V-pilar', A_, 'famílias de receptores', 7, "lâminas 7–9, apostila e P3 (q-0337)",
    extra='Water-soluble messengers need membrane receptors, while lipid-soluble ones can reach intracellular receptors.', itens=['L7', 'L8', 'L9', 'F1-1', 'Q0337'], organizador=True, lacuna=LAC_),
 au('conformacao', 'A messenger that binds its <b>receptor</b> changes the receptor\'s {{c1::conformation}}, which starts signal transduction',
    'A-aula', A_, 'transdução começa pela conformação', 8, "lâmina 8",
    extra='A molecular receptor binds its ligand but does not carry it inside the cell.', itens=['L8'], lacuna=LAC_),
 au('receptor-sensorial', 'A <b>sensory receptor</b> is a cell that converts thermal, mechanical or chemical energy into {{c1::electrical}} signals',
    'V-prova', A_, 'receptor sensorial', 8, "prova (q-0378)",
    extra='A molecular receptor is a protein, while a sensory receptor is a whole cell.<br>A molecular receptor releases its ligand when the outside concentration falls.', itens=['Q0378'], lacuna=LAC_),
 sh(1794534418509, 'verde', A_, 'ionotrópico × metabotrópico', 9, "nota NEBLI viva (Fisiologia 23)", itens=['L9', 'Q0252', 'Q0251', 'Q0224']),
 # ── B3 receptores-canal (lâmina 11)
 sh(1794534415156, 'azul', A_, 'AMPA e PEPS', 11, "nota NEBLI viva (Fisiologia 23)", itens=['L11']),
 sh(1794534416075, 'azul', A_, 'PIPS por canais de Cl-', 11, "nota NEBLI viva (Fisiologia 23)", itens=['L11']),
 sh(1794534421185, 'azul', A_, 'GABA-A × GABA-B', 11, "nota NEBLI viva (Fisiologia 23)", itens=['F53-2', 'F51-1', 'L11']),
 sh(1794534416834, 'azul', A_, 'NMDA e Mg2+', 11, "nota NEBLI viva (Fisiologia 23)", itens=['F1-5']),
 sh(1794534418758, 'azul', A_, 'nicotínico × muscarínico', 11, "nota NEBLI viva (Fisiologia 23)", itens=['L11']),
 # ── B4 GPCR e AMPc (lâminas 13–16)
 au('gpcr-ciclo', 'When a ligand binds a <b>G-protein-coupled receptor</b>, the α subunit swaps GDP for {{c1::GTP}} and leaves βγ to activate an enzyme',
    'V-pilar', A_, 'ciclo da proteína G', 14, "lâminas 13–14, apostila, resumos e provas",
    extra='The receptor only catalyzes the nucleotide swap, it phosphorylates nothing.<br>GPCRs cross the membrane seven times and have no kinase activity.<br><br>' + IMG(14), itens=['L13', 'L14', 'F1-2', 'Q0021', 'F42-1'], lacuna=LAC_),
 ak('galpha-gtpase', 1461857079603, 'A-aula', A_, 'α tem GTPase: GDP inativa, GTP ativa', 14, "desligamento da proteína G (lâmina 14, q-0229)", itens=['Q0229', 'L14']),
 au('vias-g', ORG('<b>G-proteins</b> by effect:<br><br>- stimulate adenylyl cyclase, cAMP rises: {{c1::Gs}}<br>- inhibit adenylyl cyclase, cAMP falls: {{c1::Gi}}<br>- activate phospholipase-C, IP3 and DAG: {{c1::Gq}}'),
    'V-pilar', A_, 'Gs, Gi, Gq', 15, "lâminas 15, 17, 20 e 23, P3 (q-0337) e gabarito P2",
    extra='So cAMP is not the only second messenger of G-protein-coupled receptors.<br>An inhibitory G protein can also open K+ channels.', itens=['L15', 'L17', 'Q0337', 'F51-1', 'BL2'], organizador=True, lacuna=LAC_),
 sh(1792240363843, 'verde', A_, 'αs-GTP ativa adenilato ciclase', 15, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L15', 'Q0114', 'Q0066', 'Q0213', 'Q0021']),
 sh(1792240364195, 'verde', A_, 'AMPc ativa PKA', 15, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L15', 'Q0234', 'Q0018']),
 ak('ser-thr', 1461865864883, 'A-aula', A_, 'PKA e PKC fosforilam Ser/Thr', 15, "PKA fosforila alvos (q-0234)", itens=['Q0234']),
 sh(1794534419606, 'azul', A_, 'amplificação', 15, "nota NEBLI viva (Fisiologia 23)", itens=['Q0097']),
 au('camp-permeavel', 'If a membrane-permeant <b>cAMP</b> analog reproduces a hormone\'s effect, the hormone acts through {{c1::PKA}}, not PKC',
    'V-prova', A_, 'AMPc permeável', 15, "provas (q-0018)",
    extra='PKA is protein kinase A, activated by cAMP.<br>PKC is protein kinase C, activated by DAG and Ca2+ from the phospholipase-C route.', itens=['Q0018'], lacuna=LAC_),
 au('creb', 'PKA can enter the nucleus and phosphorylate {{c1::CREB}}, so a cAMP signal also turns on <b>gene transcription</b>',
    'A-aula', A_, 'PKA e CREB', 16, "lâmina 16",
    extra='CREB is cAMP response element-binding protein, a transcription factor.', itens=['L16'], lacuna=LAC_),
 au('colera', '<b>Cholera toxin</b> ADP-ribosylates Gαs and blocks its {{c1::GTPase}}, so adenylyl cyclase stays on and cAMP stays high',
    'V-prova', A_, 'toxina da cólera', 15, "provas (q-0007, q-0041, q-0079, q-0413)",
    extra='Gαs is locked in its GTP-bound active form.<br>In the gut, high cAMP opens Cl- channels and water follows.', itens=['Q0007', 'Q0041', 'Q0079', 'Q0413'], lacuna=LAC_),
 au('pertussis', '<b>Pertussis toxin</b> ADP-ribosylates Gi, which then cannot inhibit adenylyl cyclase, so {{c1::cAMP}} and PKA activity rise',
    'V-pilar', A_, 'toxina pertussis', 15, "provas (q-0023, q-0116, q-0215)",
    extra='Gi stays locked in its inactive GDP form.<br>Cholera toxin raises cAMP the opposite way, by keeping Gs on.', itens=['Q0023', 'Q0116', 'Q0215'], lacuna=LAC_),
 ak('pertussis-ak', 1506206677398, 'A-aula', A_, 'pertussis aumenta AMPc', 15, "pertussis e AMPc (q-0116)", itens=['Q0116', 'Q0215']),
 sh(1792240364620, 'verde', A_, 'fosfodiesterase degrada AMPc', 15, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['Q0022', 'Q0115', 'Q0214']),
 au('fim-pka', 'The <b>PKA signal</b> ends when phosphodiesterases degrade cAMP and protein {{c1::phosphatases}} dephosphorylate the targets',
    'V-prova', A_, 'fim do sinal da PKA', 15, "P2 turma 99 (Q8) e resumo",
    extra='Phosphodiesterases also break down cGMP.<br>Each step of a pathway is balanced by kinases and phosphatases, so the response depends on both.', itens=['F53-1', 'F42-1', 'Q0115', 'L45'], lacuna=LAC_),
 sh(1791647352346, 'azul', A_, 'sinal da adrenalina termina', 15, "nota NEBLI viva (UC03 Bioquímica 25)", itens=['Q0229', 'F53-1']),
 # ── B5 Gq (lâminas 17–18)
 au('plc', 'Through <b>Gq</b>, the enzyme {{c1::phospholipase-C}} cleaves the membrane lipid PIP2 into IP3 and DAG',
    'V-pilar', A_, 'fosfolipase C', 17, "lâmina 17 e provas",
    extra='IP3 is water-soluble and goes to the ER, while DAG stays in the membrane.<br>So IP3 does not come from cAMP.<br><br>' + IMG(17), itens=['L17', 'Q0055', 'Q0098', 'Q0022'], lacuna=LAC_),
 sh(1790999272607, 'verde', A_, 'IP3 libera Ca2+ do RE', 17, "nota NEBLI viva (UC01 Biologia Celular 03)", itens=['L17', 'Q0236', 'Q0024', 'Q0055']),
 sh(1794534419008, 'verde', A_, 'Ca2+ e DAG ativam PKC', 17, "nota NEBLI viva (Fisiologia 23)", itens=['L17', 'Q0235']),
 sh(1794534419357, 'azul', A_, 'glutamato metabotrópico e IP3', 17, "nota NEBLI viva (Fisiologia 23)", itens=['Q0015', 'Q0117', 'Q0024']),
 au('ip3-sem-potencial', 'A <b>transmitter</b> that raises Ca2+, IP3 and DAG in the postsynaptic neuron without a fast change in membrane potential acts on a {{c1::metabotropic}} receptor',
    'A-aula', A_, 'IP3/DAG sem mudar o potencial', 17, "P2 turma 97 e Cassola (Q29)",
    extra='Glutamate is the example: its metabotropic receptors use Gq and phospholipase-C.<br>Ion channels would change the potential within milliseconds.', itens=['F52-1', 'Q0015'], duplicacao_ok="metabotropic também é resposta na nota da Fisiologia 23; aqui o ganho é o raciocínio da prova (sem mudança rápida de potencial)", lacuna=LAC_),
 au('camkii', 'Ca2+-calmodulin activates <b>CaMKII</b>, which {{c1::autophosphorylates}} and stays 70 to 80% active even after Ca2+ falls',
    'A-aula', A_, 'CaMKII', 18, "lâminas 17–18 e apostila",
    extra='CaMKII is Ca2+/calmodulin-dependent protein kinase II.<br>Calmodulin is the Ca2+ sensor, CaMKII the enzyme.', itens=['L18', 'L17'], lacuna=LAC_),
 au('muscarinico-intestino', 'In gut smooth muscle, <b>acetylcholine</b> acts on a seven-helix receptor that, through Gq and phospholipase-C, makes IP3 release Ca2+ from the {{c1::sarcoplasmic reticulum}}',
    'V-prova', A_, 'ACh no músculo liso', 17, "prova (q-0409)",
    extra='This muscarinic receptor is not a Ca2+ channel and does not act through cAMP.<br>The released Ca2+ triggers contraction.', itens=['Q0409'], lacuna=LAC_),
 sh(1794534417685, 'azul', A_, 'excitotoxicidade', 17, "nota NEBLI viva (Fisiologia 23)", itens=['Q0226']),
 # ── B6e exemplos (lâminas 19–23)
 au('pomc', ORG('<b>POMC products</b> by effect:<br><br>- adrenal stress response: {{c1::ACTH}}<br>- melanin production in skin: {{c1::α-MSH}}<br>- analgesia and well-being: {{c1::endorphins}}'),
    'R-detalhe', A_, 'produtos da POMC', 19, "lâmina 19",
    extra='POMC is pro-opiomelanocortin, cut differently in each part of the pituitary.<br>ACTH is adrenocorticotropic hormone and MSH melanocyte-stimulating hormone.', itens=['L19'], organizador=True, lacuna=LAC_),
 au('acth-endorfina', 'ACTH raises cAMP through Gs, whereas <b>β-endorphin</b> {{c1::lowers}} it through Gi',
    'R-detalhe', A_, 'ACTH × β-endorfina', 20, "lâmina 20",
    extra='Two peptides from the same precursor act in opposite ways on adenylyl cyclase.', itens=['L20'], lacuna=LAC_),
 sh(1792240373694, 'azul', A_, 'tirosina → DOPA', 21, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L21']),
 sh(1792240374269, 'azul', A_, 'dopamina → noradrenalina', 21, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L21']),
 sh(1792240374919, 'azul', A_, 'noradrenalina → adrenalina', 21, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L21']),
 au('sistemas-catecol', ORG('<b>Catecholamine systems</b> by role:<br><br>- motivation and movement, from the ventral tegmental area and substantia nigra: {{c1::dopaminergic}}<br>- wakefulness and attention, from the locus coeruleus: {{c1::noradrenergic}}<br>- stress response, from the adrenal medulla: {{c1::adrenergic}}'),
    'R-detalhe', A_, 'sistemas catecolaminérgicos', 22, "lâmina 22",
    extra='The adrenal medulla releases adrenaline and noradrenaline into the blood.', itens=['L22'], organizador=True, lacuna=LAC_),
 au('adrenergicos', ORG('<b>Adrenergic receptors</b> by G-protein:<br><br>- couples to Gq, IP3 and DAG: {{c1::α1}}<br>- couples to Gi, lowers cAMP: {{c1::α2}}<br>- couples to Gs, raises cAMP: {{c1::β}}'),
    'V-pilar', A_, 'receptores adrenérgicos', 23, "lâmina 23 e prova (q-0245)",
    extra='Noradrenaline on β1 raises cAMP and on α1 releases Ca2+ through phospholipase-C.', itens=['L23', 'Q0245'], organizador=True, lacuna=LAC_),
 au('dopamina', '<b>Dopamine</b> receptors are all {{c1::metabotropic}}: D1 raises cAMP through Gs and D2 lowers it through Gi',
    'V-prova', A_, 'receptores de dopamina', 23, "lâmina 23 e prova (q-0244)",
    extra='So dopamine has no ion-channel receptor.', itens=['Q0244', 'L23'], duplicacao_ok="metabotropic também responde ip3-sem-potencial; aqui o ganho são os receptores de dopamina", lacuna=LAC_),
 au('serotonina', 'Most <b>serotonin</b> receptors are G-protein-coupled, and the one exception, an ion channel, is {{c1::5-HT3}}',
    'A-aula', A_, 'receptores de serotonina', 23, "prova (q-0243)",
    extra='5-HT is 5-hydroxytryptamine, the chemical name of serotonin.', itens=['Q0243'], lacuna=LAC_),
 # ── B7 cálcio (lâminas 24–29)
 au('calcio', ORG('<b>Cytosolic Ca2+</b> control:<br><br>- membrane channel opened by glutamate with depolarization: {{c1::NMDA receptor}}<br>- ER channel opened by a second messenger: {{c1::IP3 receptor}}<br>- pumps that push Ca2+ out or into stores: {{c1::Ca2+-ATPases}}<br>- proteins such as calbindin and parvalbumin: {{c1::Ca2+ buffers}}'),
    'V-pilar', A_, 'controle do Ca2+', 24, "lâminas 24–29, apostila e gabarito P2",
    extra='Voltage-gated Ca2+ channels are another way in.<br>Resting cytosolic Ca2+ is about 100 nM, some 10,000 times lower than outside, so small fluxes are a strong signal.<br><br>' + IMG(24), itens=['L24', 'L25', 'L26', 'L27', 'L28', 'L29', 'F51-2', 'F1-3'], organizador=True, lacuna=LAC_),
 # ── B8 receptores enzimáticos (lâminas 31–33)
 au('rtk-egf', 'A ligand such as <b>EGF</b> makes two receptor tyrosine kinases form a {{c1::dimer}}, and each one phosphorylates tyrosines of the other',
    'V-pilar', A_, 'RTK dimeriza', 31, "lâminas 31–32 e apostila",
    extra='EGF is epidermal growth factor.<br>The phosphotyrosines become docking sites for adaptor proteins.', itens=['L31', 'L32'], lacuna=LAC_),
 ak('rtk-dimero', 1461866979051, 'A-aula', A_, 'RTK já dimérico (insulina)', 32, "receptor de insulina (lâmina 32)", itens=['L32']),
 sh(1792240370519, 'azul', A_, 'receptor de insulina dimeriza', 32, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L32', 'Q0225']),
 sh(1792240370772, 'azul', A_, 'autofosforilação e IRS-1', 32, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L32']),
 au('rtk-sem-ca', 'A <b>hormone</b> that phosphorylates tyrosines near the membrane without changing Ca2+, cyclic nucleotides or inositol phosphates acts on a {{c1::receptor tyrosine kinase}}',
    'V-prova', A_, 'receptor tirosina quinase pela prova', 31, "provas (q-0406, q-0225)",
    extra='G-protein-coupled receptors would raise cAMP or IP3 and Ca2+.', itens=['Q0406', 'Q0225'], lacuna=LAC_),
 sh(1792240371369, 'azul', A_, 'PI3 quinase', 33, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L33']),
 au('akt-bad', 'Through PI3 kinase and Akt, receptor tyrosine kinases phosphorylate the pro-apoptotic protein {{c1::Bad}}, promoting <b>cell survival</b>',
    'A-aula', A_, 'PI3K/Akt e sobrevivência', 33, "lâmina 33",
    extra='Akt is also called protein kinase B (PKB).', itens=['L33'], lacuna=LAC_),
 au('ras-pi3k', ORG('<b>Receptor tyrosine kinase</b> branches:<br><br>- Grb2 adaptor activates this small G-protein, starting the MAP kinase cascade: {{c1::Ras}}<br>- PI3 kinase makes PIP3, which activates: {{c1::PKB}}'),
    'A-aula', A_, 'Ras-MAPK e PI3K-PKB', 47, "lâminas 46–49",
    extra='PKB is protein kinase B, also called Akt.<br>Both branches end on target proteins and gene regulators.', itens=['L46', 'L47', 'L48', 'L49'], organizador=True, lacuna=LAC_),
 # ── B9 lipossolúveis (lâminas 35–39)
 au('hidro-lipo', '<b>Water-soluble</b> messengers use {{c1::membrane}} receptors and quickly change protein activity, while lipid-soluble steroid and thyroid hormones use {{c1::intracellular}} receptors and make new proteins',
    'V-pilar', A_, 'hidrossolúvel × lipossolúvel', 35, "lâmina 35 e apostila",
    extra='That is why steroid effects take hours to days.<br>NO is also lipid-soluble but acts on cytosolic guanylyl cyclase, not on transcription.', itens=['L35', 'F1-1'], lacuna=LAC_),
 sh(1792240363594, 'azul', A_, 'peptídeos rápidos, esteroides lentos', 35, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L35']),
 au('no', 'In vessels, endothelial Ca2+-calmodulin turns on <b>NO synthase</b>, and the NO diffuses into smooth muscle, where guanylyl cyclase makes {{c1::cGMP}}, which relaxes it',
    'V-pilar', A_, 'óxido nítrico', 36, "lâmina 36 e apostila",
    extra='Acetylcholine, bradykinin and mechanical stress start it.<br>NO is made from arginine, leaving citrulline, and cGMP acts through protein kinase G.<br><br>' + IMG(36), itens=['L36'], lacuna=LAC_),
 ak('no-gc', 1461865849072, 'A-aula', A_, 'NO e guanilil ciclase solúvel', 36, "óxido nítrico (lâmina 36)", itens=['L36']),
 ak('cgmp-pkg', 1461865801747, 'A-aula', A_, 'GMPc ativa PKG', 36, "GMPc e PKG (lâmina 36)", itens=['L36']),
 sh(1791627550027, 'verde', A_, 'receptores nucleares', 37, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L37', 'L35']),
 sh(1791627550277, 'azul', A_, 'dedo de zinco', 37, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L37']),
 sh(1792240363094, 'azul', A_, 'esteroides vêm do colesterol', 38, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L38']),
 au('pregnenolona', 'All steroid hormones come from cholesterol through {{c1::pregnenolone}}, made in the <b>mitochondria</b>',
    'A-aula', A_, 'pregnenolona', 38, "lâmina 38",
    extra='From it the ovary makes estradiol and progesterone, the testis testosterone and the adrenal cortex cortisol and aldosterone.', itens=['L38'], lacuna=LAC_),
 au('cortisol', 'In plasma 90 to 97% of <b>cortisol</b> is bound to proteins, mainly {{c1::transcortin}} and albumin',
    'A-aula', A_, 'cortisol no plasma', 39, "lâmina 39",
    extra='Free cortisol binds a cytoplasmic receptor that dimerizes and binds DNA.<br>It is secreted in stress and fasting, mobilizes energy stores and raises blood glucose.', itens=['L39'], lacuna=LAC_),
 sh(1791627550527, 'azul', A_, 'receptor de glicocorticoide e GRE', 39, "nota NEBLI viva (UC03 Bioquímica 10)", itens=['L39']),
 au('hormonios-quimica', 'By chemistry, <b>hormones</b> are amino acid derivatives, peptides or proteins, and derivatives of {{c1::cholesterol}}',
    'V-pilar', A_, 'classes químicas de hormônios', 38, "P3 (q-0337)",
    extra='Peptide hormones are not limited to G-protein-coupled receptors: insulin, for example, uses a receptor tyrosine kinase.', itens=['Q0337'], duplicacao_ok="cholesterol também é resposta da nota NEBLI 1792240363094; aqui o ganho são as três classes químicas cobradas na prova", lacuna=LAC_),
 # ── B10 especificidade, modulação, conversas cruzadas (lâminas 42–52)
 au('especificidade', 'The same <b>messenger</b> can trigger different responses in different cells, because each cell type expresses its own set of {{c1::receptors}} and intracellular proteins',
    'V-pilar', A_, 'especificidade', 43, "lâminas 42–43 e apostila",
    extra='Different messengers can also converge on the same response.<br>During differentiation, genes for other receptors are silenced.', itens=['L42', 'L43', 'BL1'], lacuna=LAC_),
 au('crosstalk', 'Pathways from G-protein-coupled, cytokine and steroid receptors modulate <b>each other</b> through PKA, Ca2+ and PKC, which is called signaling {{c1::crosstalk}}',
    'A-aula', A_, 'conversas cruzadas', 50, "lâminas 50–52 e apostila",
    extra='For example, PKA modulates Ca2+ channels and PKC phosphorylates receptors.', itens=['L50', 'L51', 'L52'], lacuna=LAC_),
 # ── B11 interrupção (lâminas 54–55)
 au('dessensibilizacao', 'An activated receptor is phosphorylated by GRKs and capped by {{c1::β-arrestin}}, then internalized and recycled or degraded: <b>desensitization</b>',
    'A-aula', A_, 'dessensibilização', 54, "lâmina 54 e apostila",
    extra='GRK means G-protein-coupled receptor kinase.<br>Recycling restores the response within minutes, while degradation needs new receptors.<br><br>' + IMG(54), itens=['L54', 'F1-4'], lacuna=LAC_),
 sh(1794544518341, 'azul', A_, 'E1, E2 e E3', 55, "nota NEBLI viva (40 Divisão celular)", itens=['L55']),
 au('cataliticos', ORG('<b>Catalytic receptors</b> by enzyme activity:<br><br>- make cGMP, for ANP and NO: {{c1::guanylyl cyclase}}<br>- phosphorylate serine or threonine, for TGF-β: {{c1::serine/threonine kinase}}<br>- phosphorylate tyrosine, for insulin and PDGF: {{c1::tyrosine kinase}}<br>- recruit a separate cytosolic kinase, for interleukins: {{c1::kinase-associated}}'),
    'A-aula', A_, 'quatro receptores catalíticos', 31, "Berne e Levy cap. 3",
    extra='ANP is atrial natriuretic peptide, TGF-β transforming growth factor β and PDGF platelet-derived growth factor.<br>The NO receptor is a soluble guanylyl cyclase in the cytosol.', itens=['BL3'], organizador=True, lacuna=LAC_),
 au('receptor-nuclear-tipos', 'Some <b>nuclear receptors</b> wait in the {{c1::cytoplasm}} and move to the nucleus once bound, while others stay in the nucleus all the time',
    'A-aula', A_, 'dois tipos de receptor nuclear', 37, "Berne e Levy cap. 3 e lâmina 39",
    extra='The cortisol receptor is of the first kind.<br>Both kinds regulate gene transcription.', itens=['BL4'], lacuna=LAC_),
 au('rotas-mensageiros', ORG('<b>Extracellular messengers</b> by route:<br><br>- diffuse to neighboring cells: {{c1::paracrine}}<br>- released across a cleft between two neurons: {{c1::synaptic}}<br>- carried by the blood to distant cells: {{c1::endocrine}}'),
    'V-pilar', A_, 'parácrina, sináptica, endócrina', 4, "lâminas 3–4 (falta apontada pelo revisor)",
    extra='Paracrine never uses the blood.<br>Synaptic signaling is a paracrine variant with very high spatial precision.', itens=['L3', 'L4'], organizador=True, duplicacao_ok="paracrine e endocrine também são respostas das notas da UC03 Bioquímica 10; o ganho é o contraste das três rotas com a sináptica", lacuna=LAC_),
 au('catecol-enzimas', '<b>Catecholamine synthesis</b>: phenylalanine becomes tyrosine through {{c1::phenylalanine hydroxylase}}, and DOPA becomes dopamine through {{c2::DOPA decarboxylase}}',
    'R-detalhe', A_, 'enzimas das catecolaminas', 21, "lâmina 21 (falta apontada pelo revisor)",
    extra='Tyrosine hydroxylase, dopamine β-hydroxylase and PNMT complete the chain to adrenaline.<br>PNMT is phenylethanolamine N-methyltransferase.', itens=['L21'], lacuna=LAC_),
 au('calcio-saida', '<b>Cytosolic Ca2+</b> is removed by {{c1::Ca2+-ATPases}} that pump it out of the cell or into the ER, and buffered by binding proteins such as {{c2::calbindin}} and parvalbumin',
    'A-aula', A_, 'saída e tampões do Ca2+', 24, "lâminas 24–29 (falta apontada pelo revisor)",
    extra='Calsequestrin and calreticulin buffer Ca2+ inside the ER.<br>The signal ends when the pumps win over the entry.', itens=['L24', 'L25', 'L26', 'L27', 'L28', 'L29'], lacuna=LAC_),
 au('calcio-basal', 'Resting cytosolic <b>Ca2+</b> is about {{c1::100 nM}}, some 10,000 times lower than outside, so a small influx is a strong signal',
    'A-aula', A_, 'Ca2+ basal', 24, "apostila (falta apontada pelo revisor)",
    extra='Ca2+-ATPases keep the gap.<br>Calmodulin is only the sensor, and the enzyme is CaMKII.', itens=['F1-3'], lacuna=LAC_),
 au('quinases-ramos', ORG('<b>Each signaling branch</b> ends on its own kinase:<br><br>- cAMP: {{c1::PKA}}<br>- Ca2+-calmodulin: {{c1::CaM kinase}}<br>- DAG: {{c1::PKC}}<br>- Ras cascade: {{c1::MAP kinase}}'),
    'A-aula', A_, 'quinase de cada ramo', 49, "lâminas 46–49 (falta apontada pelo revisor)",
    extra='PKB, from PI3 kinase, is the fifth branch.<br>All of them converge on target proteins and gene-regulatory proteins.', itens=['L46', 'L47', 'L48', 'L49'], organizador=True, duplicacao_ok="PKA e PKC também respondem camp-permeavel e crosstalk; o ganho é o mapa de cada segundo mensageiro com a sua quinase", lacuna=LAC_),
 au('gi-k', 'A Gi-coupled receptor, such as muscarinic M2 in the heart or <b>GABA-B</b>, opens K+ channels through the free {{c1::βγ}} subunits, which hyperpolarizes the cell',
    'V-prova', A_, 'Gi abre canal de K+', 15, "gabarito P2, resumo P2 (falta apontada pelo revisor)",
    extra='RGS proteins speed up GTP hydrolysis by α, ending the signal faster.<br>Gi also inhibits adenylyl cyclase through α.', itens=['F51-1', 'F42-1'], lacuna=LAC_),
 au('pka-regulatorias', 'In resting <b>PKA</b>, {{c1::regulatory}} subunits hold the catalytic subunits inactive, and cAMP binding releases them',
    'A-aula', A_, 'subunidades regulatórias da PKA', 15, "apostila 2.2 e resumo P2 (falta apontada pelo revisor)",
    extra='Four cAMP free two catalytic subunits, which then phosphorylate serine and threonine of the targets.', itens=['F42-1', 'L15'], lacuna=LAC_),
 au('pka-canal', 'In the cAMP pathway, <b>PKA</b> can phosphorylate ion channels, such as the {{c1::K+}} channel drawn in the lecture, changing the electrical response of the cell',
    'R-detalhe', A_, 'PKA fosforila canal', 15, "lâmina 15 (falta apontada pelo revisor)",
    extra='PKA also enters the nucleus and phosphorylates CREB.', itens=['L15'], lacuna=LAC_),
]
# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05/07, 13/11): achados de auditoria-completude.json; AnKing e MCAT do tema antes de autoral (busca/semantica.jsonl, chaves rev-*).
RPE_ = "revisão pós-entrega: " + LAC_ + ". Busca de 13/11 por significado (rev-autocrine, rev-contact, rev-mapk, rev-pla2, rev-steroid, rev-gcycle) em AnKing, MCAT e NEBLI vivo: nenhum card diz esta relação."
CARDS += [
 ak('rpe-autocrina', 1554063916591, 'A-aula', A_, 'sinalização autócrina', 5, "apostila §1.1; Berne p. 36-37; resumo de veterano; q-0337", itens=['Q0337', 'BL1']),
 au('rpe-contato', 'In <b>contact-dependent</b> signaling the signal protein is not secreted but stays {{c1::membrane-bound}} on the sender cell, so only a cell in direct contact responds', 'A-aula', A_, 'contato: ligante preso à membrana', 6, "lâmina 6; Berne p. 36-37", extra='Nothing diffuses, so only direct neighbors respond.<br>Paracrine signaling differs because a secreted molecule travels to nearby cells.', itens=['L6'], lacuna=RPE_),
 au('rpe-ciclo-g', ORG('<b>G-protein cycle</b>, in order:<br><br>- activated receptor makes α trade GDP for: {{c1::GTP}}<br>- active α-GTP separates from the: {{c1::βγ}} pair and acts on an effector<br>- after seconds, α switches itself off with its intrinsic: {{c1::GTPase}} activity'), 'A-aula', A_, 'ciclo da proteína G em etapas', 14, "lâminas 13-14; resumo de veterano P2 §7.1; Berne Fig. 3-7; q-0229", extra='A slow GTPase is a built-in timer: while α stays GTP-bound, the effector stays on.<br>RGS proteins speed up the hydrolysis, so the signal ends sooner.', itens=['L13', 'L14'], lacuna=RPE_, organizador=True),
 au('rpe-ip3-dag-onde', ORG('<b>Phospholipase-C</b> cuts PIP2 into two products with different fates:<br><br>- water-soluble, diffuses to the ER: {{c1::IP3}}<br>- lipid, stays in the membrane: {{c1::DAG}}'), 'A-aula', A_, 'por que IP3 vai ao RE e DAG fica', 17, "lâmina 17; resumo de veterano P2 §7.5; q-0098", extra='Each product acts where its chemistry keeps it.<br>IP3 opens the ER Ca2+ channels, and Ca2+ with DAG then activates protein kinase C at the membrane.', itens=['L17'], lacuna=RPE_),
 au('rpe-cortisol-receptor', ORG('<b>Cortisol receptor</b>, in order:<br><br>- cortisol binds the cytoplasmic receptor, which drops its: {{c1::chaperones}}<br>- two receptors pair into a dimer that enters the: {{c1::nucleus}}<br>- the dimer binds DNA at the: {{c1::response element}}'), 'A-aula', A_, 'receptor do cortisol em etapas', 39, "lâminas 37 e 39; Berne p. 40 e 48-49; resumo de veterano P2 §9", extra='The response element is a DNA sequence next to the target genes.<br>New proteins must then be made, which is why the effect takes hours.', itens=['L39', 'L37'], lacuna=RPE_, organizador=True),
 au('rpe-cortisol-papel', 'The adrenal cortex secretes <b>cortisol</b> in stress and fasting, mobilizing energy reserves and raising blood {{c1::glucose}}', 'A-aula', A_, 'para que serve o cortisol', 39, "lâmina 39", extra='Cortisol favors gluconeogenesis and the breakdown of fat and protein stores.<br>So glucose stays available between meals and under stress.', itens=['L39'], lacuna=RPE_),
 au('rpe-especificidade-alvo', 'The same pathway gives different responses in different cell types because differentiation <b>silences</b> different genes, so each type keeps its own receptors and {{c1::target proteins}}', 'V-prova', A_, 'mesma via, resposta diferente', 43, "lâminas 42-43; P2 gabarito Q7; Berne p. 38", extra='The pathway machinery can be identical, while what lies at its end differs.<br>A cell that lacks the target protein does not respond, however strong the signal.', itens=['L43', 'L42'], lacuna=RPE_),
 au('rpe-convergencia', '<b>Convergence:</b> different messengers can give the same response, as noradrenaline on <u>β1</u> and dopamine on <u>D1</u> receptors both couple to <u>Gs</u> and raise {{c1::cAMP}}', 'A-aula', A_, 'convergência', 42, "lâmina 42; resumo de veterano P2 §5", extra='Both receptors switch on adenylyl cyclase, so the cell gets the same cAMP and PKA signal.<br>It is the mirror image of one messenger acting on different receptors.', itens=['L42'], lacuna=RPE_),
 ak('rpe-ras-gtp', 1496160340047, 'A-aula', A_, 'Ras troca GDP por GTP', 46, "lâminas 46-49: receptor de fator de crescimento liga Ras", itens=['L46']),
 au('rpe-cascata-map', '<b>Ras</b> switches on a chain of three kinases, each activating many copies of the next, that ends with {{c1::MAP kinase}}, which phosphorylates gene regulators', 'A-aula', A_, 'cascata MAP em três níveis', 46, "lâminas 46-49; Berne p. 49", extra='The chain is MAP kinase kinase kinase, then MAP kinase kinase, then MAP kinase.<br>One active Ras therefore switches on many MAP kinases, which amplifies the signal.', itens=['L46'], lacuna=RPE_),
 ak('rpe-jak', 1461866913033, 'A-aula', A_, 'receptor sem atividade quinase usa JAK', 46, "Berne p. 46-49; q-0337 (g)", itens=['Q0337', 'BL2']),
 ak('rpe-stat', 1461867008556, 'A-aula', A_, 'JAK fosforila STAT', 46, "Berne p. 48-49 (Fig. 3-10)", itens=['BL2']),
 ak('rpe-pla2', 1487640059152, 'R-detalhe', A_, 'fosfolipase A2 libera ácido araquidônico', 17, "distratores de q-0021, q-0066, q-0114 e q-0213; Berne Tab. 3-1", itens=['Q0021', 'Q0066']),
 au('rpe-sequencia-sinal', ORG('<b>Stages of signaling</b>, in order:<br><br>- ligand binds the receptor without a covalent bond: {{c1::recognition}}<br>- receptor changes shape and makes a second messenger: {{c1::transduction}}<br>- kinases and phosphatases tune the effector proteins: {{c1::modulation}}<br>- GTPase, phosphodiesterase, phosphatase and desensitization: {{c1::termination}}'), 'A-aula', A_, 'esquema geral da sinalização', 8, "resumo de veterano P2 §3 e manuscrito p. 36; apostila §2", extra='Binding is reversible, so the receptor changes shape without a permanent bond.<br>Termination matters as much as activation: without brakes the cell would keep responding to a signal that is gone.', itens=['BL1', 'BL2'], lacuna=RPE_, organizador=True),
]

CORRECOES = {"comunicacao": ["<b>Local</b> communication coordinates cells inside one tissue, such as heart myocytes, whereas the {{c1::nervous}} and {{c1::endocrine}} systems coordinate distant organs", "The nervous system acts by direct stimulation of specific organs.<br>The endocrine system releases hormones into the blood.<br>Cells also signal through gap junctions and contact proteins."], "gap-fecham": ["<b>Gap junctions</b> let ions and small molecules pass in both directions, and they close when intracellular pH falls or {{c1::Ca2+}} rises", "Both changes signal a damaged neighbor, so closing the pore isolates it.<br>They couple heart muscle cells, gut smooth muscle in peristalsis and neurons at electrical synapses.<br><br><img src=\"fi24-s5.png\" style=\"width:100%;max-width:700px;height:auto\">"], "integrinas": ["A cell that loses <b>integrin</b> contact with the matrix undergoes a form of apoptosis called {{c1::anoikis}}", "Integrin signals tell the cell it is in the right place.<br>With no signal, detachment is read as an order to die."], "familias-receptores": ["<div data-nebli-organizacao=\"true\"><b>Receptor families</b> by response time and example:<br><br>- milliseconds, nicotinic ACh and AMPA: {{c1::ion channel}}<br>- seconds, β-adrenergic and muscarinic: {{c1::G-protein-coupled}}<br>- minutes, insulin and EGF: {{c1::enzyme-linked}}<br>- hours to days, cortisol and estradiol: {{c1::intracellular}}</div>", "Water-soluble messengers need membrane receptors, while lipid-soluble ones can reach intracellular receptors."], "conformacao": ["Once a ligand changes its <b>receptor</b>'s conformation, a channel receptor gives a fast response by changing membrane {{c1::voltage}}, whereas other receptors start a second-messenger cascade", "The second messenger changes the activity of existing proteins or gene transcription.<br>A molecular receptor binds its ligand but does not carry it inside the cell."], "gpcr-ciclo": ["A ligand-bound <b>G-protein-coupled receptor</b> only catalyzes the swap of GDP for GTP, and the {{c1::α}} subunit then leaves βγ to activate an enzyme", "The receptor phosphorylates nothing: GTP binding alone turns the G protein on.<br>GPCRs cross the membrane seven times and have no kinase activity.<br><br><img src=\"fi24-s14.png\" style=\"width:100%;max-width:700px;height:auto\">"], "camp-permeavel": ["If a membrane-permeant <b>cAMP</b> analog reproduces a hormone's effect, the hormone acts through cAMP and its kinase, {{c1::PKA}}, with no need for IP3 and DAG", "PKA is protein kinase A, activated by cAMP.<br>PKC is protein kinase C, activated by DAG and Ca2+ from the phospholipase-C route."], "pertussis": ["<div data-nebli-organizacao=\"true\"><b>Toxins that raise cAMP</b>:<br><br>- keeps Gs on by blocking its GTPase: {{c1::cholera toxin}}<br>- stops Gi from inhibiting adenylyl cyclase: {{c1::pertussis toxin}}</div>", "Both ADP-ribosylate a G protein.<br>Pertussis toxin locks Gi in its inactive GDP form, so the brake is lost and cAMP and PKA activity rise."], "plc": ["Through <b>Gq</b>, the enzyme {{c1::phospholipase-C}} cleaves the membrane lipid PIP2 into IP3 and DAG", "PIP2 is phosphatidylinositol bisphosphate, IP3 inositol trisphosphate and DAG diacylglycerol.<br>IP3 is water-soluble and goes to the ER, while DAG stays in the membrane. IP3 comes from PIP2, not from cAMP.<br><br><img src=\"fi24-s17.png\" style=\"width:100%;max-width:700px;height:auto\">"], "acth-endorfina": ["Both made from <b>POMC</b>, {{c1::ACTH}} acts through Gs and raises cAMP, whereas {{c2::β-endorphin}} acts through Gi and lowers it", "POMC is pro-opiomelanocortin.<br>ACTH switches adenylyl cyclase on, β-endorphin blocks it: same precursor, opposite effects on cAMP."], "dopamina": ["<b>Dopamine</b> receptors are all metabotropic: the one that raises cAMP through Gs is {{c1::D1}} and the one that lowers it through Gi is {{c1::D2}}", "So dopamine has no ion-channel receptor.<br>The lecture slide draws D2 with phospholipase-C, but the usual D2 route, used by the exam bank, is Gi."], "calcio": ["<div data-nebli-organizacao=\"true\"><b>Cytosolic Ca2+</b> rises through:<br><br>- membrane channel opened by depolarization: {{c1::voltage-gated}} Ca2+ channel<br>- membrane channel opened by glutamate plus depolarization: {{c1::NMDA}} receptor<br>- ER channel opened by the Gq pathway: {{c1::IP3}} receptor</div>", "In heart and skeletal muscle, the ER ryanodine receptor also opens when Ca2+ is high.<br><br><img src=\"fi24-s24.png\" style=\"width:100%;max-width:700px;height:auto\">"], "rtk-egf": ["When <b>EGF</b> makes two receptor tyrosine kinases pair up, each phosphorylates tyrosines of the other, and these phosphotyrosines become docking sites for {{c1::adaptor}} proteins", "EGF is epidermal growth factor.<br>Adaptors such as Grb2 and IRS-1 start the Ras and PI3 kinase branches."], "rtk-sem-ca": ["A <b>hormone</b> that phosphorylates tyrosines near the membrane, with no change in Ca2+, cyclic nucleotides or inositol phosphates, acts on a {{c1::catalytic}} receptor, a tyrosine kinase", "G-protein-coupled receptors would raise cAMP or IP3 and Ca2+."], "hidro-lipo": ["A <b>water-soluble</b> messenger acts through a membrane receptor and a second messenger that changes the activity of {{c1::existing proteins}}, whereas a <b>lipid-soluble</b> steroid or thyroid hormone changes {{c1::gene transcription}}", "That is why steroid effects take hours to days: new proteins must be made.<br>NO is also lipid-soluble but acts on cytosolic guanylyl cyclase, not on transcription."], "no": ["In the endothelium, Ca2+ turns on <b>NO synthase</b> through {{c1::calmodulin}}, and the NO made from arginine diffuses to the neighboring smooth muscle", "Acetylcholine, bradykinin and mechanical stress raise the Ca2+.<br>NO lasts seconds, so it acts only next door. In smooth muscle it activates guanylyl cyclase, cGMP and protein kinase G.<br><br><img src=\"fi24-s36.png\" style=\"width:100%;max-width:700px;height:auto\">"], "receptor-nuclear-tipos": ["Unbound, the <b>cortisol</b> receptor sits in the {{c1::cytoplasm}}, but the thyroid hormone receptor is already bound to DNA in the {{c1::nucleus}}", "Cortisol binding releases chaperones, and the receptor enters the nucleus.<br>Both kinds regulate gene transcription."], "hormonios-quimica": ["<div data-nebli-organizacao=\"true\"><b>Hormones by chemistry</b>:<br><br>- insulin and ACTH: {{c1::peptides}}<br>- adrenaline and thyroid hormone: {{c1::amino acid derivatives}}<br>- cortisol and estradiol: {{c1::cholesterol derivatives}}</div>", "Peptide hormones are not limited to G-protein-coupled receptors: insulin uses a receptor tyrosine kinase.<br>Steroids use intracellular receptors."], "especificidade": ["The same messenger can give different responses: <b>adrenaline</b> speeds the heart through {{c1::β1}} receptors and constricts peripheral vessels through {{c2::α1}} receptors", "β1 works through Gs and α1 through Gq.<br>Each cell type expresses its own receptors and proteins, because other genes were silenced during differentiation."], "crosstalk": ["In <b>crosstalk</b>, the cAMP kinase {{c1::PKA}} modulates Ca2+ channels, and the DAG-activated kinase {{c2::PKC}} phosphorylates GPCRs, which reduces their response", "Ca2+ can also change adenylyl cyclase activity.<br>Gs, Gq, cytokine and steroid pathways modulate each other, so the cell integrates signals before responding."]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True
FORMATACAO = {"fim-pka": {"extra": "PKA is protein kinase A, the kinase switched on by cAMP.<br>Phosphodiesterases also break down cGMP.<br>Each step of a pathway is balanced by kinases and phosphatases, so the response depends on both."}, "pka-regulatorias": {"extra": "PKA is protein kinase A.<br>Four cAMP free two catalytic subunits, which then phosphorylate serine and threonine of the targets."}, "pka-canal": {"extra": "PKA is protein kinase A.<br>PKA also enters the nucleus and phosphorylates CREB."}, "acth-endorfina": {"extra": "POMC is pro-opiomelanocortin.<br>ACTH is adrenocorticotropic hormone.<br>ACTH switches adenylyl cyclase on, β-endorphin blocks it: same precursor, opposite effects on cAMP."}, "quinases-ramos": {"extra": "PKA is protein kinase A, PKC protein kinase C, CaM kinase Ca2+/calmodulin-dependent protein kinase and MAP kinase mitogen-activated protein kinase.<br>PKB (Akt), from PI3 kinase, is the fifth branch.<br>All of them converge on target proteins and gene-regulatory proteins."}, "crosstalk": {"extra": "PKA is protein kinase A and PKC protein kinase C.<br>Ca2+ can also change adenylyl cyclase activity.<br>Gs, Gq, cytokine and steroid pathways modulate each other, so the cell integrates signals before responding."}}
for _c in CARDS:
    if _c['key'] in FORMATACAO:
        _c.update(FORMATACAO[_c['key']])
_central = [c['key'] for c in CARDS if c['kind'] == 'autoral' and c['cod'] in ('V-pilar', 'V-prova')]
ESCOPO_ = {"objetivo": "sinalização celular: comunicação, famílias de receptores, proteína G e segundos mensageiros, Ca2+, RTK, mensageiros lipossolúveis, especificidade, modulação e término",
          "centrais": [["sinalizacao"] + _central],
          "exemplos": ["pomc", "acth-endorfina", "sistemas-catecol"],
          "outras_aulas": ["receptores ionotrópicos, NMDA e GABA (Fisiologia 23, associadas)", "insulina, esteroides e catecolaminas em detalhe (UC03 Bioquímica 10, associadas)", "febre e set point (Fisiologia 02)"]}

for _c in CARDS:  # organizador: conjunto no mesmo índice (gate de indução, v8+)
    if _c.get('organizador'):
        _c['text'] = _re.sub(r'\{\{c\d+::', '{{c1::', _c['text'])
CARDS.append(au('fimuc-g-monomerica', '<b>Ras</b> is a small {{c1::monomeric}} GTP-binding protein that acts downstream of growth factor receptors and regulate gene expression and the cell cycle', 'A-aula', A_, 'proteínas G monoméricas', 46, "lâmina 46 (bloco BL2)",
    extra='They are small GTPases, active with GTP and off with GDP.<br>The GTP-binding proteins coupled to seven-pass receptors are trimeric instead.', itens=['BL2'], lacuna=LAC_))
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
DUPLICACAO = {"rtk-dimero": "dimer também é resposta de rtk-egf; o ganho é o receptor de insulina, que já nasce dímero"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = ESCOPO_
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

for _c in CARDS:
    if _c["key"] == "rpe-autocrina": _c["text"] = "{{c1::Autocrine signaling}} is when the cell secretes a hormone or chemical messenger that binds to a receptor on {{c2::itself}}."
    if _c["key"] == "rpe-jak": _c["text"] = "{{c1::Nonreceptor tyrosine kinases}} do not have intrinsic kinase activity, but rather associate non-covalently with proteins that do (e.g., <b>JAK</b>)"
REESCRITA_MOTIVOS.setdefault("rpe-autocrina", {})["Extra"] = "crédito da imagem retirado de baixo da figura (MODELOS C5); conteúdo igual"

# bloco anexado ao spec: tira do Extra de cópias AnKing as linhas clínicas/erradas apontadas na conferência de fim de UC (F-09)
LIMPA_EXTRA = {"no-gc": [["(<br>)*\\s*- Agents that mimic nitric oxide \\(e\\.g\\., riociguat\\) are useful in treating pulmonary arterial hypertension"], "uso terapêutico retirado do verso na conferência de fim de UC (sem clínica na UC01); resto igual"]}
for _c in CARDS:
    if _c["key"] in LIMPA_EXTRA and _c["kind"] == "text":
        _base = _ac("notesInfo", notes=[_c["src"]])[0]["fields"].get("Extra", {}).get("value", "")
        _novo = _base
        for _pad in LIMPA_EXTRA[_c["key"]][0]:
            _novo = _re.sub(_pad, "", _novo, flags=_re.S | _re.I)
        if _novo != _base:
            _c["extra"] = _novo
            REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = LIMPA_EXTRA[_c["key"]][1]

# formatação final (revisor independente, 14/11)
FMT_FIMUC = {"rpe-ciclo-g": ["<div data-nebli-organizacao=\"true\"><b>G-protein cycle</b>, in order:<br><br>- activated receptor makes the alpha subunit trade GDP for: {{c1::GTP}}<br>- active alpha-GTP separates from the: {{c1::beta-gamma}} pair and acts on an effector<br>- after seconds, the alpha subunit switches itself off with its intrinsic: {{c1::GTPase}} activity</div>", "A slow GTPase is a built-in timer: while the alpha subunit stays GTP-bound, the effector stays on.<br>RGS proteins speed up the hydrolysis, so the signal ends sooner."], "fimuc-g-monomerica": ["<b>Ras</b> is a small {{c1::monomeric}} GTP-binding protein that acts downstream of growth factor receptors and regulates gene expression and the cell cycle", "Ras and its relatives are small GTPases, active with GTP and off with GDP.<br>The GTP-binding proteins coupled to seven-pass receptors are trimeric instead."]}
for _c in CARDS:
    if _c["key"] in FMT_FIMUC:
        _t, _x = FMT_FIMUC[_c["key"]]
        if _t: _c["text"] = _t
        if _x: _c["extra"] = _x
