# Especificação — 11 Via das pentoses e radicais livres (UC02 P2, Bioquímica; 56 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-bq01-20261116a"
SHORT = "u2bq01"
LESSON = "2026-uc02-bioquimica-01-via-pentoses-radicais"
DECK = "NEBLI::UC02::P2::Bioquímica::11 Via das pentoses e radicais livres"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 16/11/2026"
_FIG = ("s9", "s17", "s21", "s23", "s36", "s41", "s44", "s48", "s49")
MEDIA = {f"u2bq01-{k}.png": f"img/u2bq01-{k}.png" for k in _FIG}
IMG = lambda k: f'<img src="u2bq01-{k}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (16/11/2026): seções do recurso do tema lidas inteiras (First Aid PPP e G6PD, B&B HMP Shunt e Free Radicals, Bootcamp Oxidative Stress, "
         "Sketchy, Physeo, Pixorize, Dirty Medicine, Pathoma, First Aid Free radical injury e Respiratory burst; busca/secoes); palavra no NEBLI vivo "
         "(G6PD, glutathione, NADPH, superoxide, respiratory burst, SGLT/GLUT, deoxyribose, myeloperoxidase); significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-u2bq01"
LAC_ = ("busquei em AnKing (seções HMP shunt, PPP, G6PD, Oxidative stress, Free radicals, Respiratory burst), AnKing-MCAT e Referências Externas "
        "(pentose phosphate, HMP shunt, NADPH, G6PD, transketolase, transaldolase, ribulose, xylulose, PRPP, glutathione, superoxide, free radical) e no NEBLI vivo; "
        "nenhum card cobra esta relação do item")

