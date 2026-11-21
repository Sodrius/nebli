# Especificação — 25 Metabolismo de aminoácidos (UC02 P3, Bioquímica; 62 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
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
RUN_ID = "uc02-bq04-20261117a"
SHORT = "u2bq04"
LESSON = "2026-uc02-bioquimica-04-metabolismo-aminoacidos"
DECK = "NEBLI::UC02::P3::Bioquímica::25 Metabolismo de aminoácidos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 17/11/2026"
_FIG = ("s36", "s48", "s49", "ciclo-ureia-limpo")
MEDIA = {f"u2bq04-{k}.png": f"img/u2bq04-{k}.png" for k in _FIG + ("marz175", "marz175-ass", "marz175-mito")}
IMG = lambda k: f'<br><br><img src="u2bq04-{k}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (17/11/2026): seções do recurso do tema lidas inteiras (First Aid Urea cycle, Amino acids, Transport of ammonia; B&B Amino Acids e Ammonia; Bootcamp Protein Metabolism 14-16; busca/secoes); palavra no NEBLI vivo (transaminase, glutamine, urea, proteasome, essential amino); significado. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-u2bq04"
LAC_ = ("busquei em AnKing (seções de ciclo da ureia, amônia e aminoácidos), AnKing-MCAT e Referências Externas (urea cycle, transamination, glutamine, alanine, nitrogen balance, phenylketonuria, proteases) e no NEBLI vivo (UC01 BQ06/16/21, UC03 Integração, UC08 digestão); nenhum card cobra esta relação do item")
M_ = "AnKing-MCAT"

