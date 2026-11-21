# Especificação — 26 Embriologia II Implantação e gastrulação (UC02 P3, Embriologia; lâminas de gastrulação da aula da Profa. Marilene). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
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
RUN_ID = "uc02-em02-20261119a"
SHORT = "u2em02"
LESSON = "2026-uc02-embriologia-02-implantacao-gastrulacao"
DECK = "NEBLI::UC02::P3::Embriologia::26 Implantação e gastrulação"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 19/11/2026"
_FIG = ("l04", "s06b", "s07b", "s08a", "s09a", "s23", "s35", "liao37", "liao40")
MEDIA = {f"u2em02-{k}.png": f"img/u2em02-{k}.png" for k in _FIG}
IMG = lambda k: f'<br><br><img src="u2em02-{k}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (19/11/2026): seções do recurso do tema lidas inteiras (B&B Germ Layers e Embryogenesis; Bootcamp Germ Layers; First Aid Early fetal development e Placenta; busca/secoes); palavra no NEBLI vivo (germ layer, endoderm, mesoderm, ectoderm, trophoblast, implantation, primitive streak); significado. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-u2em02"
LAC_ = ("busquei nas seções de folhetos, embriogênese e placenta do AnKing (B&B, Bootcamp, First Aid), em Referências Externas e no NEBLI vivo; nenhum card cobra esta relação do item")
M_ = "AnKing-MCAT"

