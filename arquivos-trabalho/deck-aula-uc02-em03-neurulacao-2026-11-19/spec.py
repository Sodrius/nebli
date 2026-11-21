# Especificação — 27 Embriologia III Neurulação e dobramento do corpo (UC02 P3, Embriologia; lâminas de neurulação e dobramento da aula da Profa. Marilene). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys, json as _json
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-em03-20261119a"
SHORT = "u2em03"
LESSON = "2026-uc02-embriologia-03-neurulacao-dobramento"
DECK = "NEBLI::UC02::P3::Embriologia::27 Neurulação e dobramento do corpo"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 19/11/2026"
_FIG = ("s13b", "s16a", "s17b", "s17c", "s19b", "s27a", "s27c", "s29b", "s31a", "s33a", "s33b", "s27a2", "s16a2", "s31a2", "s33a2")
MEDIA = {f"u2em03-{k}.png": f"img/u2em03-{k}.png" for k in _FIG}
IMG = lambda k: f'<br><br><img src="u2em03-{k}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (19/11/2026): seções do recurso do tema lidas inteiras (B&B Neuroembryology e Extra; First Aid Neurulation e Plates; B&B Germ Layers e Embryogenesis; Bootcamp Germ Layers; First Aid Early fetal development e genes da embriogênese; busca/secoes); palavra no NEBLI vivo e nos acervos (notochord, neural plate, neural tube, neuropore, neural crest, somite, folding, buccopharyngeal); significado. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-u2em03"
LAC_ = ("busquei nas seções de neuroembriologia, neurulação, folhetos e embriogênese do AnKing (B&B, First Aid, Bootcamp), em Referências Externas (MCAT, Histology, Kenhub) e no NEBLI vivo; nenhum card cobra esta relação do item")
M_ = "AnKing-MCAT"