CARDS = [
 # B1 — por que repor aminoácidos
 au('sem-estoque', 'Because the body keeps no store of protein and part of each day\'s amino acids is oxidized or turned into glucose, an adult must eat about {{c1::50 to 100}} g of <b>protein</b> a day',
    'V-pilar', A_, 'sem estoque de proteína', 3, "lâminas 2, 3, 4 e 28; monitoria A p. 1 e 7; gabarito Ex. 1",
    extra='About 400 g of body protein are broken down daily and 300 to 350 g are recycled.<br>Amino acids eaten beyond need are deaminated and their carbon stored as fat.',
    itens=['L2', 'L3', 'L4', 'L28', 'M1', 'M9', 'M15'], lacuna=LAC_),
 au('balanco-n', ORG('<b>Nitrogen balance</b>, nitrogen eaten minus nitrogen excreted:<br><br>Growth, pregnancy, tissue repair: {{c1::positive}}<br>Adequate diet in a healthy adult: {{c1::zero}}<br>Fasting, illness, diet missing an essential amino acid: {{c1::negative}}'),
    'V-pilar', A_, 'balanço de nitrogênio', 7, "lâminas 5, 6 e 7; monitoria A p. 6; gabarito Ex. 2",
    extra='About 90% of excreted nitrogen leaves as urea in the urine.<br>With no protein store, the balance shows whether the body is building or losing tissue.',
    itens=['L5', 'L6', 'L7', 'M9', 'M13'], organizador=True, lacuna=LAC_),
 sh(1791729322660, 'azul', A_, 'proteólise de jejum: balanço negativo', 7, "lâmina 7 (NEBLI UC03 Integração II)", itens=['L7']),
 ak('arginina-crescimento', 1472426443887, 'R-detalhe', A_, 'arginina essencial no balanço positivo', 7, "lâmina 7", itens=['L7']),
 sh(1794686901670, 'verde', A_, 'aminoácidos essenciais', 11, "lâminas 11 e 12 (NEBLI UC01 BQ06)", itens=['L11', 'L12', 'L8']),
 au('complementar', 'Eating proteins that lack different essential amino acids in the <b>same meal</b>, such as rice with beans, supplies all of them: the {{c1::complementary}} effect',
    'A-aula', A_, 'efeito complementar', 13, "lâminas 9, 10 e 13",
    extra='This matters most in vegetarian diets, whose proteins are less abundant and often short of lysine or methionine.', itens=['L13', 'L9', 'L10'], lacuna=LAC_),
 au('kwashiorkor', '<b>Kwashiorkor</b>, a lack of protein with enough calories, causes edema because low plasma {{c1::albumin}} lowers oncotic pressure',
    'R-detalhe', A_, 'kwashiorkor × marasmo', 14, "lâmina 14",
    extra='Marasmus is the lack of both calories and protein, with wasting but little edema.', itens=['L14'], lacuna=LAC_),
 # B2 — digestão e degradação
 sh(1791000306927, 'azul', A_, 'digestão começa pela pepsina', 20, "lâminas 20 e 22 (NEBLI UC08)", itens=['L20', 'L22', 'L21']),
 sh(1794500221408, 'azul', A_, 'endopeptidases e exopeptidase pancreáticas', 20, "lâmina 20 (NEBLI UC08)", itens=['L20']),
 au('proteases', ORG('<b>Protein digestion</b>, where each protease cuts:<br><br>After aromatic residues: {{c1::chymotrypsin}}<br>From the C-terminal end: {{c1::carboxypeptidase}}<br>From the N-terminal end, on the brush border: {{c1::aminopeptidase}}'),
    'A-aula', A_, 'especificidade das proteases', 25, "lâminas 20 e 25",
    extra='Di- and tripeptides finish inside the enterocyte by peptidases.', itens=['L25', 'L20'], organizador=True, lacuna=LAC_),
 au('absorcao', 'Free amino acids enter the <b>enterocyte</b> by Na+-coupled {{c1::secondary active}} transport, with separate carriers for neutral, acidic and basic amino acids',
    'R-detalhe', A_, 'absorção de aminoácidos', 24, "lâmina 24",
    extra='Di- and tripeptides enter on a separate H+-coupled carrier.', itens=['L24'], lacuna=LAC_),
 au('meia-vida', '<b>Regulatory enzymes</b> such as ornithine decarboxylase last minutes while hemoglobin lasts 120 days, because a short {{c1::half-life}} lets the cell change an enzyme\'s level quickly',
    'R-detalhe', A_, 'meia-vida das proteínas', 30, "lâminas 19 e 30",
    extra='Protein breakdown is regulated, not random.', itens=['L19', 'L30'], lacuna=LAC_),
 sh(1794535362952, 'azul', A_, 'vias de degradação de proteína', 31, "lâminas 31 e 32 (NEBLI UC01 BC18)", itens=['L31', 'L32']),
 sh(1792240572244, 'azul', A_, 'ubiquitinação recruta o proteassomo', 32, "lâmina 32 (NEBLI UC03)", itens=['L32', 'M2']),
 # B3 — grupo amino
 au('glutamato-coletor', 'Most amino acids hand their amino group to {{c1::α-ketoglutarate}}, so nitrogen from many sources converges on one carrier, <b>glutamate</b>, before being disposed of',
    'V-pilar', A_, 'glutamato coleta os grupos amino', 34, "lâminas 17, 27, 34, 35 e 44; Lehninger 18.1",
    extra='The carbon skeleton left behind is an α-keto acid.', itens=['L34', 'L44', 'L17', 'L27', 'M19'], lacuna=LAC_),
 au('transaminacao', '<b>Transamination</b> only swaps an amino group between an amino acid and an α-keto acid, so it is {{c1::reversible}} and releases no free ammonia',
    'A-aula', A_, 'transaminação reversível', 36, "lâminas 36 e 37; prova P3 composta",
    extra='The amino group rides on pyridoxal phosphate (vitamin B6) between the two substrates.<br>Aspartate aminotransferase, for example, moves the amino group of glutamate onto oxaloacetate.' + IMG('s48'),
    itens=['L36', 'L37', 'L38', 'M17'], lacuna=LAC_),
 au('gdh', 'In <b>liver mitochondria</b>, {{c1::glutamate dehydrogenase}} oxidatively deaminates glutamate, releasing NH4+ and regenerating α-ketoglutarate',
    'V-pilar', A_, 'glutamato desidrogenase', 45, "lâminas 39, 40 e 45; monitoria B p. 2",
    extra='It reduces NAD+ or NADP+.<br>The NH4+ it frees is one of the two nitrogens of urea.', itens=['L45', 'L39', 'L40', 'M10'], lacuna=LAC_),
 sh(1791729321815, 'verde', A_, 'jejum: aminoácidos saem como alanina e glutamina', 29, "lâmina 29; monitoria A p. 1 (NEBLI UC03 Integração II)", itens=['L29', 'M2', 'M12']),
 au('glutamina-2n', 'Peripheral tissues ship ammonia to the liver mostly as <b>glutamine</b>, made by glutamine synthetase with ATP, because it is nontoxic and carries {{c1::two}} nitrogens',
    'A-aula', A_, 'glutamina leva 2 N', 42, "lâminas 42 e 40; monitoria A p. 2; monitoria B p. 1",
    extra='Free ammonia is toxic, especially to the brain.<br>In the liver and kidney, glutaminase frees the ammonia again.', itens=['L42', 'M3', 'M10', 'M14', 'M18'], lacuna=LAC_),
 sh(1791729322112, 'azul', A_, 'glutamina: principal transporte de NH3', 42, "lâmina 42 (NEBLI UC03)", itens=['L42']),
 ak('glutaminase-rim', 1476241353018, 'A-aula', A_, 'glutaminase no rim', 40, "lâminas 40 e 42", itens=['L40', 'L42']),
 sh(1791729322489, 'azul', A_, 'rim: glutamina → amônia e ácido-base', 42, "lâmina 42 (NEBLI UC03 Integração II)", itens=['L42']),
 sh(1791729321990, 'azul', A_, 'músculo envia NH3 como alanina', 41, "lâmina 41 (NEBLI UC01 BQ16)", itens=['L41']),
 sh(1791647348620, 'azul', A_, 'ALT: piruvato → alanina', 41, "lâmina 41 (NEBLI UC01 BQ16)", itens=['L41', 'M4']),
 sh(1794626751048, 'verde', A_, 'ciclo glicose-alanina', 41, "lâmina 41; Lehninger 18.1 (NEBLI UC01 BQ16)", itens=['L41', 'M19']),
 sh(1794626751550, 'azul', A_, 'no fígado a alanina dá NH3 ao α-cetoglutarato', 41, "lâmina 41 (NEBLI UC01 BQ16)", itens=['L41']),
 ak('excrecao-n', 1476241357917, 'A-aula', A_, 'N excretado como ureia e NH4+', 6, "lâmina 6", itens=['L6']),
 # B4 — ciclo da ureia
 ak('ureia-2n', 1476241236345, 'V-pilar', A_, 'os 2 N da ureia', 46, "lâminas 39 e 46; monitoria A p. 3; prova P3", itens=['L46', 'L39', 'M5', 'M17']),
 ak('ureia-figado', 1476312230861, 'A-aula', A_, 'excesso de N sai como ureia do fígado', 46, "lâmina 46", itens=['L46']),
 ak('ureia-compartimentos', 1476308261892, 'A-aula', A_, 'ciclo na mitocôndria e no citosol', 46, "lâmina 46; monitoria B Q6", itens=['L46', 'M12']),
 ak('otc', 1476312274542, 'A-aula', A_, 'OTC faz citrulina', 46, "lâmina 46", itens=['L46', 'M11']),
 au('argininossuccinato', 'In the cytosol, <b>citrulline</b> joins aspartate, spending ATP down to AMP, to form {{c1::argininosuccinate}}, which then splits into arginine and fumarate',
    'A-aula', A_, 'argininossuccinato', 46, "lâmina 46; monitoria B p. 4",
    extra='This step brings in the second nitrogen of urea.' + IMG('s46'), itens=['L46', 'M5', 'M11'], lacuna=LAC_),
 ak('argininossuccinase', 1476312287986, 'A-aula', A_, 'argininossuccinase', 46, "lâmina 46", itens=['L46']),
 ak('arginase', 1476312293646, 'A-aula', A_, 'arginase libera ureia', 46, "lâmina 46", itens=['L46']),
 au('bicicleta', 'The fumarate released by the <b>urea cycle</b> returns to malate and oxaloacetate, and that oxidation yields {{c1::NADH}}, which pays back part of the 4 ATP spent per urea',
    'V-prova', A_, 'bicicleta de Krebs', 47, "lâminas 47 e 48; prova P3 composta p. 11",
    extra='Oxaloacetate is then transaminated back to aspartate, closing the loop between the two cycles.', itens=['L47', 'L48', 'M16', 'M20'], lacuna=LAC_),
 au('custo-ureia', 'Counting the NADH from glutamate dehydrogenase and from malate dehydrogenase, <b>each urea</b> leaves a net gain of about {{c1::2}} ATP, or 1 per amino acid deaminated',
    'R-detalhe', A_, 'saldo de ATP da ureia', 48, "monitoria A p. 4; monitoria B p. 4",
    extra='4 ATP are spent: 2 at carbamoyl phosphate synthetase I and 2 at argininosuccinate synthetase.', itens=['M6', 'M11', 'L48'], lacuna=LAC_),
 ak('nag', 1476312261165, 'V-hy', A_, 'NAG ativador obrigatório da CPS-I', 60, "lâmina 60", itens=['L60']),
 au('nag-arginina', 'A protein-rich meal raises liver <b>arginine</b>, which boosts the making of the obligate activator of carbamoyl phosphate synthetase I, {{c1::N-acetylglutamate}}',
    'V-pilar', A_, 'arginina → NAG → CPS-I', 60, "lâmina 60; monitoria A p. 6; gabarito Ex. 3",
    extra='So urea output follows the amount of amino acid being broken down.<br>Glucagon in fasting also raises it.', itens=['L60', 'M8', 'M13', 'M20'], lacuna=LAC_),
 # B5 — esqueleto de carbono
 sh(1794626746825, 'azul', A_, 'glicogênicos por ponto de entrada', 49, "lâminas 15, 49; Lehninger 18.3 (NEBLI UC01 BQ16)", itens=['L49', 'L15', 'M21']),
 sh(1791729322363, 'azul', A_, 'só cetogênicos: leucina e lisina', 16, "lâmina 16 (NEBLI UC01 BQ16)", itens=['L16']),
 sh(1794626747076, 'rosa', A_, 'glicogênicos e cetogênicos ao mesmo tempo', 16, "lâmina 16 (NEBLI UC01 BQ16)", itens=['L16']),
 au('esqueleto', 'After losing its amino group, a <b>glucogenic</b> amino acid gives pyruvate or a Krebs intermediate and can become glucose, while a ketogenic one gives {{c1::acetyl-CoA}} or acetoacetyl-CoA',
    'V-pilar', A_, 'glicogênico × cetogênico', 16, "lâminas 15, 16, 17 e 49; Lehninger 18.3",
    extra='Acetyl-CoA cannot be turned back into oxaloacetate, so ketogenic carbon cannot make glucose.' + IMG('s49'), itens=['L16', 'L15', 'L17', 'L49', 'M21'], lacuna=LAC_),
 # B6 — exemplos
 au('alt-ast', '<b>Alanine</b> and aspartate aminotransferases (ALT, AST) work inside cells, so their rise in the blood signals that {{c1::liver}}, muscle or heart cells were damaged',
    'A-aula', A_, 'ALT e AST como sinal de lesão', 59, "lâmina 59; monitoria A p. 2-3; gabarito Ex. 5; prova P3 composta",
    extra='ALT is cytosolic and more specific for liver.<br>AST is also mitochondrial and abundant in heart and muscle.', itens=['L59', 'M4', 'M14', 'M17'], lacuna=LAC_),
 ak('pah-bh4', 1476328041130, 'A-aula', A_, 'fenilalanina → tirosina pela PAH com BH4', 51, "lâminas 51, 52 e 56; Lehninger 18.3", itens=['L51', 'L52', 'L56', 'M21']),
 au('pku', 'In <b>phenylketonuria</b>, phenylalanine hydroxylase is missing, so phenylalanine and {{c1::phenylpyruvate}} accumulate and damage the developing brain',
    'A-aula', A_, 'fenilcetonúria', 55, "lâminas 51, 53, 55 e 57",
    extra='Tyrosine becomes an essential amino acid for these patients.<br>Autosomal recessive.', itens=['L51', 'L53', 'L55', 'L57', 'L50'], lacuna=LAC_),
 ak('homogentisato', 1476328264132, 'R-detalhe', A_, 'homogentisato dioxigenase', 56, "lâmina 56", itens=['L56']),
 au('cps-deficiencia', 'Without carbamoyl phosphate synthetase I the liver cannot fix <b>ammonia</b>, so blood ammonia rises while blood {{c1::urea}} falls',
    'V-prova', A_, 'deficiência de CPS-I', 54, "lâminas 54 e 58; prova P3 composta p. 11",
    extra='Ornithine transcarbamoylase deficiency blocks the next step with the same result.', itens=['L54', 'L58', 'M16', 'M12'], lacuna=LAC_),
 ak('hiperamonemia-akg', 1476312404296, 'A-aula', A_, 'amônia esgota α-cetoglutarato', 54, "lâminas 54 e 58", itens=['L54', 'L58']),
 sh(1794547844502, 'rosa', A_, 'fenilalanina hidroxilase nas catecolaminas', 52, "lâmina 52 (NEBLI UC01 Fisio 24)", itens=['L52']),

 au('pool', ORG("<b>Free amino acid pool</b>, after catabolism:<br><br>The <b>amino group</b> leaves as ammonia and then {{c1::urea}}<br>The <b>carbon skeleton</b> becomes {{c1::glucose}} or {{c1::fat}}, or is burned for energy"),
    'V-pilar', A_, 'pool de aminoácidos', 8, "lâmina 8 (falta do revisor)", extra="Amino acids enter the pool from the diet and from body protein.<br>Anabolism draws on it for proteins, nonprotein nitrogen products and nonessential amino acids.", itens=['L8'], organizador=True, lacuna=LAC_),
 au('ciclo-citosol', ORG("<b>Urea cycle</b>, the cytosolic steps in order:<br><br>Citrulline joins aspartate, spending ATP: {{c1::argininosuccinate}}<br>A lyase splits that into fumarate and: {{c1::arginine}}<br>Hydrolysis then frees urea and regenerates: {{c1::ornithine}}"),
    'V-pilar', A_, 'ciclo da ureia no citosol em ordem', 46, "lâmina 46; monitoria B p. 4 (falta do revisor)", extra="The enzymes are argininosuccinate synthetase, argininosuccinase and arginase.<br>Ornithine goes back into the mitochondria to take up another carbamoyl phosphate.<br>Fumarate leaves the cycle toward the Krebs cycle.", itens=['L46', 'M11'], organizador=True, lacuna=LAC_),
 au('cps1-etapa', "In liver mitochondria, <b>carbamoyl phosphate synthetase I</b> fixes ammonia and bicarbonate into carbamoyl phosphate, spending {{c1::2}} ATP",
    'V-pilar', A_, 'CPS-I e 2 ATP', 46, "lâmina 46; AnKing 1476312244851 reescrito com lacuna curta (falta do revisor)", extra="This is the first step of the urea cycle and brings in its first nitrogen.<br>The other 2 ATP of the cycle are spent at argininosuccinate synthetase.", itens=['L46', 'M6'], lacuna=LAC_),
 au('cps1-limitante', "Because it commits ammonia to the cycle and needs an activator, <b>carbamoyl phosphate synthetase I</b> is the {{c1::rate-limiting}} enzyme of the urea cycle",
    'V-pilar', A_, 'CPS-I limitante', 60, "lâmina 60; AnKing 1476312255300 reescrito com lacuna curta (falta do revisor)", extra="It works only with N-acetylglutamate bound, so its activity follows the amino acid load.", itens=['L60'], lacuna=LAC_),
 au('plp', "Every <b>aminotransferase</b> carries the amino group between its two substrates on {{c1::pyridoxal phosphate}}, the coenzyme made from vitamin B6",
    'A-aula', A_, 'PLP nas aminotransferases', 37, "lâminas 37 e 38; AnKing 1476241290183 reescrito com lacuna curta (falta do revisor)", extra="The coenzyme takes the amino group from one substrate and hands it to the α-keto acid.", itens=['L37', 'L38'], lacuna=LAC_),
 au('nitrogenados', ORG("<b>Nonprotein nitrogen compounds</b> made from amino acids, and what they become:<br><br>Phosphocreatine: {{c1::creatinine}}<br>Purines: {{c1::uric acid}}<br>Heme: {{c1::bilirubin}}"),
    'A-aula', A_, 'compostos nitrogenados não proteicos', 3, "lâmina 3 (falta do revisor)", extra="Their nitrogen leaves in urine and feces and is not recycled into protein, so the diet must replace it.<br>The same happens to proteins lost with mucosa, skin, hair and nails.", itens=['L3'], organizador=True, lacuna=LAC_),
 au('sintese-11', "<b>Human cells</b> can synthesize only {{c1::11}} of the 20 amino acids and keep no amino acid reserve, so the rest must come from the diet",
    'A-aula', A_, 'só 11 dos 20 são sintetizados', 12, "lâmina 12 (falta do revisor)", extra="Essential amino acids are the ones with no synthetic pathway in the body.<br>Tyrosine comes from phenylalanine and cysteine from methionine, so they turn essential if those run short.", itens=['L12'], lacuna=LAC_),
 au('lactente', "Per kilogram of body weight, an <b>infant</b> needs about {{c1::eight}} times more essential amino acids than an adult, because growth keeps nitrogen balance positive",
    'R-detalhe', A_, 'necessidade do lactente', 10, "lâmina 10 (falta do revisor)", extra="About 714 against 84 mg/kg/day (FAO/WHO/UNU table, slide 10).", itens=['L10'], lacuna=LAC_),
 au('endopeptidases', ORG("<b>Protein digestion</b>, where the pancreatic endopeptidases cut:<br><br>After basic residues: {{c1::trypsin}}<br>After aromatic residues: {{c1::chymotrypsin}}<br>After small aliphatic residues: {{c1::elastase}}"),
    'A-aula', A_, 'endopeptidases pancreáticas', 25, "lâminas 20 e 25 (falta do revisor)", extra="All three cut inside the chain, so they make peptides that the exopeptidases then shorten.", itens=['L25', 'L20'], organizador=True, lacuna=LAC_),
 au('bloqueios', ORG("<b>Urea cycle blocks</b>, what builds up before the missing enzyme:<br><br>Argininosuccinase missing: {{c1::argininosuccinate}}<br>Arginase missing: {{c1::arginine}}<br>Carbamoyl phosphate synthetase I or OTC missing: {{c1::ammonia}}"),
    'A-aula', A_, 'bloqueios do ciclo da ureia', 58, "lâminas 50, 54 e 58 (falta do revisor)", extra="Each block piles up the substrate just before it.<br>Citrullinemia (argininosuccinate synthetase) raises citrulline.", itens=['L50', 'L54', 'L58'], organizador=True, lacuna=LAC_),
 au('alanina-pk', "In the liver, <b>alanine</b> arriving from muscle inhibits {{c1::pyruvate kinase}}, so glycolysis slows and pyruvate is free for gluconeogenesis",
    'A-aula', A_, 'alanina inibe a piruvato quinase', 41, "gabarito dos exercícios p. 1 (falta do revisor)", extra="Glucagon adds to this by lowering fructose 2,6-bisphosphate, which switches glycolysis off.", itens=['M13', 'L41'], lacuna=LAC_),
 # 20/11 — revisão profunda (F-20261120-CLAUDE-11): faltas da auditoria das fontes, AnKing e cópias vivas primeiro
 sh(1794625915351, 'azul', A_, 'onde os esqueletos entram no Krebs', 15, "lâminas 15 e 49; Lehninger 18.3 (NEBLI UC01 Krebs; revisão profunda 20/11)", itens=['L15', 'L49']),
 sh(1794500225735, 'rosa', A_, 'enteropeptidase ativa o tripsinogênio', 21, "lâmina 21 (NEBLI; revisão profunda 20/11)", itens=['L21']),
 au('rp-proteolise-ubiquitina', 'In fasting, <b>glucagon</b> and tumor necrosis factor make muscle <u>tag its proteins</u> for destruction with {{c1::ubiquitin}}',
    'A-aula', A_, 'gatilho da proteólise muscular', 29, "lâmina 29; monitorias A p. 1 e B p. 1; Liao p. 26; Ex. 3-4 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>ubiquitin = ubiquitina<br>proteasome = proteassomo<br><br>The proteasome then degrades them, and the freed amino acids leave muscle as alanine and glutamine<br>Low insulin lets this run unchecked',
    itens=['L29', 'M13', 'M18'], lacuna=LAC_),
 ak('rp-diabetes-catabolismo', 1462327073683, 'A-aula', A_, 'glucagon sem oposição: lipólise e proteólise', 29, "Ex. 4 da apostila; M13 (revisão profunda 20/11)", itens=['M13', 'L29'],
    fields_override={'Text': '<div>Why does <b>type 1 diabetes mellitus</b> present with <b>weight loss</b> and <b>decreased muscle mass</b>?</div><br><div>Increased lipolysis and proteolysis due to unopposed {{c1::glucagon}} from lack of insulin</div>', 'Extra': 'Without insulin, glucagon drives muscle protein breakdown and fat release'}),
 ak('rp-ast', 1476241324062, 'V-pilar', A_, 'AST: glutamato + oxaloacetato → aspartato', 36, "lâminas 36, 39 e 45; Lehninger (revisão profunda 20/11)", itens=['L36', 'L39']),
 au('rp-ureia-compartimentos', ORG('Urea cycle enzymes by compartment:<br><br><b>Steps 1 and 2</b>, carbamoyl phosphate synthetase I and ornithine transcarbamoylase: {{c1::mitochondria}}<br><b>Steps 3 to 5</b>, argininosuccinate synthetase, argininosuccinate lyase and arginase: {{c1::cytosol}}'),
    'A-aula', A_, 'compartimento de cada enzima do ciclo', 46, "lâminas 46 e 58; monitoria A p. 4; Lehninger 18.2 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>mitochondria = mitocôndria<br>cytosol = citosol<br><br>Citrulline leaves the mitochondrion and ornithine returns, so the cycle spans both compartments<br><br><img src="u2bq04-marz175-mito.png" style="width:100%;max-width:700px;height:auto">',
    itens=['L46', 'L58'], organizador=True, lacuna=LAC_),
 au('rp-ureia-regulacao', ORG('Urea cycle output follows the amino acid load at two speeds:<br><br><b>Fast</b>, allosteric: {{c1::N-acetylglutamate}} activates carbamoyl phosphate synthetase I<br><b>Slow</b>, more enzyme made on a protein-rich diet and in {{c1::fasting}}'),
    'A-aula', A_, 'regulação do ciclo em dois níveis', 58, "Lehninger p. 738; monitoria A p. 6 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>N-acetylglutamate = N-acetilglutamato<br>fasting = jejum<br><br>In fasting, muscle protein breakdown sends more amino acids to the liver',
    itens=['M20', 'L58'], organizador=True, lacuna=LAC_),
 ak('rp-maleilacetoacetato', 1476328302039, 'R-detalhe', A_, 'Phe/Tyr terminam em fumarato', 52, "lâminas 52 e 56 (revisão profunda 20/11)", itens=['L52'],
    fields_override={'Extra': '<div><u>Degradative</u> pathway from <b>tyrosine</b> to <b>fumarate</b> </div><br>The same pathway also yields acetoacetate, so phenylalanine and tyrosine are both glucogenic and ketogenic.<br><br><div><img style="width:100%;max-width:700px;height:auto" src="c732c03b9977c0b76bf30c9bccb69236.webp"><br></div>'}),
 sh(1791729318263, 'azul', A_, 'acetil-CoA ativa a piruvato carboxilase', 29, "Ex. 3 da apostila; M13 (NEBLI UC03; revisão profunda 20/11)", itens=['M13']),
]

