# Especificação — 19 Funções de depuração e seus distúrbios (UC02 P3, Bioquímica; 57 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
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
RUN_ID = "uc02-bq03-20261117a"
SHORT = "u2bq03"
LESSON = "2026-uc02-bioquimica-03-funcoes-depuracao"
DECK = "NEBLI::UC02::P3::Bioquímica::19 Funções de depuração"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 17/11/2026"
_FIG = ("s22", "s33")
MEDIA = {f"u2bq03-{k}.png": f"img/u2bq03-{k}.png" for k in _FIG}
MEDIA.update({"u2bq25-s15.png": "img/u2bq25-s15.png", "u2bq25-s55.png": "img/u2bq25-s55.png"})  # revisão profunda 20/11
IMG = lambda k: f'<br><br><img src="u2bq03-{k}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (17/11/2026): seções do recurso do tema lidas inteiras (B&B Clearance, Bootcamp Clearance, First Aid Renal clearance e Pharmacokinetics Clearance; busca/secoes); palavra no NEBLI vivo (clearance, creatinine, cópias por tag); significado nos acervos. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-u2bq02"
LAC_ = ("busquei em AnKing (seções de clearance renal e farmacocinética), AnKing-MCAT e Referências Externas (clearance, depuração, GFR, creatinine, PAH, steady state) e no NEBLI vivo (UC19 Farmacocinética I); nenhum card cobra esta relação do item")
M_ = "AnKing-MCAT"