CARDS = [
 # B1 — destinos da G6P e o que a via entrega
 sh(1794624625753, 'azul', A_, 'G6P segue para a via das pentoses', 3, "lâmina 3 (NEBLI UC01 BQ28)", itens=['L3']),
 ak('hmp-nome', 1475890833194, 'A-aula', A_, 'HMP shunt = via das pentoses', 3, "lâmina 3; varredura HY", itens=['L3']),
 au('destinos-g6p', ORG('<b>Glucose-6-phosphate</b> fates by what the cell needs:<br><br>Storage for later: {{c1::glycogen}}<br>Energy as ATP: {{c1::glycolysis}}<br>NADPH and a sugar for nucleotides: {{c1::pentose phosphate pathway}}'),
    'V-pilar', A_, 'três destinos da G6P', 3, "lâminas 3 e 4; Lehninger 14.5",
    extra='Glucose is trapped as glucose-6-phosphate right after it enters, so this is the branch point.<br>The third route builds and protects instead of yielding energy.',
    itens=['L3', 'L4'], organizador=True, lacuna=LAC_),
 ak('nadph-funcao', 1475890819443, 'V-pilar', A_, 'NADPH para reações redutoras', 4, "lâminas 4, 13 e 29", itens=['L4', 'L13', 'M14', 'L10']),
 ak('ribose-funcao', 1475890826960, 'V-pilar', A_, 'ribose-5-P para nucleotídeos', 4, "lâminas 4, 12 e 28", itens=['L4', 'L12', 'L28', 'L13']),
 sh(1794624627553, 'azul', A_, 'SGLT contra o gradiente', 5, "lâmina 5 (NEBLI UC01 BQ28)", itens=['L5']),
 sh(1794523232394, 'azul', A_, 'GLUT: difusão facilitada', 5, "lâmina 5 (NEBLI UC01 Fisio 07)", itens=['L5']),
 au('sem-atp', 'The <b>pentose phosphate pathway</b> oxidizes glucose yet makes no ATP, because its electrons are captured by {{c1::NADP+}} for biosynthesis instead of going to the respiratory chain',
    'V-pilar', A_, 'via oxida glicose sem ATP', 29, "lâminas 4 e 29; monitoria B Q2; monitoria C Q1; gabarito Q2-Q4",
    extra='All its enzymes are in the cytosol.<br>Oxaloacetate can feed it only after gluconeogenesis turns it into glucose-6-phosphate.',
    itens=['L29', 'L4', 'M16', 'M20', 'M26', 'M32'], lacuna=LAC_),
 ak('tecidos', 1475890848978, 'A-aula', A_, 'tecidos com via ativa', 6, "lâmina 6; monitoria A; Lehninger", itens=['L6', 'M1', 'M45']),
 au('tecidos-produto', ORG('<b>Pentose phosphate pathway</b>, what each tissue uses it for:<br><br>Bone marrow, skin, gut mucosa (dividing): ribose-5-P for {{c1::nucleotides}}<br>Liver, adipose, adrenals, gonads: NADPH for {{c1::reductive biosynthesis}}<br>Red cells, cornea, lens (exposed to O2): NADPH to keep {{c1::glutathione}} reduced'),
    'A-aula', A_, 'produto usado por tecido', 6, "lâmina 6; monitoria A p. 1; gabarito Q6; resumo P2 p. 27; Lehninger 14.5",
    extra='The pathway is the same in all of them, and demand decides which product is kept.<br>Reductive biosynthesis here means fatty acids, cholesterol and steroid hormones.',
    itens=['L6', 'M1', 'M27', 'M33', 'M45', 'L11'], organizador=True, lacuna=LAC_),
 ak('citosol', 1475885151094, 'R-detalhe', A_, 'via no citosol', 7, "lâmina 7; gabarito Q4", itens=['L7', 'M26'],
    extra_add='About 20% of the glucose of a typical cell goes through this pathway.'),
 ak('co2-2nadph', 1475890881661, 'V-pilar', A_, 'G6P → ribulose-5-P: 1 CO2 e 2 NADPH', 8, "lâminas 8, 17 e 47", itens=['L8', 'L17', 'L47']),
 au('nadph-estrutura', 'NADPH differs from NADH only by an extra phosphate on carbon {{c1::2\'}} of the adenosine ribose, a tag that sends NADPH to <b>biosynthetic</b> enzymes and NADH to catabolic ones',
    'A-aula', A_, 'NADPH × NADH: fosfato 2\'', 9, "lâmina 9",
    extra='NADPH is nicotinamide adenine dinucleotide phosphate, reduced form.<br><br>' + IMG('s9'), itens=['L9'], lacuna=LAC_),
 sh(1794623088883, 'azul', A_, 'NADPH em vias anabólicas', 10, "lâmina 10 (NEBLI UC01 BQ27)", itens=['L10', 'M12']),
 au('rbc-sem-mito', 'Red blood cells have no mitochondria, so their only source of the NADPH that keeps {{c1::glutathione}} reduced against H2O2 is the <b>pentose phosphate pathway</b>',
    'V-pilar', A_, 'hemácia depende da via', 11, "lâminas 11 e 26; monitoria A p. 7; Lehninger Quadro 14-4",
    extra='About 10% of their glucose takes this route and the rest goes down glycolysis.<br>Catalase also binds NADPH, which keeps it active.<br><br>' + IMG('s41'),
    itens=['L11', 'L26', 'M9', 'M19', 'M30', 'M12', 'L41'], lacuna=LAC_),
 ak('rbc-10', 1479267268809, 'R-detalhe', A_, '10% da glicose da hemácia na via', 11, "lâmina 11; varredura HY", itens=['L11']),
 ak('prpp', 1476496175184, 'A-aula', A_, 'ribose-5-P → PRPP', 12, "lâminas 12 e 28; varredura (palavra)", itens=['L12', 'L28']),
 ak('mcat-figura', 1556850816231, 'R-detalhe', A_, 'figura da via: ribose-5-P para nucleotídeos', 13, "lâmina 13", origin='AnKing-MCAT', itens=['L13', 'M14', 'L12']),
 # B2 — fase oxidativa
 ak('g6p-ribulose', 1475890872086, 'A-aula', A_, 'G6PD leva G6P a ribulose-5-P', 15, "lâminas 15 e 45", itens=['L45', 'L15']),
 au('fase-unico-sentido', 'Only the <b>oxidative phase</b> is one-way: its two {{c1::dehydrogenase}} steps have a large negative ΔG, while every sugar-reshuffling reaction of the non-oxidative phase is reversible',
    'V-pilar', A_, 'oxidativa irreversível × não oxidativa reversível', 17, "lâminas 7, 17 e 18; monitoria A p. 2-3; Lehninger p. 579",
    extra='So control sits at glucose-6-phosphate dehydrogenase, and the non-oxidative phase just follows mass action.<br>The two phases can run at different rates in the cytosol.',
    itens=['L7', 'L17', 'L18', 'M2', 'M23', 'M28', 'M50', 'M43'], lacuna=LAC_),
 # B3 — fase não oxidativa
 au('nao-ox-reacoes', ORG('<b>Non-oxidative phase</b>, carbon shuffling in order:<br><br>X5P (5C) + R5P (5C), by transketolase: {{c1::sedoheptulose-7-P}} (7C) + G3P (3C)<br>S7P (7C) + G3P (3C), by transaldolase: fructose-6-P (6C) + {{c1::erythrose-4-P}} (4C)'),
    'A-aula', A_, 'reações da fase não oxidativa', 18, "lâminas 4, 18 e 49; monitoria C Q5; resumo P2 p. 28; Lehninger p. 577",
    extra='X5P is xylulose-5-P, R5P ribose-5-P, G3P glyceraldehyde-3-P, S7P sedoheptulose-7-P.<br>Transketolase then joins erythrose-4-P and X5P into fructose-6-P + G3P.<br><br>' + IMG('s18'),
    itens=['L18', 'L4', 'M24', 'M35', 'M48', 'L15'], organizador=True, lacuna=LAC_),
 au('ribose-sem-g6pd', 'Because the non-oxidative reactions are reversible, a dividing cell can make <b>ribose-5-phosphate</b> without glucose-6-phosphate dehydrogenase, from the glycolytic intermediates {{c1::fructose-6-phosphate}} and {{c1::glyceraldehyde-3-phosphate}}',
    'V-prova', A_, 'ribose pela fase não oxidativa', 21, "lâminas 15, 16 e 21; prova q-0291; gabarito Q9",
    extra='With the dehydrogenase blocked (asbestos), ribose is still made, but not without NAD+ (nicotinamide), since glycolysis would stop.<br>No NADPH is made this way.',
    itens=['L21', 'L16', 'L15', 'Q0291', 'M29', 'L50', 'M23'], lacuna=LAC_),
 au('ribulose-destinos', '<b>Ribulose-5-phosphate</b> from the oxidative phase is isomerized to {{c1::ribose-5-phosphate}} for nucleotides or epimerized to {{c1::xylulose-5-phosphate}}, the ketose donor of transketolase',
    'A-aula', A_, 'ribulose-5-P → ribose ou xilulose', 45, "lâmina 45; monitoria A p. 3; Liao p. 6",
    extra='The isomerase is phosphopentose isomerase and the epimerase is ribulose-5-phosphate epimerase.<br>Both are reversible, so the pentoses interconvert freely.',
    itens=['M3', 'L45', 'M41'], lacuna=LAC_),
 ak('isomerase', 1475890894516, 'R-detalhe', A_, 'fosfopentose isomerase', 45, "lâmina 45", itens=['M3']),
 ak('g6pd-nadph', 1475890933862, 'A-aula', A_, 'G6PD forma o primeiro NADPH', 45, "lâmina 45", itens=['L45']),
 au('fase-oxidativa', ORG('<b>Oxidative phase</b> of the pentose phosphate pathway, in order:<br><br>Hexose phosphate oxidized to a lactone, first NADPH: {{c1::glucose-6-phosphate dehydrogenase}}<br>Lactone ring opened by water: {{c1::lactonase}}<br>Acid decarboxylated to ribulose-5-P, second NADPH and CO2: {{c1::6-phosphogluconate dehydrogenase}}'),
    'V-pilar', A_, 'três enzimas da fase oxidativa', 45, "lâminas 15, 45 e 47; apostila p. 3; Liao p. 5",
    extra='Net: glucose-6-P + 2 NADP+ + H2O → ribulose-5-P + CO2 + 2 NADPH.<br><br>' + IMG('s17'),
    itens=['L45', 'L47', 'M31', 'M41', 'L17', 'L8'], organizador=True, lacuna=LAC_),
 au('reciclagem', 'When a cell needs NADPH but not ribose, transketolase and transaldolase rearrange {{c1::six}} pentose phosphates into {{c1::five}} hexose phosphates that re-enter the <b>oxidative phase</b>',
    'V-pilar', A_, '6 pentoses → 5 hexoses', 48, "lâmina 48; monitoria A p. 5-6; monitoria C Q5; Liao p. 7",
    extra='6 × 5 carbons = 5 × 6 carbons, so no carbon is lost in the rearrangement.<br>Without recycling, each glucose would give only 2 NADPH.<br><br>' + IMG('s48'),
    itens=['L48', 'M5', 'M24', 'L22', 'L50', 'M42'], lacuna=LAC_),
 au('oxidacao-completa', 'Oxidizing one glucose completely through the recycling <b>pentose phosphate pathway</b> gives 6 CO2 and {{c1::12}} NADPH, while glycolysis plus the Krebs cycle turn the same carbons into ATP through NADH',
    'A-aula', A_, '12 NADPH × ATP', 30, "lâminas 30 e 48; Liao p. 7",
    extra='The electron acceptor decides the fate: NAD+ leads to ATP, NADP+ to reducing power.',
    itens=['L30', 'L48'], lacuna=LAC_),
 au('tc-ta', 'From a ketose donor to an aldose acceptor, <b>transketolase</b> moves a {{c1::2}}-carbon unit and <b>transaldolase</b> a {{c1::3}}-carbon unit',
    'V-pilar', A_, 'transcetolase 2C × transaldolase 3C', 49, "lâmina 49; monitoria B Q3-Q4; gabarito Q1",
    extra='Transketolase carries its piece on thiamine pyrophosphate (TPP), transaldolase on a lysine of the enzyme.<br>Keto 2, aldo 3.',
    itens=['L49', 'M17', 'M25', 'M4', 'M49', 'M42'], lacuna=LAC_),
 ak('tpp', 1476583290698, 'V-pilar', A_, 'TPP na transcetolase', 49, "lâmina 49; monitoria A p. 4; Lehninger p. 577", itens=['M4', 'M49']),
 # B4 — modos
 au('modos-1', ORG('<b>Pentose phosphate pathway</b>, phase used by demand:<br><br>Ribose-5-P ≫ NADPH (dividing cells): only the {{c1::non-oxidative}} phase<br>NADPH and ribose-5-P equally: mostly the {{c1::oxidative}} phase<br>Prolonged fasting: {{c1::neither}} phase'),
    'V-pilar', A_, 'modos 1 e 2 e jejum', 21, "lâminas 20 e 21; monitoria A p. 7; P2 2023 p. 5; q-0268",
    extra='The oxidative phase alone gives 2 NADPH per ribose-5-P.<br>In fasting there is no lipogenesis and glucose is spared for the brain.<br><br>' + IMG('s21'),
    itens=['L20', 'L21', 'M8', 'M38', 'Q0268'], organizador=True, lacuna=LAC_),
 au('modos-2', ORG('<b>Pentose phosphate pathway</b> with both phases running:<br><br>NADPH ≫ ribose-5-P (fatty acid synthesis): ribose-5-P returns to {{c1::glucose-6-phosphate}}<br>NADPH and ATP: glyceraldehyde-3-P goes down glycolysis to {{c1::pyruvate}}'),
    'V-pilar', A_, 'modos 3 e 4', 22, "lâminas 22 e 23; monitoria A p. 6-7; P2 2023 p. 5; q-0268",
    extra='Recycling lets the same carbons pass the dehydrogenase again for more NADPH.<br>Sending glyceraldehyde-3-P to glycolysis trades that NADPH for ATP.<br><br>' + IMG('s22'),
    itens=['L22', 'L23', 'M8', 'M38', 'Q0268', 'M6'], organizador=True, lacuna=LAC_),
 # B5 — regulação
 ak('limitante', 1475890802493, 'V-pilar', A_, 'G6PD limitante', 24, "lâminas 17 e 24; gabarito Q7", itens=['L24', 'L17']),
 au('g6pd-freio', '<b>Glucose-6-phosphate dehydrogenase</b> is competitively inhibited by its own product, {{c1::NADPH}}, so the pathway runs only as fast as the cell spends reducing power',
    'V-pilar', A_, 'NADPH inibe a G6PD', 24, "lâminas 24 e 51; monitoria B Q1; resumo P2 p. 27; Lehninger p. 580",
    extra='Spending NADPH raises NADP+, which activates the enzyme.<br>Without NADP+ the first reaction cannot run at all.<br>Acetyl-CoA also inhibits it.',
    itens=['L24', 'L51', 'M34', 'M51', 'M28', 'M43', 'L17'], lacuna=LAC_),
 au('pools-nad', 'The <b>NAD</b> pool is kept mostly oxidized, ready to accept electrons from catabolism, and the <b>NADP</b> pool mostly reduced, ready to donate them: NAD+/NADH ≈ {{c1::1000}} and NADP+/NADPH ≈ {{c1::0.1}}',
    'A-aula', A_, 'razões NAD+/NADH e NADP+/NADPH', 31, "lâminas 31 e 24",
    extra='That is why NADH feeds the respiratory chain while NADPH drives fatty acid and cholesterol synthesis.<br>In liver cytosol NADPH:NADP+ reaches about 100:1, a strongly reducing environment.',
    itens=['L31', 'L10', 'L24'], lacuna=LAC_),
 sh(1791729319338, 'verde', A_, 'fígado alimentado: via dá NADPH à síntese de ácido graxo', 52, "lâmina 52 (NEBLI UC03 BQ33)", itens=['L52', 'L22']),
 sh(1791729319463, 'verde', A_, 'NADP+ da síntese de ácido graxo ativa a G6PD', 52, "lâmina 52 (NEBLI UC03 BQ33)", itens=['L52', 'L24', 'M34', 'M51']),
 au('nadph-alto-glicolise', 'When NADPH is made faster than it is used, it inhibits glucose-6-phosphate dehydrogenase and more <b>glucose-6-phosphate</b> is left for {{c1::glycolysis}}',
    'V-prova', A_, 'NADPH alto → mais G6P para a glicólise', 53, "lâmina 53; prova P2 composta p. 7; prova P2 2023 p. 2; monitoria B Q1; q-0267",
    extra='Glucose-6-phosphatase and hexokinase are not affected.<br>Feedback acts at the first committed step of the pathway.',
    itens=['L53', 'M15', 'M37', 'M40', 'Q0267', 'M7'], lacuna=LAC_),
 au('atp-alto-vpp', 'In the <b>fed state</b>, high ATP inhibits phosphofructokinase-1 and favors fatty acid synthesis, whose use of NADPH lifts the brake on the first dehydrogenase, so glucose-6-phosphate is diverted to the {{c1::pentose phosphate}} pathway',
    'A-aula', A_, 'ATP alto → via das pentoses', 53, "lâminas 6 e 53; monitoria C Q2; monitoria A p. 6-7",
    extra='Low ATP does the opposite: glucose-6-phosphate goes down glycolysis to make ATP.<br>Insulin and plenty of glucose set this state.',
    itens=['L53', 'L6', 'M21', 'M7', 'L52'], lacuna=LAC_),
 # B6 — radicais livres e glutationa
 au('fe2-hb', 'By keeping red cell proteins reduced, <b>glutathione</b> also keeps heme iron as {{c1::Fe2+}}, the only form that binds O2',
    'A-aula', A_, 'GSH mantém Fe2+ na hemoglobina', 27, "lâmina 27",
    extra='Heme with Fe3+ is methemoglobin and carries no O2.', itens=['L27'], lacuna=LAC_),
 ak('rbc-nadph-h2o2', 1475890918882, 'V-pilar', A_, 'hemácia: NADPH reduz H2O2 via GSH', 26, "lâminas 11 e 26", itens=['L26', 'L11']),
 sh(1794532892110, 'azul', A_, 'desoxirribose sem 2\'-OH', 33, "lâmina 33 (NEBLI UC01 BM20)", itens=['L33']),
 sh(1794534479856, 'rosa', A_, 'ligação γ na glutationa', 36, "lâmina 36 (NEBLI UC01 BQ06)", itens=['L36']),
 au('gsh-cys', '<b>Glutathione</b> (γ-Glu-Cys-Gly) reduces peroxides with the SH group of its {{c1::cysteine}}, and two oxidized molecules join by a disulfide bond as GSSG',
    'A-aula', A_, 'SH da cisteína é o grupo ativo', 36, "lâmina 36; monitoria C Q3",
    extra='GSH is reduced glutathione and GSSG the oxidized dimer.<br>Glutathione reductase splits GSSG back into 2 GSH using NADPH.<br><br>' + IMG('s36'),
    itens=['L36', 'M22'], lacuna=LAC_),
 sh(1794689228785, 'verde', A_, 'radical = elétron desemparelhado', 37, "lâmina 37 (NEBLI UC01 BQ18)", itens=['L37']),
 au('radical-cadeia', 'A <b>free radical</b> fills its orbital by taking an electron from a neighboring molecule, which then becomes a radical itself, so oxidative damage spreads as a {{c1::chain reaction}}',
    'V-pilar', A_, 'radical propaga em cadeia', 38, "lâminas 37 e 38; monitoria A p. 8",
    extra='That is why one radical can peroxidize many lipids of a membrane.', itens=['L37', 'L38', 'M10'], lacuna=LAC_),
 sh(1794547292557, 'verde', A_, 'redução do O2 elétron a elétron', 39, "lâmina 39 (NEBLI UC01 BQ18)", itens=['L39']),
 sh(1792117368771, 'azul', A_, 'hidroxila o mais danoso', 39, "lâmina 39 (NEBLI UC03 Lesão celular)", itens=['L39']),
 au('vazamento', 'About {{c1::0.2}}% of the O2 reduced by the <b>respiratory chain</b> leaks out as superoxide, because single electrons escape before reaching complex IV',
    'A-aula', A_, '0,2% do O2 vira superóxido', 40, "lâmina 40; monitoria B Q6; gabarito Q12",
    extra='Complex IV gives O2 four electrons at once, so it releases no intermediate.<br>This leak is the main daily source of oxidants.',
    itens=['L40', 'M19', 'M30', 'L39'], lacuna=LAC_),
 sh(1794547293056, 'azul', A_, 'superóxido nos complexos I e III', 40, "lâmina 40 (NEBLI UC01 BQ18)", itens=['L40']),
 sh(1792117369023, 'azul', A_, 'reação de Fenton', 40, "lâmina 40 (NEBLI UC03 Lesão celular)", itens=['L40']),
 sh(1792117369823, 'verde', A_, 'SOD: superóxido → H2O2', 41, "lâmina 41 (NEBLI UC03 Lesão celular)", itens=['L41', 'M44']),
 sh(1792117370072, 'verde', A_, 'catalase e glutationa peroxidase', 41, "lâmina 41; Lehninger Quadro 14-4 (NEBLI UC03 Lesão celular)", itens=['L41', 'M44', 'M47']),
 ak('gpx', 1475890970176, 'A-aula', A_, 'glutationa peroxidase oxida GSH', 41, "lâmina 41; Liao p. 9", itens=['L41', 'M44']),
 ak('gr', 1475890923717, 'A-aula', A_, 'glutationa redutase refaz GSH', 41, "lâmina 41; Liao p. 9", itens=['L41']),
 ak('gr-nadph', 1475890928293, 'A-aula', A_, 'glutationa redutase usa o NADPH da G6PD', 41, "lâminas 26 e 41; monitoria C Q3", itens=['L41', 'M22']),
 sh(1792117369568, 'azul', A_, 'dano: peroxidação e oxidação', 41, "lâmina 41; monitoria A p. 8 (NEBLI UC03 Lesão celular)", itens=['L41', 'M10']),
 sh(1792117370323, 'rosa', A_, 'antioxidantes', 41, "monitoria A p. 9 (NEBLI UC03 Lesão celular)", itens=['M10']),
 # B7 — deficiência de G6PD (exemplo de B6)
 au('hemolise-g6pd', 'In <b>glucose-6-phosphate dehydrogenase</b> deficiency, an oxidant such as primaquine or fava beans causes {{c1::hemolysis}}, because without NADPH glutathione stays oxidized and H2O2 peroxidizes the red cell membrane',
    'V-prova', A_, 'deficiência de G6PD → hemólise', 42, "lâmina 42; prova q-0266 e P2 composta p. 6; monitorias A, B e C; Lehninger Quadro 14-4",
    extra='It is X-linked and the most common enzyme deficiency, about 400 million people.<br>The defect is in the pathway, not in glycolysis or heme.',
    itens=['L42', 'Q0266', 'M9', 'M18', 'M22', 'M39', 'M46', 'M36', 'L26'], lacuna=LAC_),
 ak('malaria', 1478995141903, 'A-aula', A_, 'deficiência de G6PD protege contra malária', 43, "lâmina 43; monitoria B Q5", itens=['L43', 'M18', 'M46'],
    extra_add='The parasite dies from oxidative stress that the host red cell still tolerates.'),
 au('gsh-dissulfeto', '<b>Reduced glutathione</b> restores oxidized proteins by reducing their {{c1::disulfide}} bonds back to SH groups, becoming GSSG itself',
    'A-aula', A_, 'GSH reduz pontes dissulfeto de proteínas', 44, "lâmina 44",
    extra='An enzyme with its cysteines oxidized is inactive until they are reduced again.<br><br>' + IMG('s44'), itens=['L44'], lacuna=LAC_),
 sh(1791743343758, 'azul', A_, 'neutrófilo: NADPH para a NADPH oxidase', 46, "lâmina 46 (NEBLI UC03 Imunologia)", itens=['L46', 'M12']),
 sh(1792240189395, 'rosa', A_, 'burst usa O2', 46, "lâmina 46 (NEBLI UC03 Imunologia)", itens=['L46']),
 sh(1791780361432, 'azul', A_, 'NADPH oxidase faz superóxido', 46, "lâmina 46; monitoria A p. 9 (NEBLI UC03 Imunologia)", itens=['L46', 'M11']),
 sh(1792242115594, 'azul', A_, 'SOD no burst', 46, "monitoria A p. 9 (NEBLI UC03 Imunologia)", itens=['M11']),
 sh(1791780361607, 'azul', A_, 'mieloperoxidase faz HOCl', 46, "lâmina 46; monitoria A p. 9 (NEBLI UC03 Imunologia)", itens=['L46', 'M11']),
 sh(1791780361781, 'rosa', A_, 'HOCl produto final', 46, "lâmina 46 (NEBLI UC03 Imunologia)", itens=['L46']),
 # 17/11 — faltas apontadas pelo revisor único (revisao.json › completude), com os itens da lâmina e da monitoria que o planejamento cobria só em parte
 au('estresse-oxidativo', 'When oxidants make the cell spend NADPH on <b>glutathione</b>, the rising {{c1::NADP+}} stimulates glucose-6-phosphate dehydrogenase, so <u>oxidative stress</u> speeds the pentose phosphate pathway',
    'V-pilar', A_, 'estresse oxidativo acelera a via', 17, "lâmina 17; monitoria A p. 6 (falta do revisor)",
    extra='Glutathione reductase spends NADPH to regenerate GSH, so NADP+ rises.<br>This links the two halves of the lesson: radicals set how fast the pathway runs.',
    itens=['L17', 'M12', 'L26', 'M34'], lacuna=LAC_),
 au('destino-g6p-org', ORG('<b>Glucose-6-phosphate</b> goes where the cell state calls:<br><br>NADPH high (little being spent) or ATP low: {{c1::glycolysis}}<br>ATP high, with fatty acid synthesis spending NADPH: {{c1::pentose phosphate pathway}}'),
    'V-pilar', A_, 'destino da G6P por estado', 53, "lâmina 53; monitoria C Q2; prova P2 composta p. 7 (falta do revisor)",
    extra='High ATP inhibits phosphofructokinase-1, and the NADP+ made by spending NADPH releases glucose-6-phosphate dehydrogenase.',
    itens=['L53', 'M21', 'M7', 'M15', 'Q0267'], organizador=True, lacuna=LAC_),
 # 20/11 — revisão profunda (F-20261120-CLAUDE-11): faltas e rasos achados na auditoria das fontes (revisao-profunda/auditoria.json)
 au('rp-fecho-ciclo', 'In the non-oxidative phase, <b>erythrose-4-P</b> receives two carbons from <u>xylulose-5-P</u> and becomes {{c1::fructose-6-P}}',
    'A-aula', A_, 'fecho do ciclo: 6 pentoses → 5 hexoses', 16, "lâminas 15-16; Lehninger p. 577; Liao p. 7; monitoria C Q5; resumo P2 p. 28 (revisão profunda)",
    extra='<b>Em português</b><br>fructose-6-P = frutose-6-fosfato<br><br>The two leftover glyceraldehyde-3-P (one first isomerized to dihydroxyacetone phosphate) join through aldolase and return to glucose-6-P<br>Six pentoses end as five hexoses',
    itens=['M24', 'M42', 'M48', 'L16', 'Q0291'], lacuna=LAC_),
 au('rp-acao-massas', 'The <b>non-oxidative phase</b> has no regulated enzyme, so <u>the sugar the cell uses up</u> sets its direction by {{c1::mass action}}',
    'A-aula', A_, 'fase não oxidativa regulada por ação de massas', 24, "lâmina 24; Liao p. 8; monitoria gabarito Q7-Q8 (revisão profunda)",
    extra='<b>Em português</b><br>mass action = ação das massas<br><br>Using ribose-5-P pulls flow toward it, and using only NADPH pushes pentoses back to hexoses',
    itens=['M28', 'M43', 'L18'], lacuna=LAC_),
 au('rp-fenton', 'Free <b>Fe²⁺</b> turns {{c1::hydrogen peroxide}} into the <u>hydroxyl radical</u>, the most reactive oxygen species',
    'A-aula', A_, 'Fenton: H2O2 + Fe2+ → hidroxila', 40, "lâminas 39-40; Lehninger Quadro 14-4 (revisão profunda)",
    extra='<b>Em português</b><br>hydrogen peroxide = peróxido de hidrogênio<br><br>This is the Fenton reaction, in which Fe²⁺ becomes Fe³⁺<br>That is why cells keep iron bound to ferritin and transferrin',
    itens=['L40', 'L39'], lacuna=LAC_),
 sh(1794626743672, 'azul', A_, 'FBPase-1: F1,6BP → F6P', 16, "lâmina 16 (NEBLI UC01 BQ16; revisão profunda)", itens=['M24']),
 sh(1792117369271, 'azul', A_, 'radiação ionizante gera hidroxila', 41, "lâmina 41 (NEBLI UC03 Lesão celular; revisão profunda)", itens=['L41']),
 sh(1791647347871, 'azul', A_, 'ATP e citrato inibem a PFK-1', 52, "lâmina 52 (NEBLI UC01 BQ28; revisão profunda)", itens=['L52']),
 sh(1794896360083, 'azul', A_, 'citrato leva acetil-CoA ao citosol', 52, "lâmina 52 (NEBLI UC02 BQ15; revisão profunda)", itens=['L52']),
]