CARDS = [
 # B1 — notocorda e indução
 au('notocorda-processo', 'The notochord forms from the {{c1::notochordal process}}, a rod of <b>axial mesoderm</b> that grows forward from the primitive node, first hollow and then solid',
    'A-aula', A_, 'origem da notocorda', 12, "lâmina 23 (p. 12); monitoria p. 3; Liao p. 46",
    extra='It reaches its full length around day 20 and is a solid rod by day 24.<br>It is temporary and acts as the rigid axis of the embryo.', itens=['L12', 'M1', 'M7'], lacuna=LAC_),
 sh(1793889229409, 'verde', A_, 'notocorda induz a placa neural', 13, "lâmina 26 (p. 13); P4 composta p. 9; P4 histologia p. 8 (NEBLI UC07)", itens=['L13', 'M12', 'M12b', 'M1']),
 ak('nucleo-pulposo', 1483844868850, 'R-detalhe', A_, 'notocorda → núcleo pulposo', 12, "lâmina 24 (p. 12); monitoria p. 3", itens=['L12', 'M1']),
 au('espessamento', 'Neurulation starts when the ectoderm above the notochord {{c1::thickens}} into the neural plate, whereas involution and the primitive streak belong to <b>gastrulation</b>',
    'V-prova', A_, 'neurulação começa pelo espessamento', 13, "P4 histologia p. 11; Liao p. 47",
    extra='The thickened plate is neuroectoderm, around day 18.' + IMG('s13b'), itens=['M13', 'L13', 'M2'], lacuna=LAC_),
 # B2 — neurulação
 ak('terceira-semana', 1479351736926, 'A-aula', A_, 'neurulação na 3ª semana', 14, "lâmina 27 (p. 14); monitoria p. 4", itens=['L14', 'M2']),
 au('linha-some', "While the neural plate forms, the <b>primitive streak</b> shrinks, and it disappears around day {{c1::25}}, ending gastrulation",
    'R-detalhe', A_, 'linha primitiva some no dia 25', 14, "lâmina 28 (p. 14); monitoria p. 3-4 (falta do revisor)", extra="The streak is the site where cells entered during gastrulation, so neurulation advances as it regresses.", itens=['L14', 'M2'], lacuna=LAC_),
 ak('fecha-semana4', 1489112874704, 'A-aula', A_, 'tubo neural fecha na semana 4', 17, "lâmina 33 (p. 17); monitoria p. 4", itens=['L17', 'M3']),
 au('placa-tubo', ORG('<b>From plate to tube</b>, by what happens:<br><br>Edges of the plate rise: {{c1::neural folds}}<br>Furrow left between them: {{c1::neural groove}}<br>Folds fuse at the midline and sink: {{c1::neural tube}}'),
    'V-pilar', A_, 'placa, pregas, sulco e tubo', 15, "lâminas 29-31 (p. 15-16); monitoria p. 3-4; Liao p. 47",
    extra='After fusion the tube loses its link to the surface ectoderm, which closes over it.' + IMG('s16a'), itens=['L15', 'M2', 'M7', 'L35'], organizador=True, lacuna=LAC_),
 sh(1793889229410, 'verde', A_, 'pregas se fundem e formam o tubo', 15, "lâmina 30 (p. 15); Liao p. 47 (NEBLI UC07)", itens=['L15', 'M7']),
 au('neuroporos', 'Neural tube closure starts mid-embryo around day 22 and spreads toward both ends like a zipper, so the last openings to close are the {{c1::neuropores}}, <b>cranial</b> around day 25 and <b>caudal</b> around day 28',
    'V-prova', A_, 'fechamento em zíper e neuroporos', 17, "lâmina 33 (p. 17); monitoria p. 4; resumo parte II p. 2; Liao p. 47",
    extra='Until then the tube opens into the amniotic cavity.<br>Closure turns the tube into the brain vesicles and spinal cord.' + IMG('s17a'), itens=['L17', 'M3', 'M10', 'M7'], lacuna=LAC_),
 ak('dtn-neuroporos', 1480550446159, 'A-aula', A_, 'DTN: neuroporos que não fecham', 17, "lâmina 34 (p. 17); monitoria p. 4", itens=['L17', 'M3']),
 au('folato', 'The free edges of the closing neural tube express proteins that bind {{c1::folic acid}}, which is why low <b>folate</b> levels raise the risk of neural tube defects',
    'A-aula', A_, 'ácido fólico e fechamento', 16, "lâmina 32 (p. 16); monitoria p. 4",
    extra='Supplementing it before and early in pregnancy lowers that risk.', itens=['L16', 'M3'], lacuna=LAC_),
 ak('folato-baixo', 1480550467449, 'A-aula', A_, 'folato baixo e DTN', 16, "lâmina 32 (p. 16); monitoria p. 4", itens=['L16', 'M3']),
 au('dtn-tipos', ORG('<b>Neuropore</b> that fails to close and its defect:<br><br>Cranial: {{c1::anencephaly}}<br>Caudal: {{c1::spina bifida}}'),
    'R-detalhe', A_, 'anencefalia × espinha bífida', 17, "lâmina 34 (p. 17); resumo parte II p. 2; monitoria p. 4",
    extra='Encephalocele, a herniated brain through a skull defect, is the third type listed.', itens=['L17', 'M10', 'M3'], organizador=True, lacuna=LAC_),
 ak('tres-vesiculas', 1479351758051, 'A-aula', A_, 'três vesículas primárias', 17, "lâmina 33 (p. 17)", itens=['L17']),
 au('linhagem-neural', 'Each step narrows cell fate: the epiblast gives ectoderm, the ectoderm over the notochord becomes {{c1::neuroectoderm}}, and this gives the <b>neural progenitors</b>',
    'R-detalhe', A_, 'epiblasto → ectoderma → neuroectoderma → progenitores', 21, "lâmina 41 (p. 21); monitoria p. 5",
    extra='The rest of the ectoderm stays as surface ectoderm and forms the epidermis.', itens=['L21', 'M5'], lacuna=LAC_),
 ak('medula', 1405189748896, 'A-aula', A_, 'tubo neural → medula', 17, "lâmina 33 (p. 17)", itens=['L17', 'L11']),
 ak('retina', 1489112920379, 'R-detalhe', A_, 'tubo neural → retina', 21, "lâmina 42 (p. 21)", itens=['L21']),
 # B3 — crista neural, domínios e somitos
 ak('crista-fusao', 1479351752030, 'V-pilar', A_, 'crista neural na fusão das pregas', 18, "lâmina 35 (p. 18); Liao p. 47", itens=['L18', 'M7']),
 au('crista-emt', 'Neural crest cells at the edges of the neural folds lose their {{c1::cell junctions}} in an <b>epithelial-mesenchymal transition</b>, so they can leave the tube and migrate',
    'A-aula', A_, 'EMT da crista', 18, "lâmina 35 (p. 18); monitoria p. 4",
    extra='They migrate from the back toward ventrolateral regions, while the lateral folding goes on.' + IMG('s19b'), itens=['L18', 'L19', 'M4'], lacuna=LAC_),
 au('crista-divisoes', 'Because a crest cell fate depends on where along the axis it arises, the neural crest is grouped from head to tail into cranial, {{c1::vagal}}, trunk and lumbosacral <b>divisions</b>',
    'R-detalhe', A_, 'quatro divisões da crista', 19, "lâmina 38 (p. 19); monitoria p. 4", itens=['L19', 'M4'], lacuna=LAC_),
 au('crista-multipotente', 'Neural crest derivatives turn up all over the body because the crest is a <b>migratory</b> population of {{c1::multipotent}} cells',
    'A-aula', A_, 'crista multipotente e migratória', 20, "monitoria p. 5; Liao p. 47",
    extra='Vessel endothelium, even in the aortic arches, comes from mesoderm, not from the crest.<br>The slide lists it under the cardiac crest, but the crest gives the wall around it.', itens=['M4', 'L20', 'M7'], lacuna=LAC_),
 au('crista-regioes', ORG('<b>Neural crest</b>, region by its derivatives:<br><br>Face bones and cartilage, middle ear ossicles, odontoblasts: {{c1::cranial}}<br>Adrenal medulla, ganglia of the body wall and limbs: {{c1::trunk}}<br>Aorticopulmonary septum and great artery walls: {{c1::cardiac}}'),
    'V-pilar', A_, 'derivados por região da crista', 20, "lâmina 39 (p. 20); monitoria p. 4-5",
    extra='Melanocytes, peripheral glia and the pia and arachnoid come from both cranial and trunk crest.', itens=['L20', 'M4', 'M10'], organizador=True, lacuna=LAC_),
 ak('snp', 1479351723039, 'A-aula', A_, 'crista → neurônios do SNP', 20, "lâmina 39 (p. 20); resumo parte II p. 2", itens=['L20', 'M10']),
 ak('schwann', 1479430541515, 'A-aula', A_, 'crista → células de Schwann', 20, "lâmina 39 (p. 20); resumo parte II p. 2", itens=['L20', 'M10']),
 ak('adrenal-medula', 1462391904909, 'A-aula', A_, 'crista → medula da adrenal', 20, "lâmina 39 (p. 20); resumo parte II p. 2", itens=['L20', 'M10']),
 ak('melanocitos', 1488680329479, 'A-aula', A_, 'crista → melanócitos', 20, "lâmina 39 (p. 20); resumo parte II p. 2", itens=['L20', 'M10']),
 ak('cranio-odonto', 1489112939263, 'A-aula', A_, 'crista → odontoblastos e ossos do crânio', 20, "lâmina 39 (p. 20)", itens=['L20']),
 ak('aracnoide', 1484101526896, 'R-detalhe', A_, 'crista → aracnoide', 20, "lâmina 39 (p. 20); resumo parte II p. 2", itens=['L20', 'M10']),
 ak('pia', 1484101529288, 'R-detalhe', A_, 'crista → pia-máter', 20, "lâmina 39 (p. 20); resumo parte II p. 2", itens=['L20', 'M10']),
 ak('arcos', 1489115563908, 'R-detalhe', A_, 'arcos faríngeos: mesoderma + crista', 20, "lâmina 39 (p. 20)", itens=['L20']),
 ak('septo-ap', 1472317734577, 'R-detalhe', A_, 'crista cardíaca e septo aorticopulmonar', 20, "lâmina 39 (p. 20); monitoria p. 5", itens=['L20', 'M4']),
 ak('hox', 1489112839753, 'A-aula', A_, 'domínios: genes HOX', 20, "lâmina 40 (p. 20); monitoria p. 5; Liao p. 48", itens=['L20', 'M5', 'M8']),
 au('somitos', 'Somites form from about day 20 as paired blocks of <b>paraxial mesoderm</b> beside the neural tube, which is why the vertebrae, ribs and back muscles they build are {{c1::segmented}}',
    'A-aula', A_, 'somitos segmentados', 31, "monitoria p. 5; resumo parte II p. 2; Liao p. 48",
    extra='About 3 pairs form per day, up to some 44 pairs.', itens=['M5', 'M11', 'M8', 'L22'], lacuna=LAC_),
 au('intermediario', "The <b>intermediate</b> mesoderm, the strip between the paraxial and the lateral plate mesoderm in the trunk, forms the {{c1::kidneys}} and the {{c1::gonads}}",
    'A-aula', A_, 'mesoderma intermediário → rins e gônadas', 31, "monitoria p. 5; Liao p. 48; resumo parte II p. 3 (falta do revisor)", extra="Paraxial mesoderm forms the somites, and the lateral plate forms vessels, blood and serosa.<br>The position beside the axis sets the destiny of each strip.", itens=['M5', 'M8', 'M11', 'L23', 'L36'], lacuna=LAC_),
 au('somito-partes', ORG('<b>Somite</b>, part by what it forms:<br><br>Vertebrae and ribs: {{c1::sclerotome}}<br>Skeletal muscle: {{c1::myotome}}<br>Dermis of the back: {{c1::dermatome}}'),
    'V-pilar', A_, 'esclerótomo, miótomo, dermátomo', 31, "resumo parte II p. 2; lâmina 61 (p. 31)",
    extra='Skeletal muscle thus comes from paraxial mesoderm.' + IMG('s31a'), itens=['M11', 'L31', 'M5'], organizador=True, lacuna=LAC_),
 # B4 — dobramento
 au('dobra-cc', 'In cephalocaudal folding the head and tail folds bend the flat disc {{c1::ventrally}}, turning it from a flat disc into a curved body inside the <b>amniotic cavity</b>',
    'V-pilar', A_, 'dobramento céfalo-caudal', 26, "lâminas 50-54 (p. 25-27); monitoria p. 6; Liao p. 49",
    extra='It happens at the same time as neural tube closure.<br>The amniotic cavity lies on the dorsal side, above the ectoderm.' + IMG('s27a'), itens=['L26', 'L27', 'L25', 'M6', 'M9'], lacuna=LAC_),
 au('dobra-lateral', 'In <b>lateral folding</b> the side edges of the disc meet at the ventral midline, which closes the body and turns the endoderm into the {{c1::gut tube}}',
    'V-pilar', A_, 'dobramento lateral e tubo endodérmico', 29, "lâminas 57-64 (p. 29-32); monitoria p. 6; Liao p. 49-50",
    extra='The endoderm ends up ventral to the mesoderm.<br>The gut tube runs from the future mouth to the future anus.' + IMG('s29b'), itens=['L29', 'L31', 'L32', 'M6', 'M9'], lacuna=LAC_),
 au('lateral-folhas', ORG('<b>Lateral plate mesoderm</b>, split by the coelom:<br><br>Sheet curving dorsally, under the ectoderm (body wall): {{c1::somatic}}<br>Sheet curving ventrally, around the gut (gut wall, heart): {{c1::splanchnic}}'),
    'A-aula', A_, 'mesoderma lateral somático × esplâncnico', 30, "lâmina 60 (p. 30); resumo parte II p. 2; Liao p. 48-49",
    extra='The space between the two sheets becomes the body cavities.<br>Each sheet also forms the serosa on its side, parietal or visceral.', itens=['L30', 'M11', 'M8', 'L37'], organizador=True, lacuna=LAC_),
 au('saco-vitelino', 'As lateral folding closes the endoderm into the primitive gut, the gut is pinched off from the {{c1::yolk sac}}, which then <b>regresses</b>',
    'R-detalhe', A_, 'tubo digestório se separa do saco vitelino', 32, "Liao p. 50; lâmina 63 (p. 32)", itens=['M9', 'L32'], lacuna=LAC_),
 au('membranas', 'Where no mesoderm grows between ectoderm and endoderm, the two layers form a membrane, the {{c1::buccopharyngeal}} at the head end and the {{c1::cloacal}} at the <b>tail end</b>',
    'A-aula', A_, 'membranas bucofaríngea e cloacal', 33, "lâmina 65 (p. 33); monitoria p. 6; resumo parte II p. 1",
    extra='The head-end site is the prechordal plate.<br>Both membranes later rupture, opening the mouth and the anus.' + IMG('s33a'), itens=['L33', 'M6', 'M9'], lacuna=LAC_),
 au('estomodeu', 'The buccopharyngeal membrane separates the gut from the {{c1::stomodeum}}, the <b>primitive mouth</b> lined by ectoderm, until it ruptures in week 4',
    'R-detalhe', A_, 'estomodeu', 33, "lâmina 66 (p. 33); Liao p. 50",
    extra='The cloacal membrane closes the tail end until about week 8.' + IMG('s33b'), itens=['L33', 'M9'], lacuna=LAC_),
 au('amnio', 'The <b>amnion</b>, already present above the ectoderm before gastrulation, expands as the body folds until the embryo floats in {{c1::amniotic fluid}}',
    'R-detalhe', A_, 'expansão do âmnio', 26, "monitoria p. 6; Liao p. 50; lâmina 51 (p. 26)", itens=['M6', 'M9', 'L26'], lacuna=LAC_),
 # 21/11 — revisão profunda (F-20261120-CLAUDE-11): faltas da auditoria, AnKing primeiro
 au('rp-bmp-inducao', 'The notochord secretes <b>noggin</b> and <b>chordin</b>, which <u>block</u> {{c1::BMP}}, so the ectoderm above it becomes neural plate instead of epidermis',
    'A-aula', A_, 'notocorda induz a placa bloqueando BMP', 12, "Langman p. 123-124 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>BMP (bone morphogenetic protein) = proteína morfogenética óssea<br><br>BMP4 is present in all ectoderm at gastrulation, and wherever it is left active the ectoderm becomes epidermis', itens=['RP2', 'L12'], lacuna=LAC_),
 ak('rp-encefalocele', 1526006393368, 'R-detalhe', A_, 'encefalocele', 17, "lâmina 34; resumo p. 4 (revisão profunda 21/11)", itens=['L17'],
    fields_override={'Text': 'What rare <i>neural tube defect</i> is characterized by <b>protrusion</b> of the brain and meninges through an <u>abnormal opening</u> in the skull?<br><br><div>{{c1::Encephalocele}}</div>'}),
 sh(1793889229412, 'azul', A_, 'prosencéfalo → telencéfalo e diencéfalo', 17, "NEBLI UC07 (revisão profunda 21/11)", itens=['L17']),
 au('rp-crista-borda', '<b>Neural crest</b> is specified where ectoderm receives {{c1::intermediate}} levels of <u>BMP</u>',
    'A-aula', A_, 'crista neural na borda da placa', 18, "lâmina 30; Origami p. 22; Langman p. 130 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>BMP (bone morphogenetic protein) = proteína morfogenética óssea<br>neural crest = crista neural<br><br>Neural plate gets almost no BMP and epidermis gets a lot, so the border between them, where the crest arises, gets the middle dose', itens=['RP1', 'L18'], lacuna=LAC_),
 sh(1792659592302, 'azul', A_, 'plexo mioentérico vem da crista', 19, "NEBLI UC08 (revisão profunda 21/11)", itens=['L19']),
 sh(1792659595175, 'azul', A_, 'Hirschsprung: falha da crista', 19, "NEBLI UC08 (revisão profunda 21/11)", itens=['L19']),
 sh(1794828445775, 'azul', A_, 'cromafins: neurônios simpáticos modificados', 19, "NEBLI UC07 (revisão profunda 21/11)", itens=['L19']),
 sh(1793889229411, 'azul', A_, 'crista = SNP, tubo = SNC', 20, "NEBLI UC07 (revisão profunda 21/11)", itens=['L20']),
 sh(1794495611132, 'azul', A_, 'leptomeninges da crista', 20, "NEBLI UC07 (revisão profunda 21/11)", itens=['L20']),
 sh(1794807694705, 'azul', A_, 'viscerocrânio e frontal da crista', 20, "NEBLI UC02 Anatomia (revisão profunda 21/11)", itens=['L20']),
 sh(1795148306684, 'azul', A_, 'micróglia do mesoderma', 20, "NEBLI UC02 Histologia (revisão profunda 21/11)", itens=['L20']),
 ak('rp-treacher-collins', 1489115689647, 'R-detalhe', A_, 'Treacher Collins por falha da crista', 20, "Origami p. 25 (revisão profunda 21/11)", itens=['RP1']),
 sh(1795108227827, 'azul', A_, 'mesoderma em faixas (aula 26)', 22, "Embriologia 26 (revisão profunda 21/11)", itens=['L22', 'L23']),
 sh(1795108227578, 'azul', A_, 'derivados dos folhetos (aula 26)', 22, "Embriologia 26 (revisão profunda 21/11)", itens=['L22']),
 sh(1794791972770, 'azul', A_, 'paraxial → ossos axiais, lateral → membros', 23, "NEBLI UC02 Anatomia (revisão profunda 21/11)", itens=['L23']),
 sh(1792337880167, 'azul', A_, 'dermátomo e inervação', 25, "NEBLI UC07 (revisão profunda 21/11)", itens=['L25']),
 sh(1792659585105, 'azul', A_, 'dobramento fecha o tubo endodérmico', 29, "NEBLI UC08 (revisão profunda 21/11)", itens=['L29']),
 ak('rp-dobra-lateral', 1482274990793, 'A-aula', A_, 'falha da dobra lateral: onfalocele e gastrosquise', 29, "lâmina 29; Langman p. 145 (revisão profunda 21/11)", itens=['L29']),
 ak('rp-dobra-rostral', 1482274996221, 'R-detalhe', A_, 'falha da dobra rostral: esterno', 29, "lâmina 29 (revisão profunda 21/11)", itens=['L29']),
 ak('rp-dobra-caudal', 1482274999896, 'R-detalhe', A_, 'falha da dobra caudal: extrofia vesical', 29, "lâmina 29 (revisão profunda 21/11)", itens=['L29']),
 sh(1792659587226, 'azul', A_, 'peritônio = mesoderma', 30, "NEBLI (revisão profunda 21/11)", itens=['L30', 'L37']),
 sh(1792659586974, 'azul', A_, 'parede do intestino = esplâncnico', 30, "NEBLI UC08 (revisão profunda 21/11)", itens=['L30', 'L36']),
 sh(1792659584852, 'azul', A_, 'epitélio do tubo = endoderma', 31, "NEBLI (revisão profunda 21/11)", itens=['L31']),
 sh(1792659593721, 'azul', A_, 'ducto vitelino', 32, "NEBLI UC08 (revisão profunda 21/11)", itens=['L32']),
]

for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções do revisor único, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v

finalizar(CARDS, HERE, BUSCA)

# sem figura repetida: cada figura do acervo num card só (preenchido após o build, se houver repetição)
REESCRITA_MOTIVOS_RP = {'rp-encefalocele': {'Text': 'negrito reduzido a protrusion (excesso de negrito; revisão profunda 21/11)'}}
STRIP_IMG = {"schwann": ["5e7935425475ab6f408aff5c5feec86d.webp"], "aracnoide": ["5e7935425475ab6f408aff5c5feec86d.webp"], "pia": ["5e7935425475ab6f408aff5c5feec86d.webp"], "arcos": ["5e7935425475ab6f408aff5c5feec86d.webp"], "medula": ["5e7935425475ab6f408aff5c5feec86d.webp"]}
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + LAC_ + "."
REESCRITA_MOTIVOS = {c["key"]: {"Extra": "créditos de imagem tirados do fim, largura responsiva e, quando a mesma figura se repetia em outros AnKing do deck, ela fica num card só (MEMORY §5); texto da frente igual ao original",
                                 "Text": "negrito/sublinhado tirado de dentro da lacuna quando havia (MODELOS-AUTORAL C1); palavras iguais"}
                     for c in CARDS if c["kind"] == "text"}
_SH = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
REESCRITA_MOTIVOS.update({c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"})
for _k, _v in REESCRITA_MOTIVOS_RP.items():
    REESCRITA_MOTIVOS[_k] = {**REESCRITA_MOTIVOS.get(_k, {}), **_v}
VERSO = {}
DUPLICACAO = {"rp-treacher-collins": "ganho: consequência da falha da crista nos arcos 1 e 2; crista-fusao cobra a origem", "folato-baixo": "ganho: associação clínica do folato baixo (HY 1), além do mecanismo da proteína ligadora no autoral folato", "fecha-semana4": "ganho: semana de fechamento", "retina": "ganho: outro derivado do tubo neural (retina), além da medula", "schwann": "ganho: glia periférica da crista, além dos neurônios do SNP", "adrenal-medula": "ganho: derivado endócrino da crista", "melanocitos": "ganho: derivado da pele vindo da crista", "cranio-odonto": "ganho: derivados da crista cranial", "aracnoide": "ganho: leptomeninge da crista", "pia": "ganho: a outra leptomeninge da crista", "crista-fusao": "ganho: momento em que a crista se forma (fusão das pregas)", "snp": "ganho: neurônios periféricos da crista, contra os centrais do tubo"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"u2em03-s27a2.png": "lâmina 53: dois painéis do dobramento com prega cranial e caudal (recorte da s27a)", "u2em03-s16a2.png": "lâmina 31: placa, sulco e tubo neural (recorte sem a microscopia e a moldura)", "u2em03-s31a2.png": "lâmina 61: corte com esclerótomo, dermátomo e miótomo do somito (painel D)", "u2em03-s33a2.png": "lâmina 65: disco com as duas áreas sem mesoderma, bucofaríngea e cloacal", "u2em03-s13b.png": "lâmina 26: notocorda induzindo a placa neural, em três estágios", "u2em03-s16a.png": "lâmina 31: esquemas e cortes da placa ao tubo neural", "u2em03-s17b.png": "lâmina 34: embrião em vista dorsal com neuroporos cranial e caudal, pregas e sulco neural", "u2em03-s17c.png": "lâmina 34: embriões normal, com anencefalia e com espinha bífida", "u2em03-s27c.png": "lâmina 53 (terceiro painel): embrião dobrado com cavidade amniótica e saco vitelino", "u2em03-s19b.png": "lâmina 38: migração da crista neural do dorso para a região ventrolateral", "u2em03-s27a.png": "lâmina 53: dobramento céfalo-caudal em corte sagital com pregas cranial e caudal", "u2em03-s29b.png": "lâmina 58: dobramento lateral em corte transversal com pregas laterais", "u2em03-s31a.png": "lâmina 61: cortes com somito, esclerótomo, miótomo, mesoderma somático e esplâncnico", "u2em03-s33a.png": "lâmina 65: disco sem mesoderma na placa precordal e na região cloacal", "u2em03-s33b.png": "lâmina 66: estomodeu e membrana bucofaríngea em corte sagital"}
REVISAO = {}
_V = [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]
ESCOPO = {"objetivo": "como a notocorda induz o sistema nervoso, como o tubo neural fecha, o que a crista neural forma e como o dobramento faz do disco um corpo com tubo digestório", "centrais": [["núcleo: notocorda, placa e tubo neural, crista neural, somitos, dobramentos"] + _V], "exemplos": [], "outras_aulas": ["Embriologia II (gastrulação e folhetos)", "neuroanatomia da UC07 (vesículas secundárias, defeitos)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