CARDS = [
 au('orgao-retido', ORG('<b>Retained solute</b> points to the clearing organ that failed:<br><br>Urea and creatinine: {{c1::kidneys}}<br>Ammonia and heme breakdown products: {{c1::liver}}<br>CO2: {{c1::lungs}}'),
    'V-pilar', A_, 'órgão que depura cada substância', 13, "lâminas 3, 11, 13 e 14",
    extra='Glucose is cleared by muscle, liver and fat cells, which need insulin to take it up.<br>The kidneys also clear creatinine, sodium, potassium, phosphate and drugs.',
    itens=['L13', 'L14', 'L3', 'L11', 'L2'], organizador=True, lacuna=LAC_),
 au('definicao', 'An organ\'s <b>clearance</b> cannot be the mass it removes, because that rises with plasma concentration; it is that mass divided by the concentration, a {{c1::volume}} of plasma cleared per minute',
    'V-pilar', A_, 'clearance = MR/P, volume por tempo', 23, "lâminas 15, 16, 17, 20, 23 e 24; Berne & Levy cap. 32",
    extra='mg/min divided by mg/mL gives mL/min.<br>Like the river example: what counts is how much water is left clean, not how much dirt was taken.',
    itens=['L15', 'L16', 'L17', 'L20', 'L23', 'L24', 'M1', 'L30'], lacuna=LAC_),
 au('inclinacao', 'On a plot of <b>mass removed</b> against plasma concentration, clearance is the {{c1::slope}} of the line, so a more efficient organ removes more at the same concentration',
    'A-aula', A_, 'clearance como inclinação', 22, "lâminas 21 e 22",
    extra='The slope does not change with concentration, which is why it measures the organ itself.' + IMG('s22'),
    itens=['L22', 'L21'], lacuna=LAC_),
 sh(1794508481662, 'verde', A_, 'clearance renal: volume de plasma limpo por tempo', 24, "lâmina 24 (NEBLI UC19 Farmacocinética I)", itens=['L24', 'M1']),
 sh(1794508480409, 'azul', A_, 'clearance de fármaco = eliminação / concentração', 30, "lâminas 23 e 30 (NEBLI UC19)", itens=['L23', 'L30']),
 au('volume-distribuicao', 'A solute\'s <b>plasma concentration</b> falls faster the higher its clearance and slower the larger its {{c1::volume of distribution}}, because the same removal is spread over more fluid',
    'A-aula', A_, 'queda depende de CLR e volume', 29, "lâminas 25 e 29",
    extra='This is why clearance must match the size of what is being cleaned.', itens=['L29', 'L25'], lacuna=LAC_),
 au('clearances-tipicos', ORG('<b>Typical clearances</b>, organ and solute:<br><br>Ammonia, by the liver: about {{c1::700}} mL/min<br>CO2, by the lungs: about {{c1::500}} mL/min<br>Creatinine, by the kidneys: about {{c1::120}} mL/min'),
    'R-detalhe', A_, 'valores de clearance por órgão', 31, "lâmina 31",
    extra='Plasma flow is about 3,000 mL/min, so ammonia clearance is about 23% of it.<br>Urea is about 40 mL/min and sodium almost zero.', itens=['L31'], organizador=True, lacuna=LAC_),
 au('estacionario', 'In a <b>steady state</b> the mass removed equals the mass produced, so plasma concentration equals production divided by clearance and {{c1::doubles}} when clearance halves',
    'V-pilar', A_, 'P = produção/clearance', 33, "lâminas 32, 33, 44 e 45",
    extra='The curve is a hyperbola, so late losses of clearance raise the concentration steeply.' + IMG('s33'),
    itens=['L32', 'L33', 'L44', 'L45'], lacuna=LAC_),
 ak('gfr-creatinina', 1525565689288, 'V-hy', A_, 'TFG pela metade dobra a creatinina', 45, "lâminas 33 e 45", itens=['L45', 'L33']),
 sh(1794508479833, 'azul', A_, 'Css = infusão / clearance', 32, "lâmina 32 (NEBLI UC19)", itens=['L32']),
 au('rim-direto', 'The <b>kidney</b> is the only excretory organ whose clearance can be measured directly, because collected {{c1::urine}} gives the mass removed as concentration × flow',
    'V-pilar', A_, 'rim: clearance medido direto', 37, "lâminas 34, 36, 37 e 38",
    extra='In other organs the removed mass is hard to measure, while plasma concentration is easy.', itens=['L37', 'L34', 'L36', 'L38'], lacuna=LAC_),
 sh(1794508482071, 'verde', A_, 'Cx = Ux V / Px', 38, "lâmina 38 (NEBLI UC19)", itens=['L38', 'M1']),
 au('exemplo-livro', 'If urine holds 100 mg/mL of a substance at 1 mL/min and plasma holds 1 mg/mL, its <b>renal clearance</b> is {{c1::100}} mL/min',
    'R-detalhe', A_, 'exemplo de cálculo', 38, "Berne & Levy cap. 32",
    extra='100 mg are excreted per minute, the amount held in 100 mL of plasma.', itens=['M3'], lacuna=LAC_),
 au('renais-tipicos', ORG('<b>Renal clearance</b> shows what the tubule does with a solute:<br><br>About the renal plasma flow, filtered and secreted: {{c1::PAH}}<br>Zero although filtered, fully reabsorbed: {{c1::glucose}}<br>Zero, too big to be filtered: {{c1::albumin}}'),
    'V-pilar', A_, 'clearance renal por soluto', 39, "lâmina 39; Berne & Levy cap. 32",
    extra='PAH is para-aminohippurate, about 600 mL/min.<br>Creatinine, about 120 mL/min, estimates the filtration rate.', itens=['L39', 'M2'], organizador=True, lacuna=LAC_),
 ak('albumina', 1474763212830, 'V-hy', A_, 'clearance da albumina é zero', 39, "lâmina 39", itens=['L39']),
 au('secrecao', "If the kidney clears a substance {{c2::faster}} than it filters plasma (<b>glomerular filtration rate</b>), the tubules must be adding it: net {{c1::secretion}}",
    'A-aula', A_, 'clearance acima da TFG = secreção', 39, "lâmina 39 (AnKing 1474763228918 reescrito em frase pelo revisor)",
    extra="Clearance above the filtration rate means the urine received more than was filtered<br>PAH is the classic case, because it is also secreted<br><br>", itens=['L39'], lacuna=LAC_),
 sh(1794508483284, 'azul', A_, 'Cx < TFG = reabsorção', 39, "lâmina 39 (NEBLI UC19)", itens=['L39']),
 sh(1794508482683, 'verde', A_, 'inulina mede TFG', 40, "Berne & Levy (NEBLI UC19)", itens=['M2', 'L40']),
 sh(1794508483883, 'verde', A_, 'creatinina estima a TFG', 40, "lâmina 40 (NEBLI UC19)", itens=['L40']),
 sh(1794508484202, 'azul', A_, 'creatinina superestima a TFG', 40, "lâmina 40 (NEBLI UC19)", itens=['L40']),
 ak('creatinina-nao-reabs', 1475353380175, 'A-aula', A_, 'creatinina não é reabsorvida', 40, "lâmina 40", itens=['L40']),
 ak('tfg-100', 1474763655156, 'R-detalhe', A_, 'TFG normal ~100 mL/min', 40, "lâminas 39 e 40", itens=['L40'],
    extra_add='Creatinine clearance runs about 120 mL/min, and the normal range is 90 to 140 in men and 80 to 125 in women.'),
 sh(1794508484709, 'azul', A_, 'insuficiência renal: meia-vida sobe, dose cai', 43, "lâmina 43 (NEBLI UC19)", itens=['L43']),
 sh(1794508495485, 'azul', A_, 'cirrose reduz o clearance hepático', 43, "lâminas 43 e 50 (NEBLI UC19)", itens=['L43', 'L50']),
 au('nao-regulado', 'When clearance falls, <b>urea</b>, creatinine and uric acid simply rise because they are {{c1::unregulated}} solutes, whereas Na+, K+, H+ and glucose trigger adaptations',
    'V-pilar', A_, 'regulado × não regulado', 46, "lâminas 46, 47 e 48",
    extra='Nothing senses urea or creatinine, so only the clearance sets their level.', itens=['L46', 'L48'], lacuna=LAC_),
 au('adaptacoes', ORG('<b>Slowly falling clearance</b>, how the body adapts:<br><br>Chronic lung disease, CO2 retained: {{c1::tachypnea}} and stronger respiratory muscles<br>Chronic kidney disease, H+ retained: more {{c1::bicarbonate}} made by the remaining kidney<br>Cirrhosis, NH3 retained: {{c1::hypertrophy}} of the remaining liver'),
    'A-aula', A_, 'adaptações por órgão', 50, "lâminas 49, 50, 52 e 53",
    extra='In chronic kidney disease the remaining nephrons also excrete more K+.<br>Retained ammonia causes hepatic encephalopathy.', itens=['L49', 'L50', 'L52', 'L53'], organizador=True, lacuna=LAC_),
 au('diabetes-clearance', '<b>Diabetes</b> can be seen as a failed clearance of glucose by cells, because glucose entry into muscle and fat depends on {{c1::insulin}}',
    'A-aula', A_, 'diabetes como clearance metabólico', 51, "lâmina 51",
    extra='Type 1 lacks insulin and allows no adaptation.<br>Type 2 has insulin resistance.', itens=['L51'], lacuna=LAC_),
 au('adaptacao-cruzada', 'When the <b>failing kidney</b> retains H+, the lungs compensate by {{c1::hyperventilating}} to lower pCO2: a cross adaptation by another organ',
    'A-aula', A_, 'adaptação cruzada', 54, "lâminas 54 e 55",
    extra='For K+, the intestine raises its own K+ clearance.', itens=['L54', 'L55'], lacuna=LAC_),
 au('perda-abrupta', '<b>Adaptations</b> to a falling clearance take time, so they are seen in chronic disease but not after an {{c1::abrupt}} loss such as acute kidney injury or fulminant hepatitis',
    'A-aula', A_, 'adaptação só se a perda é lenta', 56, "lâmina 56",
    extra='Acute respiratory failure is the lung example.', itens=['L56'], lacuna=LAC_),

 au('diabetes-t2', "In <b>type 2 diabetes</b>, the cells' poor glucose clearance is partly compensated by the pancreas secreting {{c1::more insulin}}, until it is exhausted",
    'A-aula', A_, 'adaptação no diabetes tipo 2', 51, "lâmina 51 (falta do revisor)", extra="Insulin resistance keeps glucose in the plasma, so the beta cells work harder<br>Type 1 has no such adaptation because there is no insulin to raise<br><br>", itens=['L51'], lacuna=LAC_),
 au('k-intestino', "When a failing kidney retains <b>K+</b>, the remaining nephrons excrete more of it and the {{c1::intestine}} takes over a larger share",
    'A-aula', A_, 'K+ na doença renal crônica', 55, "lâminas 53 e 55 (falta do revisor)", extra="K+ retention causes cardiac arrhythmias<br>The intestine goes from about 10% to 20% of K+ excretion, and the kidney from 90% to 80%<br><br>", itens=['L53', 'L55'], lacuna=LAC_),
 ak('glicose-reabsorvida', 1474922413517, 'V-hy', A_, 'glicose normal totalmente reabsorvida', 39, "lâminas 31 e 39 (falta do revisor)", itens=['L39', 'L31']),
 # 20/11 — revisão profunda (F-20261120-CLAUDE-11): faltas e rasos da auditoria das fontes, AnKing e cópias vivas primeiro
 sh(1794914372072, 'azul', A_, 'NH3 sai como ureia (fígado) e NH4+ (rim)', 14, "lâmina 14; Berne p. 584 (NEBLI UC02 BQ25; revisão profunda 20/11)", itens=['L14']),
 sh(1794500227885, 'azul', A_, 'bile excreta bilirrubina e colesterol', 14, "lâmina 14 (NEBLI; revisão profunda 20/11)", itens=['L14']),
 sh(1794534364534, 'azul', A_, 'retículo liso destoxifica drogas', 14, "lâmina 14 (NEBLI; revisão profunda 20/11)", itens=['L14']),
 sh(1794508474859, 'azul', A_, 'volume de distribuição', 29, "lâminas 25-29 (NEBLI UC19; revisão profunda 20/11)", itens=['L29', 'L25']),
 sh(1794508471809, 'azul', A_, 'eliminação de primeira ordem', 29, "lâmina 29 (NEBLI UC19; revisão profunda 20/11)", itens=['L29']),
 sh(1794508480659, 'azul', A_, 't½ = 0,7·Vd/CL', 29, "lâminas 29 e 43 (NEBLI UC19; revisão profunda 20/11)", itens=['L29', 'L43']),
 sh(1794508481408, 'azul', A_, 'clearance sistêmico = soma das vias', 30, "lâmina 30 (NEBLI UC19; revisão profunda 20/11)", itens=['L30']),
 sh(1794508477882, 'azul', A_, 'clearance de órgão = fluxo × extração', 31, "lâmina 31; Berne p. 585 (NEBLI UC19; revisão profunda 20/11)", itens=['L31']),
 sh(1794508486382, 'azul', A_, 'clearance = dose IV / AUC', 34, "lâminas 34-35 (NEBLI UC19; revisão profunda 20/11)", itens=['L34']),
 sh(1794508483034, 'azul', A_, 'Cx = TFG: sem secreção nem reabsorção', 38, "lâmina 38 (NEBLI; revisão profunda 20/11)", itens=['L38']),
 ak('rp-ureia-reabsorve', 1474922532024, 'A-aula', A_, '50% da ureia filtrada reabsorvida', 39, "lâmina 39 (revisão profunda 20/11)", itens=['L39']),
 ak('rp-fosfato-reabsorve', 1475082523919, 'R-detalhe', A_, '85% do fosfato reabsorvido no proximal', 39, "lâmina 39 (revisão profunda 20/11)", itens=['L39']),
 ak('rp-limiar-glicose', 1474922417364, 'R-detalhe', A_, 'limiar renal da glicose', 39, "lâminas 31 e 39 (revisão profunda 20/11)", itens=['L39', 'L31']),
 ak('rp-ff-equacao', 1474763686814, 'A-aula', A_, 'fração de filtração = TFG/FPR', 40, "Berne p. 587 (revisão profunda 20/11)", itens=['L40']),
 ak('rp-ff-valor', 1474763689235, 'R-detalhe', A_, 'fração de filtração ≈ 0,20', 40, "Berne p. 587 (revisão profunda 20/11)", itens=['L40']),
 sh(1792241003793, 'azul', A_, 'creatinina depende da massa muscular', 45, "Berne p. 586 (NEBLI; revisão profunda 20/11)", itens=['L45']),
 ak('rp-hiperfiltracao', 1574109637994, 'R-detalhe', A_, 'perda de néfrons: hiperfiltração adaptativa', 49, "Berne p. 587; lâmina 49 (revisão profunda 20/11)", itens=['L49']),
 sh(1791729325663, 'azul', A_, 'hiperinsulinemia compensatória no DM2', 51, "lâmina 51 (NEBLI UC03; revisão profunda 20/11)", itens=['L51']),
 ak('rp-amoniogenese', 1475196684550, 'A-aula', A_, 'acidose crônica: mais NH3 no túbulo proximal', 52, "lâmina 52 (revisão profunda 20/11)", itens=['L52']),
 sh(1794532254613, 'azul', A_, 'acidose metabólica: hiperventilação compensatória', 54, "lâmina 54 (NEBLI UC01; revisão profunda 20/11)", itens=['L54']),
]