import json as _json
for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções do revisor único, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v
    if _k in ("tc-ta",):
        _c["organizador"] = True

finalizar(CARDS, HERE, BUSCA)

# 16/11: sem figura repetida (MODELOS C5, Anti 1794495621569): cada figura do acervo fica num card só
_P, _GC, _GD = "c369b653b6eee15e6e793c0ab4b31d57.webp", "eb6a9d9998309d0651ac2b77dfc1b226.webp", "b38d738e8ffb7be7e030673ac66e2fd7.webp"
STRIP_IMG = {k: [_P] for k in ("hmp-nome", "nadph-funcao", "ribose-funcao", "tecidos", "co2-2nadph", "g6p-ribulose", "isomerase")}
STRIP_IMG.update({"gpx": [_GC, _GD], "g6pd-nadph": [_GC, _GD], "gr": [_GD], "gr-nadph": [_GC]})

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {
    "sem-atp": "ganho: NADP+ aqui é o aceptor dos elétrons (por que não há ATP); em estresse-oxidativo é o sinal que acelera a via",
    "estresse-oxidativo": "ganho: NADP+ aqui é o sinal que acelera a via sob estresse oxidativo; em sem-atp é o aceptor de elétrons",
    "g6pd-nadph": "ganho: AnKing do primeiro NADPH na reação da G6PD (lâmina 45), enquanto co2-2nadph dá o balanço da fase",
    "atp-alto-vpp": "ganho: o porquê do desvio (ATP alto, PFK-1, consumo de NADPH) que o AnKing do nome da via não dá",
    "fase-oxidativa": "ganho: organizador das três enzimas na ordem (lâmina 45); o AnKing só nomeia a G6PD",
    "hemolise-g6pd": "ganho: aqui o NADPH é o que falta na deficiência e explica a hemólise; em co2-2nadph é o produto da fase oxidativa (revisão profunda 20/11)",
    "g6pd-freio": "ganho: o porquê do controle (produto inibe, NADP+ ativa) que o AnKing 'rate-limiting' não dá",
}
for c in CARDS:  # rotas de busca registradas por autoral (lint: 'busca')
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + LAC_ + "."
REESCRITA_MOTIVOS = {c["key"]: {"Extra": "créditos de imagem tirados do fim, largura responsiva e, quando a mesma figura se repetia em outros AnKing do deck, ela fica num card só (MEMORY §5); texto da frente igual ao original",
                                 "Text": "negrito/sublinhado tirado de dentro da lacuna quando havia (MODELOS-AUTORAL C1); palavras iguais"}
                     for c in CARDS if c["kind"] == "text"}