for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções do revisor único, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v

finalizar(CARDS, HERE, BUSCA)

# sem figura repetida: cada figura do acervo num card só (preenchido após o build, se houver repetição)
STRIP_IMG = {**{k: ['90c36d4a82c3c9e712a85a6cf310cc6b.webp'] for k in ('ureia-2n', 'ureia-compartimentos', 'argininossuccinase', 'arginase')},
  'ureia-2n': ['90c36d4a82c3c9e712a85a6cf310cc6b.webp', '865aeb4798e6fefe9eff9a343397874c.webp'], 'hiperamonemia-akg': ['f2152759b7556a1c6b3fddb2349029d1.jpg'], 'rp-ast': ['115291b7559767dad1b510d9b420364d.webp']}  # revisão profunda 20/11: figura repetida, errada ou ilegível
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + LAC_ + "."
REESCRITA_MOTIVOS = {c["key"]: {"Extra": "créditos de imagem tirados do fim, largura responsiva e, quando a mesma figura se repetia em outros AnKing do deck, ela fica num card só (MEMORY §5); texto da frente igual ao original",
                                 "Text": "negrito/sublinhado tirado de dentro da lacuna quando havia (MODELOS-AUTORAL C1); palavras iguais"}
                     for c in CARDS if c["kind"] == "text"}