for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções do revisor único, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v
    if _k == "clearances-tipicos":
        _c["organizador"] = False  # o revisor transformou o organizador numa frase com um número só

next(c for c in CARDS if c['key'] == 'adaptacoes')['organizador'] = False  # revisão profunda 20/11: virou card simples do fígado
finalizar(CARDS, HERE, BUSCA)

# sem figura repetida: cada figura do acervo num card só (preenchido após o build, se houver repetição)
STRIP_IMG = {}
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + LAC_ + "."
REESCRITA_MOTIVOS = {c["key"]: {"Extra": "créditos de imagem tirados do fim, largura responsiva e, quando a mesma figura se repetia em outros AnKing do deck, ela fica num card só (MEMORY §5); texto da frente igual ao original",
                                 "Text": "negrito/sublinhado tirado de dentro da lacuna quando havia (MODELOS-AUTORAL C1); palavras iguais"}
                     for c in CARDS if c["kind"] == "text"}
_SH = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
REESCRITA_MOTIVOS.update({c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"})
VERSO = {}
DUPLICACAO = {"gfr-creatinina": "ganho: AnKing do caso renal (TFG pela metade dobra a creatinina); estacionario dá o princípio geral para qualquer órgão"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
    "u2bq25-s15.png": "lâmina 15 (Zatz): pulmões com CO2, fígado com NH3 e rins com a ureia; recorte só dos órgãos, sem título nem assinatura (revisão profunda 20/11)",
    "u2bq25-s55.png": "lâmina 55 (Zatz): rim normal 90% × intestino 10% e rim doente 80% × intestino 20% da excreção de K+; recorte das figuras, sem título (revisão profunda 20/11)","u2bq03-s22.png": "lâmina 22: retas massa removida × concentração plasmática de dois órgãos, a inclinação é o clearance (crédito do autor cortado)", "u2bq03-s33.png": "lâmina 33: hipérbole P × clearance, P = MP/CLR"}
REVISAO = {}
_V = [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]
ESCOPO = {"objetivo": "conceito de clearance, P = produção/clearance, clearance renal e defeitos de depuração", "centrais": [["núcleo da aula: clearance e defeitos"] + _V], "exemplos": ["DPOC", "cirrose", "diabetes", "doença renal crônica"], "outras_aulas": ["farmacocinética (UC19)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