_SH = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
REESCRITA_MOTIVOS.update({c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"})
REESCRITA_MOTIVOS["malaria"] = {"Text": "negrito/sublinhado tirado de dentro da lacuna quando havia (MODELOS-AUTORAL C1); palavras iguais", "Extra": "créditos tirados e largura responsiva (MEMORY §5); uma linha acrescentada ao Extra (por que o parasita morre), sem apagar o original"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
    "u2bq01-s9.png": "lâmina 9: estrutura do NADPH com o fosfato do C2' da ribose da adenosina em vermelho; mostra a única diferença para o NADH",
    "u2bq01-s17.png": "lâmina 17 (Lehninger 14-21, crédito cortado): fase oxidativa com as três enzimas, os dois NADPH e o CO2, até ribose-5-P",
    "u2bq01-s49.png": "lâmina 49: transcetolase com TPP passando 2C da xilulose-5-P para a ribose-5-P, formando sedoeptulose-7-P e gliceraldeído-3-P (substitui o recorte da lâmina 18, de rótulos cortados na borda)",
    "u2bq01-s23.png": "lâmina 23, modo 4: as duas fases e o gliceraldeído-3-P seguindo a glicólise até piruvato com ATP",
    "u2bq01-s21.png": "lâmina 21, modo 1: só a fase não oxidativa, ribose-5-P feita a partir de F6P e G3P da glicólise",
        "u2bq01-s36.png": "lâmina 36: estrutura da glutationa γ-Glu-Cys-Gly com o SH da cisteína em destaque (legenda do livro cortada)",
    "u2bq01-s41.png": "lâmina 41 (Lehninger Quadro 14-4): O2 → superóxido → H2O2 → hidroxila, glutationa peroxidase e redutase e a G6PD fornecendo NADPH",
    "u2bq01-s44.png": "lâmina 44: GSH reduzindo a ponte dissulfeto de proteína oxidada e NADPH regenerando GSH (legenda cortada)",
    "u2bq01-s48.png": "lâmina 48: esquema 5C/7C/3C/4C/6C das 6 pentoses que viram 5 hexoses na reciclagem",
}
REVISAO = {}
_ESC = {"objetivo": "via das pentoses (NADPH e ribose-5-P), fases, modos, regulação e defesa contra radicais pela glutationa",
          "centrais": ["fase oxidativa", "fase não oxidativa", "modos", "regulação G6PD", "glutationa e ERO"],
          "exemplos": ["deficiência de G6PD"], "outras_aulas": ["síntese de ácido graxo (Lipídios)", "burst respiratório (UC03 Imunologia)"]}
_V = [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]
_ESC["centrais"] = [["núcleo da aula: fases, modos, regulação, glutationa e ERO"] + _V]
ESCOPO = _ESC
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