_SH = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
REESCRITA_MOTIVOS.update({c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"})
REESCRITA_MOTIVOS_RP = {'rp-diabetes-catabolismo': {'Text': 'só o hormônio na lacuna; lipólise e proteólise visíveis (MODELOS-AUTORAL B4; revisão profunda 20/11)', 'Extra': 'figura clínica T1 × T2 retirada (não mostra a proteólise) e uma linha de mecanismo no lugar (revisão profunda 20/11)'}, 'rp-maleilacetoacetato': {'Extra': 'linha acrescentada acima da figura: a mesma via dá acetoacetato, por isso Phe e Tyr são glicogênicos e cetogênicos (revisão profunda 20/11)'}}
for _k, _v in REESCRITA_MOTIVOS_RP.items():
    REESCRITA_MOTIVOS[_k] = {**REESCRITA_MOTIVOS.get(_k, {}), **_v}
VERSO = {}
DUPLICACAO = {"pku": "ganho: autoral liga a falta da enzima ao fenilpiruvato e ao dano cerebral; o AnKing pah-bh4 cobra o cofator BH4 da mesma enzima", "rp-maleilacetoacetato": "ganho: fumarato como fim da via da fenilalanina e da tirosina; em bicicleta é o produto do ciclo da ureia que liga ao Krebs", "rp-ureia-regulacao": "ganho: organizador dos dois níveis (alostérico e síntese de enzimas); nag e nag-arginina cobram só o ativador", "custo-ureia": "ganho: saldo líquido do ciclo somando o NADH; cps1-etapa cobra o gasto de uma etapa", "cps1-etapa": "ganho: gasto de 2 ATP na etapa da CPS-I; custo-ureia cobra o saldo líquido", "nag-arginina": "ganho: a cadeia refeição → arginina → NAG que o AnKing do ativador obrigatório não traz", "cps-deficiencia": "ganho: ureia baixa como consequência do bloqueio da CPS-I; ureia-figado diz onde a ureia é feita", "hiperamonemia-akg": "ganho: amônia esgota o α-cetoglutarato e trava o Krebs; glutamato-coletor usa o α-cetoglutarato como aceptor"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
    "u2bq04-marz175.png": "Marzzoco Fig. 17.5: ciclo da ureia inteiro, mitocôndria com CPS-I e OTC, citosol com as etapas 3 a 5 (revisão profunda 20/11)",
    "u2bq04-marz175-ass.png": "Marzzoco Fig. 17.5, recorte: citrulina + aspartato → argininossuccinato com ATP (revisão profunda 20/11)","u2bq04-s36.png": "lâmina 36 sem título: glutamato + oxaloacetato ⇄ α-cetoglutarato + aspartato pela aspartato aminotransferase", "u2bq04-ciclo-ureia-limpo.png": "lâmina 46 recortada sem título e sem as molduras coloridas: ciclo da ureia completo, mitocôndria e citosol", "u2bq04-s48.png": "lâmina 48: glutamato dando NH4+ e aspartato ao ciclo, fumarato → malato → oxaloacetato gerando NADH (3 ATP)", "u2bq04-s49.png": "lâmina 49: pontos de entrada dos esqueletos de aminoácidos (glicogênicos, cetogênicos, ambos)"}
REVISAO = {}
_V = [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]
ESCOPO = {"objetivo": "destino do nitrogênio e do carbono dos aminoácidos", "centrais": [["núcleo: transaminação, transporte de amônia, ciclo da ureia, esqueletos"] + _V], "exemplos": ["fenilcetonúria", "kwashiorkor", "ALT/AST"], "outras_aulas": ["gliconeogênese (UC01)", "integração (UC03)", "digestão (UC08)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