CARDS = [
 # B1 — implantação
 au('decidua', 'Under <b>progesterone</b> from the corpus luteum, endometrial stromal cells turn into {{c1::decidual}} cells, making the endometrium receptive for only a short window',
    'A-aula', A_, 'decidualização e janela', 9, "Liao p. 33-35; P4 histologia p. 3",
    extra='Human implantation is interstitial: the embryo ends up fully buried in the endometrium.<br>The receptive window is a state of the endometrium, not of the embryo.', itens=['M5', 'M13', 'M9'], lacuna=LAC_),
 au('fases-implantacao', ORG('<b>Implantation</b>, in order:<br><br>Blastocyst and endometrium exchange signals at a distance: {{c1::apposition}}<br>Matching ligands and receptors bind the trophoblast to the epithelium: {{c1::adhesion}}<br>Trophoblast pushes into the endometrial stroma: {{c1::invasion}}'),
    'A-aula', A_, 'aposição, adesão, invasão', 9, "Liao p. 36-38; monitoria (A)",
    extra='The molecular dialogue starts before contact, during apposition.' + IMG('liao37'), itens=['M6', 'M9', 'M12'], organizador=True, lacuna=LAC_),
 au('trofoblasto', 'After the blastocyst adheres, the <b>trophoblast</b> splits into a dividing inner layer and an outer multinucleated, invasive layer formed by cell fusion, the {{c1::syncytiotrophoblast}}',
    'A-aula', A_, 'cito × sinciciotrofoblasto', 9, "Liao p. 37-38; P4 composta p. 9 e 13; P4 histologia p. 10 e 12",
    extra='The inner cytotrophoblast keeps dividing and feeds new cells into the syncytium.', itens=['M6', 'M12', 'M13'], lacuna=LAC_),
 au('intersticial', 'Because the syncytiotrophoblast invades the stroma until the endometrium closes over it, the human embryo ends up fully buried, which is called {{c1::interstitial}} <b>implantation</b>',
    'A-aula', A_, 'implantação intersticial', 9, "Liao p. 33-35; P4 histologia p. 3 (falta do Revisor Mestre)", extra='The receptive window is timed with the blastocyst hatching from the zona pellucida.', itens=['M5', 'M12'], lacuna=LAC_),
 au('citotrofoblasto', 'The inner trophoblast layer keeps <b>dividing</b> and feeds new cells into the syncytium, so it is called the {{c1::cytotrophoblast}}',
    'A-aula', A_, 'citotrofoblasto como fonte do sincício', 9, "Liao p. 37; P4 histologia p. 12 (falta do Revisor Mestre)", extra='Its cells fuse to form the syncytiotrophoblast, which cannot divide.', itens=['M6', 'M13'], lacuna=LAC_),
 ak('hcg-ak', 1462995864227, 'V-prova', A_, 'hCG mantém o corpo lúteo', 9, "Liao p. 39; P4 composta p. 9; P4 histologia p. 10", itens=['M7', 'M12', 'M13'],
    fields_override={'Extra': 'It acts like LH, so the corpus luteum keeps making progesterone and menstruation does not start<br><br>Syncytiotrophoblasts are derived from trophoblasts<br><br>Placental implantation site (clusters of trophoblasts and syncytiotrophoblasts in superficial layers of myometrium)<br><img style="width:100%;max-width:700px;height:auto" src="189560e8218fc26664530db91eca1809.webp">'}),
 au('bilaminar', "<div data-nebli-organizacao=\"true\"><b>Bilaminar disc</b> and what lies around it:<br><br>Cavity that opens above the epiblast: {{c1::amniotic}}<br>Cavity lined by the hypoblast below the disc: {{c1::yolk sac}}<br>Trophoblast plus extraembryonic mesoderm: {{c1::chorion}}</div>",
    'A-aula', A_, 'disco bilaminar: âmnio, saco vitelino, cório', 9, "lâmina 17; Liao p. 38; monitoria (A); P4 histologia p. 10 (falta do revisor)", extra="The amnion lets the embryo grow in an aqueous medium<br>In mammals the yolk sac has no nutritive role because the mother feeds the embryo<br><br><img src=\"u2em02-s09a.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L9', 'M6', 'M9', 'M13'], organizador=True, lacuna=LAC_),
 au('interviloso', "The <b>syncytiotrophoblast</b> erodes maternal capillaries, so maternal blood fills its lacunae, which become the {{c1::intervillous}} space",
    'A-aula', A_, 'lacunas e espaço interviloso', 9, "Liao p. 39; P4 histologia p. 10 (falta do revisor)", extra="Lacunae merge as the syncytium grows, linking maternal blood flow to the embryo<br>This enlarges the surface for exchange and signaling", itens=['M7', 'M13'], lacuna=LAC_),
 au('vilosidades', ORG('<b>Chorionic villi</b>, by what fills them:<br><br>Cytotrophoblast core only: {{c1::primary}}<br>Extraembryonic mesoderm grows in: {{c1::secondary}}<br>Blood vessels form inside: {{c1::tertiary}}'),
    'A-aula', A_, 'vilosidades primárias, secundárias, terciárias', 9, "resumo parte II p. 1; Liao p. 40",
    extra='Villi that reach the decidua and attach become anchoring villi.<br>The vessels later join the umbilical cord.', itens=['M10', 'M7', 'M9'], organizador=True, lacuna=LAC_),
 # B2 — gastrulação
 au('wolpert', '<b>Gastrulation</b> is called the most important event of your life because it turns the cells of the embryonic disc into a body plan with three germ layers and {{c1::axes}}',
    'A-aula', A_, 'por que a gastrulação importa', 1, "lâminas 1 e 2; monitoria p. 1",
    extra='Lewis Wolpert put it above birth, marriage and death.', itens=['L1', 'L2', 'M1'], lacuna=LAC_),
 au('dentro-fora', 'During <b>gastrulation</b> the precursors of endoderm and mesoderm move inside the embryo, while those of skin and nervous system stay on the {{c1::surface}}',
    'A-aula', A_, 'quem entra e quem fica', 2, "lâmina 2; monitoria p. 1",
    extra='Cell position, set by migration and signaling, decides cell fate.', itens=['L2', 'M1'], lacuna=LAC_),
 au('eventos', ORG('<b>Gastrulation</b>, what starts in it:<br><br>Groove in the epiblast where cells move in: {{c1::primitive streak}}<br>Axial rod that later induces the neural plate: {{c1::notochord}}<br>The three germ layers and the body {{c1::axes}}'),
    'A-aula', A_, 'eventos da gastrulação', 3, "lâminas 3 e 4; monitoria p. 3",
    extra='It is followed by neurulation, body folding, closure of the endoderm tube and expansion of the amnion.', itens=['L3', 'L4', 'M4'], organizador=True, lacuna=LAC_),
 au('epiblasto', 'All three germ layers of the embryo come from the {{c1::epiblast}}, while the <b>hypoblast</b> is pushed aside to form extraembryonic tissue such as the yolk sac',
    'V-pilar', A_, 'epiblasto forma os três folhetos', 6, "lâminas 6 e 8; monitoria p. 2; Liao p. 43",
    extra='Endoderm replaces the hypoblast in the lower layer.', itens=['L6', 'L8', 'M3', 'M8'], lacuna=LAC_),
 au('epiblasto-folhetos', 'All three germ layers of the embryo derive from the {{c1::epiblast}}, because only its cells pass through the <b>primitive streak</b>, while the hypoblast forms only extraembryonic tissue',
    'V-pilar', A_, 'epiblasto forma os três folhetos', 6, "lâmina 6; monitoria p. 2 (falta do Revisor Mestre)", extra='The hypoblast is pushed aside and ends up lining the yolk sac.', itens=['L6', 'M3'], lacuna=LAC_),
 au('linha-primitiva', 'Epiblast cells enter the embryo through a groove on its surface, the {{c1::primitive streak}}, whose anterior end is the <b>primitive node</b>',
    'V-pilar', A_, 'linha e nó primitivos', 7, "lâmina 7; monitoria p. 2; Liao p. 43",
    extra='The streak sets the head-to-tail axis.<br>Cells passing through it change from epithelial to mesenchymal.', itens=['L7', 'M3', 'M8', 'M10'], lacuna=LAC_),
 au('folhetos-posicao', ORG('<b>Epiblast cells</b>, layer by where they end up:<br><br>Stay on the surface: {{c1::ectoderm}}<br>Settle in the space between the two layers: {{c1::mesoderm}}<br>Replace the hypoblast below: {{c1::endoderm}}'),
    'V-pilar', A_, 'folheto pela posição', 8, "lâminas 8 e 9; monitoria p. 2; P4 composta p. 2",
    extra='The amniotic cavity lies above the epiblast and the yolk sac below the hypoblast.', itens=['L8', 'L9', 'M3', 'M11'], organizador=True, lacuna=LAC_),
 au('movimentos', '<b>Gastrulating cells</b> change shape and position by coordinated movements such as ingression, invagination and convergent {{c1::extension}}',
    'R-detalhe', A_, 'movimentos da gastrulação', 3, "lâmina 3; monitoria p. 2-3",
    extra='Involution, epiboly and intercalation are the other movements listed.', itens=['L3', 'M4'], lacuna=LAC_),
 # B3 — derivados
 au('derivados', ORG('<b>Germ layer</b> by its main derivatives:<br><br>Epidermis, nervous system and neural crest: {{c1::ectoderm}}<br>Muscle, bone, kidneys, blood and vessels: {{c1::mesoderm}}<br>Lining of the gut and respiratory tubes: {{c1::endoderm}}'),
    'V-pilar', A_, 'derivados dos folhetos', 22, "monitoria p. 1-2; Liao p. 44; P4 composta p. 1; banco q-0271",
    extra='Skeletal muscle comes from mesoderm, not ectoderm, even though nerves drive it.' + IMG('s35'), itens=['M2', 'M8', 'M11', 'M14', 'L35'], organizador=True, lacuna=LAC_),
 au('mesoderma-faixas', ORG('<b>Mesoderm</b>, from the midline outward:<br><br>Somites, giving vertebrae, ribs, skeletal muscle and dermis: {{c1::paraxial}}<br>Kidneys and gonads: {{c1::intermediate}}<br>Vessels, blood, serous linings and extraembryonic membranes: {{c1::lateral plate}}'),
    'A-aula', A_, 'subdivisões do mesoderma', 22, "lâminas 22, 23, 36 e 37",
    extra='The notochord is the axial mesoderm in the very midline.<br>The lateral plate splits into a somatic and a visceral layer.' + IMG('s23'), itens=['L22', 'L23', 'L36', 'L37'], organizador=True, lacuna=LAC_),
 ak('endoderma-resp', 1405189766131, 'A-aula', A_, 'epitélio respiratório do endoderma', 22, "monitoria p. 2", itens=['M2']),
 sh(1792659584852, 'azul', A_, 'endoderma: epitélio do tubo e órgãos', 22, "monitoria p. 2 (NEBLI UC08)", itens=['M2', 'M11']),
 ak('meso-musculo', 1489112954716, 'A-aula', A_, 'mesoderma: músculo, osso, conjuntivo', 23, "lâmina 23; q-0271", itens=['L23', 'M14']),
 ak('meso-rim', 1489112976992, 'A-aula', A_, 'mesoderma: rins', 23, "lâmina 23", itens=['L23']),
 ak('meso-gonadas', 1489112958770, 'A-aula', A_, 'mesoderma: gônadas', 23, "lâmina 23", itens=['L23']),
 ak('meso-sangue', 1489112961336, 'A-aula', A_, 'mesoderma: sangue e linfáticos', 23, "lâmina 23", itens=['L23']),
 sh(1792659587226, 'rosa', A_, 'mesoderma: peritônio', 23, "lâmina 23 (NEBLI UC08)", itens=['L23']),
 ak('mesenquima', 1516246417073, 'R-detalhe', A_, 'mesênquima: conjuntivo embrionário', 23, "Liao p. 43", itens=['M8']),
 ak('ecto-glandulas', 1489112912399, 'A-aula', A_, 'ectoderma de superfície: glândulas', 22, "monitoria p. 1", itens=['M2']),
 ak('ecto-cristalino', 1489112908133, 'R-detalhe', A_, 'ectoderma de superfície: cristalino', 22, "resumo parte II", itens=['M2']),
 ak('endo-paratireoide', 1489112985969, 'R-detalhe', A_, 'endoderma: paratireoide', 22, "monitoria p. 2", itens=['M2'],
    fields_override={'Text': '<div>What is the <u>embryonic origin</u> of the <b>parathyroid gland</b>? </div><br><div>{{c1::Endo::Endo/Meso/Ecto}}derm<br></div>', 'Extra': 'Parathyroids bud from the endoderm lining the <b>3rd and 4th pharyngeal pouches</b><br>Parafollicular C cells are classically listed as neural crest derivatives<br><div><u>Note</u>: embryonic origin of <b>parafollicular C cells</b> has come into question over last couple years; consensus is that it is most likely <u>endoderm</u> rather than neural crest</div>'}),
 ak('timo-linfocitos', 1486952569377, 'V-hy', A_, 'mesoderma: linfócitos do timo', 23, "lâmina 23", itens=['L23']),
 ak('endo-timo', 1489112989862, 'A-aula', A_, 'endoderma: timo', 22, "monitoria p. 2", itens=['M2']),
 ak('meso-traqueia', 1582230503797, 'A-aula', A_, 'mesoderma: cartilagem traqueal', 23, "lâmina 23", itens=['L23']),
 # 21/11 — revisão profunda (F-20261120-CLAUDE-11): faltas da auditoria, AnKing primeiro
 ak('rp-endometrio-razao', 1462995851227, 'R-detalhe', A_, 'janela: razão estrogênio/progesterona', 1, "Liao p. 33-35 (revisão profunda 21/11)", itens=['M5']),
 ak('rp-fase-lutea', 1462992986086, 'R-detalhe', A_, 'implantação na fase lútea', 1, "Liao p. 33-35 (revisão profunda 21/11)", itens=['M5']),
 ak('rp-progesterona-glandulas', 1462989781672, 'R-detalhe', A_, 'progesterona estimula as glândulas', 1, "Liao p. 33-35 (revisão profunda 21/11)", itens=['M5']),
 ak('rp-implantacao-d6', 1462995840692, 'A-aula', A_, 'implantação no dia 6', 1, "resumo II p. 1; Liao p. 33 (revisão profunda 21/11)", itens=['M5', 'M10']),
 au('rp-adesao-passos', 'To adhere to the uterine epithelium the blastocyst is caught <u>weakly</u> by {{c1::selectins}}, then held <u>firmly</u> by <b>integrins</b>',
    'A-aula', A_, 'adesão: selectinas e integrinas', 1, "Origami p. 10; Langman p. 84 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>selectins = selectinas<br>integrins = integrinas<br><br>The blastocyst first lowers local mucin, and uterine pinopodes widen the contact surface', itens=['RP1'], lacuna=LAC_),
 ak('rp-hcg-d8', 1405189647980, 'A-aula', A_, 'hCG detectável no dia 8', 3, "Liao p. 39 (revisão profunda 21/11)", itens=['M7']),
 ak('rp-hcg-lh', 1462995967981, 'A-aula', A_, 'hCG age como LH no corpo lúteo', 3, "Liao p. 39; Junqueira p. 457 (revisão profunda 21/11)", itens=['M7']),
 ak('rp-hcg-alfa', 1461871685256, 'R-detalhe', A_, 'hCG com a mesma cadeia alfa do LH', 3, "Liao p. 39 (revisão profunda 21/11)", itens=['M7'],
    fields_override={'Text': 'The placental hormone that shares an identical <u>alpha</u> chain with <b>LH</b>, <b>FSH</b> and <b>TSH</b> is {{c1::hCG}}', 'Extra': '<b>Em português</b><br>hCG (human chorionic gonadotropin) = gonadotrofina coriônica humana<br><br>Pregnancy tests measure its beta chain, because the alpha chain is the same as in LH, FSH and TSH'}),
 au('rp-ancoragem', 'Villi whose <b>cytotrophoblast</b> breaks through the syncytium and grows into the <u>decidua</u> are the {{c1::anchoring}} villi',
    'R-detalhe', A_, 'vilosidades de ancoragem', 4, "Langman p. 117; Liao p. 40 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>anchoring villi = vilosidades de ancoragem<br><br>This cytotrophoblast fastens the chorion to the decidua, and free villi branching from them exchange nutrients', itens=['M7'], lacuna=LAC_),
 ak('rp-bilaminar-s2', 1489112866359, 'A-aula', A_, 'disco bilaminar na semana 2', 6, "resumo parte I p. 6 (revisão profunda 21/11)", itens=['RP4', 'L6'],
    fields_override={'Text': '<div>Within which <u>week of embryogenesis</u> does the <b>bilaminar disc</b> (epiblast, hypoblast) form? </div><br><div>{{c1::Week 2}}</div>'}),
 au('rp-icm-camadas', 'The inner cell mass splits in two: <b>columnar</b> cells facing the amniotic cavity form the {{c1::epiblast}}, and <u>cuboidal</u> cells facing the blastocyst cavity form the {{c1::hypoblast}}',
    'A-aula', A_, 'epiblasto e hipoblasto', 6, "aula TA p. 11-13; Langman p. 93 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>epiblast = epiblasto<br>hypoblast = hipoblasto<br><br>The amniotic cavity opens inside the epiblast around day 8', itens=['RP2', 'L6'], lacuna=LAC_),
 ak('rp-alantoide', 1463526248482, 'R-detalhe', A_, 'alantoide', 7, "Langman p. 117 (revisão profunda 21/11)", itens=['RP4']),
 ak('rp-trilaminar-s3', 1489112870762, 'A-aula', A_, 'disco trilaminar na semana 3', 8, "P4 composta (revisão profunda 21/11)", itens=['M11', 'L8'],
    fields_override={'Text': '<div>Within which <u>week of embryogenesis</u> does the <b>trilaminar disc</b> (endoderm, mesoderm, ectoderm) form? </div><br><div>{{c1::Week 3}}</div>'}),
 ak('rp-linha-s3', 1405189616150, 'A-aula', A_, 'linha primitiva na semana 3', 8, "Langman p. 105 (revisão profunda 21/11)", itens=['L8']),
 sh(1792659584599, 'azul', A_, 'gastrulação na semana 3', 8, "NEBLI UC08 (revisão profunda 21/11)", itens=['L8']),
 au('rp-emt-fgf8', 'Cells of the <b>primitive streak</b> secrete {{c1::FGF8}}, which lowers <u>E-cadherin</u> so epiblast cells <u>detach</u> and ingress',
    'A-aula', A_, 'FGF8 e EMT na linha primitiva', 9, "aula TA p. 16-17; Langman p. 105 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>FGF8 (fibroblast growth factor 8) = fator de crescimento de fibroblastos 8<br><br>Epithelial-to-mesenchymal transition also needs proteases and a remodeled cytoskeleton', itens=['RP3', 'L9'], lacuna=LAC_),
 sh(1794420133581, 'azul', A_, 'E-caderina e invasão', 9, "NEBLI UC03 Patologia (revisão profunda 21/11)", itens=['RP3']),
 sh(1794420134078, 'azul', A_, 'metaloproteases e invasão', 9, "NEBLI UC03 Patologia (revisão profunda 21/11)", itens=['RP3']),
 au('rp-nodal-cilios', '<b>Nodal</b> on the <u>left</u> side switches on the master gene {{c1::PITX2}}, which sets left-sided organ identity',
    'A-aula', A_, 'cílios do nó e eixo esquerda-direita', 9, "Langman p. 112; resumo II p. 1 (revisão profunda 21/11)",
    extra='PITX2 is paired-like homeodomain 2, a transcription factor<br>Cilia in the node beat fluid leftward, which helps concentrate Nodal on the left', itens=['L1', 'L3'], lacuna=LAC_),
 ak('rp-dineina-dextro', 1472317574681, 'R-detalhe', A_, 'dineína e dextrocardia', 9, "Langman p. 112 (revisão profunda 21/11)", itens=['L3']),
 ak('rp-kartagener', 1468250126050, 'R-detalhe', A_, 'Kartagener', 9, "Langman p. 112 (revisão profunda 21/11)", itens=['L3']),
 au('rp-teratoma', 'Cells of the <b>primitive streak</b> that persist in the <u>sacral</u> region can give a tumor with tissues from all three layers, the sacrococcygeal {{c1::teratoma}}',
    'R-detalhe', A_, 'teratoma sacrococcígeo', 9, "Langman p. 114; resumo II p. 1 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>sacrococcygeal teratoma = teratoma sacrococcígeo<br><br>The streak keeps supplying cells caudally until the end of week 4', itens=['L7'], lacuna=LAC_),
]

for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções do revisor único, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v

finalizar(CARDS, HERE, BUSCA)

# sem figura repetida: cada figura do acervo num card só (preenchido após o build, se houver repetição)
STRIP_IMG = {}
REESCRITA_MOTIVOS_RP = {'hcg-ak': {'Extra': 'linha NEBLI acima do Extra original: hCG age como LH no corpo lúteo (revisão profunda 21/11)'}, 'rp-hcg-alfa': {'Text': 'frente refeita sem a expansão ao lado da sigla, que dava a resposta (revisão profunda 21/11)', 'Extra': 'verso com o nome por extenso e o porquê do teste de gravidez medir a cadeia beta (revisão profunda 21/11)'}, 'rp-bilaminar-s2': {'Text': 'lacuna reduzida à semana; o número de camadas sai da lacuna (revisão profunda 21/11)'}, 'rp-trilaminar-s3': {'Text': 'lacuna reduzida à semana; o número de camadas sai da lacuna (revisão profunda 21/11)'}, 'endo-paratireoide': {'Extra': 'linha NEBLI: a aula põe as células C na crista neural; original preservado abaixo (revisão profunda 21/11)'}}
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
DUPLICACAO = {"rp-linha-s3": "ganho: a linha primitiva aparece na semana 3; rp-trilaminar-s3 cobra o disco de três camadas na mesma semana", "meso-rim": "ganho: outro derivado do mesoderma (rins)", "meso-gonadas": "ganho: outro derivado do mesoderma (gônadas)", "meso-sangue": "ganho: outro derivado do mesoderma (sangue e linfáticos)", "meso-traqueia": "ganho: outro derivado do mesoderma (cartilagem traqueal), que confunde por ser do tubo respiratório", "derivados": "ganho: folheto pelo destino (derivados); folhetos-posicao cobra o folheto pela posição final da célula", "ecto-cristalino": "ganho: outro derivado (cristalino) do ectoderma de superfície; ecto-glandulas cobra glândulas", "endo-timo": "ganho: outro derivado (timo) do endoderma; endo-paratireoide cobra a paratireoide"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"u2em02-l04.png": "lâmina 4: painel Folhetos embrionários com os derivados de ecto, meso e endoderma (recorte só do painel)", "u2em02-s06b.png": "lâmina 12: disco em 3D com linha e nó primitivos e células migrando", "u2em02-s07b.png": "lâmina 14: movimentos celulares e célula em garrafa na gastrulação", "u2em02-s08a.png": "lâminas 15: epiblasto e hipoblasto e, abaixo, ectoderma, mesoderma e endoderma em microscopia", "u2em02-s09a.png": "lâmina 17: disco bilaminar com âmnio acima do epiblasto e saco vitelino abaixo do hipoblasto", "u2em02-liao37.png": "Liao p. 37: adesão e invasão do trofoblasto com sinciciotrofoblasto, âmnio e cavidade amniótica", "u2em02-liao40.png": "Liao p. 40: vilosidades primária e secundária e histologia com espaço interviloso", "u2em02-s23.png": "lâmina 45: corte do embrião e esquema com mesoderma intermediário, paraxial, lateral e notocorda e seus derivados", "u2em02-s35.png": "lâmina 69: modelo de origami com ectoderma azul, mesoderma vermelho e endoderma amarelo"}
REVISAO = {}
_V = [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]
ESCOPO = {"objetivo": "como o embrião implanta e como a gastrulação forma os três folhetos e seus derivados", "centrais": [["núcleo: implantação, trofoblasto, linha primitiva, folhetos, mesoderma"] + _V], "exemplos": [], "outras_aulas": ["Embriologia I", "Embriologia III (neurulação)", "histologia e anatomia dos órgãos"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
