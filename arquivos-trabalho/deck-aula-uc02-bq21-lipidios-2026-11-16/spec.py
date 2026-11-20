# Especificação — 15 Metabolismo de lipídios I e II (UC02 P2, Bioquímica; 93 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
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
RUN_ID = "uc02-bq02-20261117a"
SHORT = "u2bq02"
LESSON = "2026-uc02-bioquimica-02-metabolismo-lipidios"
DECK = "NEBLI::UC02::P2::Bioquímica::15 Metabolismo de lipídios"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 17/11/2026"
_FIG = ("s5", "s13", "s15", "s35b", "s39", "s44", "s60")
MEDIA = {f"u2bq02-{k}.png": f"img/u2bq02-{k}.png" for k in _FIG}
IMG = lambda k: f'<br><br><img src="u2bq02-{k}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (17/11/2026): seções do recurso do tema lidas inteiras (B&B Fatty Acids e Ketone Bodies, Bootcamp Lipid Metabolism 11-16, First Aid 39-40, "
         "Sketchy Lipids 01-05; busca/secoes); palavra no NEBLI vivo (cópias por tag NEBLI::source::nid); significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-u2bq02"
LAC_ = ("busquei em AnKing (seções de ácidos graxos, corpos cetônicos e lipólise), AnKing-MCAT e Referências Externas (lipolysis, perilipin, carnitine, beta-oxidation, "
        "ketone bodies, HMG-CoA, citrate shuttle, malic enzyme, acetyl-CoA carboxylase, fatty acid synthase, palmitate, glycerol kinase, phosphatidic acid) e no NEBLI vivo; "
        "nenhum card cobra esta relação do item")
M_ = "AnKing-MCAT"

CARDS = [
 # B1 — por que guardar e como mobilizar
 sh(1794533399335, 'verde', A_, 'gordura guarda mais energia', 3, "lâmina 3 (NEBLI UC01 BQ05)", itens=['L3']),
 sh(1794590089816, 'azul', A_, 'glicogênio guardado com água', 3, "lâmina 3 (NEBLI UC01 BQ25)", itens=['L3']),
 ak('lipases', 1475896675086, 'R-detalhe', A_, 'lipases quebram éster do TAG', 4, "lâmina 4", itens=['L4']),
 sh(1791647349946, 'azul', A_, 'HSL quebra TAG no adiposo', 4, "lâminas 4 e 5 (NEBLI UC03 Integração I)", itens=['L4', 'L5']),
 au('lipolise-pka', 'In fasting, glucagon and epinephrine raise cAMP, and protein kinase A phosphorylates {{c1::perilipin}}, which uncovers the fat droplet, and hormone-sensitive lipase, which hydrolyzes the stored <b>triacylglycerol</b>',
    'V-pilar', A_, 'lipólise por AMPc/PKA', 5, "lâminas 5, 6 e 91; monitoria A p. 1; gabarito Ex. 14; Liao p. 11",
    extra='Perilipin coats the droplet and keeps lipases away until it is phosphorylated.',
    itens=['L5', 'L6', 'L91', 'M1', 'M21', 'M7', 'L67'], lacuna=LAC_),
 au('lipases-ordem', ORG('<b>Adipocyte lipolysis</b>, which lipase removes each fatty acid:<br><br>Triacylglycerol → diacylglycerol: {{c1::adipose triglyceride lipase}}<br>Diacylglycerol → monoacylglycerol: {{c1::hormone-sensitive lipase}}<br>Monoacylglycerol → glycerol + fatty acid: {{c1::monoacylglycerol lipase}}'),
    'A-aula', A_, 'ATGL, HSL, MAG lipase', 5, "lâmina 5",
    extra='Free fatty acids leave the adipocyte bound to albumin, and glycerol goes to the liver.', itens=['L5', 'M25'], organizador=True, lacuna=LAC_),
 sh(1791647350071, 'azul', A_, 'HSL induzida por adrenalina, glucagon, cortisol', 6, "lâminas 6 e 67 (NEBLI UC03 Integração I)", itens=['L6', 'L67', 'M7']),
 sh(1791647354794, 'azul', A_, 'jejum 1-3 dias: músculo e fígado passam a ácido graxo', 6, "lâminas 6 e 32; falta do revisor (HY 1476502637223, cópia viva UC03)", itens=['L6', 'L32']),
 sh(1791647350421, 'azul', A_, 'glicerol vai ao fígado e vira glicose', 6, "lâminas 6 e 7 (NEBLI UC01 BQ16)", itens=['L6', 'L7']),
 au('glicerol-unico', 'Of a <b>triacylglycerol</b>, only the {{c1::glycerol}} can become glucose, because the fatty acids are broken down to acetyl-CoA, which animals cannot turn back into pyruvate',
    'V-pilar', A_, 'só o glicerol vira glicose', 7, "lâmina 7; prova P2 composta p. 7; q-0156",
    extra='Each Krebs turn takes in 2 carbons and releases 2 CO2, so acetyl-CoA gives no net oxaloacetate.<br>Odd-chain fatty acids are the small exception, through propionyl-CoA.',
    itens=['L7', 'Q0156', 'M17'], lacuna=LAC_),
 sh(1791729321388, 'azul', A_, 'glicerol quinase no fígado', 8, "lâmina 8 (NEBLI UC01 BQ16)", itens=['L8', 'L83']),
 sh(1794626739223, 'azul', A_, 'glicerol entra como DHAP', 8, "lâmina 8 (NEBLI UC01 BQ16)", itens=['L8']),
 # B2 — ativação, carnitina e β-oxidação
 ak('matriz', 1556814207414, 'A-aula', A_, 'β-oxidação na matriz', 10, "lâminas 10 e 74", origin=M_, itens=['L74', 'L10']),
 au('sintese-espelho', '<b>Fatty acid synthesis</b> runs β-oxidation in reverse, condensation, reduction, dehydration and reduction, using {{c1::NADPH}} where degradation used FAD and NAD+, and in the cytosol instead of the mitochondrion',
    'V-pilar', A_, 'síntese × degradação em espelho', 10, "lâminas 10, 39 e 74; q-0265",
    extra='Separate compartments and carriers (CoA in degradation, ACP in synthesis) keep the two from running as a futile cycle.' + IMG('s39'),
    itens=['L10', 'L39', 'L74', 'Q0265'], lacuna=LAC_),
 sh(1791729321139, 'azul', A_, 'ácido graxo → acetil-CoA por β-oxidação', 11, "lâmina 11 (NEBLI UC03 Integração II)", itens=['L11', 'L6']),
 au('ativacao-ppi', '<b>Activating a fatty acid</b> to acyl-CoA spends ATP down to AMP, and hydrolysis of the released {{c1::pyrophosphate}} makes the step irreversible, so it costs the equivalent of 2 ATP',
    'V-pilar', A_, 'ativação gasta 2 ATP e é irreversível', 12, "lâminas 12, 22, 68 e 69; gabarito Ex. 2; monitoria A p. 2",
    extra='Acyl-CoA synthetase works in the cytosol, on the outer mitochondrial membrane.<br>Only the activated acyl-CoA can enter the carnitine system.',
    itens=['L12', 'L22', 'L68', 'M7', 'M2'], lacuna=LAC_),
 ak('carnitina-mcat', 1556814277903, 'A-aula', A_, 'acil-CoA usa a carnitina', 13, "lâmina 13", origin=M_, itens=['L13']),
 sh(1791729319038, 'verde', A_, 'malonil-CoA inibe a CAT I', 13, "lâminas 13, 47 e 85 (NEBLI UC03 BQ16)", itens=['L13', 'L47', 'L85', 'M6']),
 au('carnitina-cadeia-longa', 'The <b>inner mitochondrial membrane</b> admits a long-chain fatty acid only after its acyl group is moved onto {{c1::carnitine}}, so without it long-chain fatty acids cannot be oxidized, while short and medium chains still enter',
    'A-aula', A_, 'carnitina obrigatória só para cadeia longa', 13, "lâminas 13 e 70; gabarito Ex. 3",
    extra='Carnitine acyltransferase I forms acylcarnitine outside, a translocase carries it in, and carnitine acyltransferase II gives the acyl back to CoA.' + IMG('s13'),
    itens=['L13', 'L70', 'L71', 'M8'], lacuna=LAC_),
 au('beta-ox-etapas', ORG('<b>Fatty acyl-CoA breakdown</b> in the matrix, what each step of a turn does:<br><br>FAD takes 2 H, forming a trans double bond: {{c1::dehydrogenation}}<br>Water is added across the double bond: {{c1::hydration}}<br>NAD+ turns the β-OH into a ketone: {{c1::oxidation}}<br>CoA then cleaves off acetyl-CoA: thiolysis'),
    'V-pilar', A_, '4 etapas da β-oxidação', 14, "lâminas 14, 15, 16 e 73; Lehninger resumo 17.2; apostila Ex. 5",
    extra='Each turn shortens the chain by 2 carbons and yields 1 FADH2, 1 NADH and 1 acetyl-CoA.<br>It consumes CoA, FAD, NAD+ and water.' + IMG('s15'),
    itens=['L14', 'L15', 'L16', 'L73', 'M2', 'M14', 'M22', 'M26'], organizador=True, lacuna=LAC_),
 ak('tiolise', 1556815901551, 'A-aula', A_, '4ª etapa: tiólise', 14, "lâminas 14 e 15", origin=M_, itens=['L14', 'L15']),
 ak('acil-desidrogenase', 1475982797947, 'A-aula', A_, 'acil-CoA desidrogenase', 15, "lâmina 15", itens=['L15', 'L73']),
 au('anaerobio', '<b>β-oxidation</b> stops without O2, because the FAD and NAD+ it needs at every turn are regenerated only by the {{c1::respiratory chain}}',
    'A-aula', A_, 'β-oxidação depende de O2', 72, "lâmina 72; gabarito Ex. 4",
    extra='So fatty acids cannot fuel anaerobic work, unlike glucose in glycolysis.', itens=['L72', 'M9'], lacuna=LAC_),
 # B3 — rendimento
 sh(1791647349146, 'azul', A_, 'acetil-CoA da β-ox → Krebs ou cetogênese', 17, "lâmina 17 (NEBLI UC03 Integração I)", itens=['L17']),
 ak('sete-voltas', 1556831858434, 'A-aula', A_, 'C16 dá 7 voltas', 18, "lâmina 18", origin=M_, itens=['L18']),
 ak('oito-acetil', 1556831512019, 'A-aula', A_, 'C16 dá 8 acetil-CoA', 18, "lâmina 18", origin=M_, itens=['L18']),
 au('palmitato-atp', '<b>Palmitate</b> gives 8 acetyl-CoA, 7 NADH and 7 FADH2; in the classic count (NADH = 3, FADH2 = 2 ATP) this totals 131 ATP, or a net {{c1::129}} after activation',
    'V-prova', A_, 'palmitato 129 ATP', 21, "lâminas 18 a 22; monitoria A p. 5",
    extra='The 8 acetyl-CoA give 24 NADH, 8 FADH2 and 8 GTP in the Krebs cycle.<br>With the current count (2.5 and 1.5 ATP) the net is 106 ATP.',
    itens=['L18', 'L19', 'L20', 'L21', 'L22', 'M2', 'M5'], lacuna=LAC_),
 sh(1794547300809, 'azul', A_, 'glicose: 38 ATP (contagem clássica)', 27, "lâminas 24 a 27 (NEBLI UC01 BQ17)", itens=['L24', 'L25', 'L26', 'L27']),
 sh(1794625900297, 'rosa', A_, 'piruvato desidrogenase: CO2 e NADH', 25, "lâmina 25 (NEBLI UC01 BQ17)", itens=['L25']),
 sh(1794547304407, 'azul', A_, 'palmitato sem O2 / oligomicina / DNP', 22, "prova P2 composta p. 7 (NEBLI UC01 BQ18)", itens=['M18', 'L72']),
 au('estearato-dnp', 'With the uncoupler <b>2,4-dinitrophenol</b>, oxidizing stearate still yields {{c1::7}} ATP, because β-oxidation and the Krebs cycle keep running but only their 9 GTP are kept, minus 2 for activation',
    'V-prova', A_, 'estearato com DNP', 22, "prova P2 composta p. 7",
    extra='Without O2 or with oligomycin alone the chain stops, NADH piles up and the net is −2 ATP.<br>Oligomycin plus dinitrophenol gives 7 again, since the uncoupler lets the chain run.',
    itens=['M18'], lacuna=LAC_),
 ak('vomit', 1476328373333, 'R-detalhe', A_, 'propionil-CoA pela via VOMIT', 28, "lâmina 28", itens=['L28']),
 sh(1794625915102, 'rosa', A_, 'propionil-CoA pode virar glicose', 28, "lâmina 28 (NEBLI UC01 BQ16)", itens=['L28']),
 sh(1794625915602, 'rosa', A_, 'metilmalonil-CoA mutase com B12', 28, "lâmina 28; Lehninger resumo 17.2 (NEBLI UC01 BQ17)", itens=['L28', 'M26']),
 ak('biotina-propionil', 1476583656234, 'R-detalhe', A_, 'biotina na propionil-CoA carboxilase', 28, "Lehninger resumo 17.2", itens=['M26'],
    fields_override={'Extra': 'Propionyl-CoA (3C) → methylmalonyl-CoA (4C)<br>An epimerase turns D- into L-methylmalonyl-CoA before the B12 mutase makes succinyl-CoA.'}),
 # B4 — corpos cetônicos
 au('oaa-equilibrio', 'Acetyl-CoA from <b>β-oxidation</b> can enter the Krebs cycle only if {{c1::oxaloacetate}} is there to condense with it, which needs carbohydrate breakdown in balance with fat breakdown',
    'V-pilar', A_, 'acetil-CoA precisa de oxaloacetato', 30, "lâminas 30 e 31; monitoria A p. 3; q-0264",
    extra='In fasting and diabetes oxaloacetate is drained into gluconeogenesis, so acetyl-CoA is diverted to ketone bodies.',
    itens=['L30', 'L31', 'M3', 'Q0264'], lacuna=LAC_),
 sh(1791729324238, 'verde', A_, 'jejum: oxaloacetato drenado → corpos cetônicos', 31, "lâmina 31 (NEBLI UC03 Integração II)", itens=['L31', 'M3', 'Q0264', 'M23']),
 ak('cetogenese-oaa', 1476154190117, 'A-aula', A_, 'cetogênese por falta de oxaloacetato', 31, "lâmina 31; varredura HY", itens=['L31', 'M23']),
 sh(1791647349321, 'azul', A_, 'cetogênese no fígado', 32, "lâminas 32 e 35 (NEBLI UC03 Integração I)", itens=['L32', 'L35', 'M27']),
 sh(1791729323138, 'azul', A_, 'corpos cetônicos usados por cérebro, coração e músculo', 32, "lâmina 32 (NEBLI UC03 Integração II)", itens=['L32', 'M27']),
 sh(1791054011671, 'azul', A_, 'DM1: lipólise → corpos cetônicos', 32, "lâmina 32 (NEBLI UC03 Integração II)", itens=['L32']),
 sh(1791647352896, 'azul', A_, 'cérebro usa corpos cetônicos no jejum longo', 32, "lâminas 32 e 75 (NEBLI UC01 BQ16)", itens=['L32', 'L75']),
 ak('cetogenese-inicio', 1476154095169, 'A-aula', A_, 'cetogênese parte do acetil-CoA da β-ox', 33, "lâmina 33", itens=['L33']),
 sh(1791729323438, 'azul', A_, 'três corpos cetônicos', 34, "lâmina 34 (NEBLI UC03 Integração II)", itens=['L34', 'M27']),
 sh(1791729323937, 'rosa', A_, 'acetona eliminada pelos pulmões', 34, "lâmina 34 (NEBLI UC03 Integração II)", itens=['L34']),
 sh(1791729323812, 'azul', A_, 'acetoacetato → β-hidroxibutirato no fígado', 34, "lâmina 34 (NEBLI UC03 Integração II)", itens=['L34', 'L35']),
 sh(1791729323689, 'azul', A_, 'HMG-CoA sintase limitante', 35, "lâmina 35 (NEBLI UC03 Integração II)", itens=['L35', 'L90']),
 sh(1791729324061, 'verde', A_, 'tioforase nos tecidos extra-hepáticos', 35, "lâmina 35 (NEBLI UC03 Integração II)", itens=['L35', 'L90']),
 au('figado-nao-usa', '<b>The liver</b> makes ketone bodies but exports them instead of burning them, because it lacks the {{c1::succinyl-CoA}} transferase that reactivates acetoacetate to acetoacetyl-CoA',
    'V-pilar', A_, 'fígado não usa corpos cetônicos', 35, "lâminas 35 e 90; Lehninger 17.3",
    extra='Heart, muscle, kidney and, in long fasting, brain have the transferase and turn acetoacetate back into 2 acetyl-CoA.' + IMG('s35'),
    itens=['L35', 'L90', 'L32', 'M27'], lacuna=LAC_),
 ak('acetoacetil-krebs', 1476154152770, 'A-aula', A_, 'acetil-CoA do acetoacetil-CoA vai ao Krebs', 35, "lâmina 35", itens=['L35']),
 au('cetoacidose', 'Acetoacetic and β-hydroxybutyric acids are moderately strong acids, so when they accumulate they consume blood {{c1::bicarbonate}} and acidify the urine: <b>ketoacidosis</b>',
    'A-aula', A_, 'cetoacidose', 36, "lâminas 36 e 89; gabarito Ex. 13; Liao p. 18",
    extra='The kidney makes ammonia to neutralize them, and the alkaline reserve falls.<br>Untreated diabetes can raise blood ketones from under 3 to about 90 mg/100 mL.',
    itens=['L36', 'L89', 'M13', 'M23'], lacuna=LAC_),
 # B5 — síntese de ácidos graxos
 au('quando-onde', '<b>Excess</b> dietary carbohydrate and protein becomes fat because surplus acetyl-CoA is turned into fatty acids in the {{c1::cytosol}} of liver and adipose cells and stored as triacylglycerol',
    'A-aula', A_, 'quando e onde se sintetiza ácido graxo', 40, "lâminas 40 e 41",
    extra='Lactating mammary gland, kidney and nervous tissue also synthesize fatty acids.', itens=['L40', 'L41'], lacuna=LAC_),
 au('cetogenicos', '<b>Purely ketogenic amino acids</b>, whose carbons reach only acetyl-CoA or acetoacetyl-CoA and so can feed fatty acids and ketone bodies but never glucose: {{c1::leucine}} and {{c1::lysine}}',
    'A-aula', A_, 'aminoácidos cetogênicos', 42, "lâmina 42",
    extra='Isoleucine, phenylalanine, tryptophan and tyrosine are both ketogenic and glucogenic.', itens=['L42'], lacuna=LAC_),
 au('citrato-sai', '<b>High mitochondrial ATP</b> inhibits isocitrate dehydrogenase, so citrate accumulates and leaves through the tricarboxylate translocase, carrying {{c1::acetyl-CoA}} units to the cytosol',
    'V-pilar', A_, 'ATP alto exporta citrato', 43, "lâminas 43 e 77; gabarito Ex. 8",
    extra='Acetyl-CoA itself cannot cross the inner membrane.<br>In the cytosol, ATP-citrate lyase splits citrate back into acetyl-CoA and oxaloacetate.',
    itens=['L43', 'L77', 'M11'], lacuna=LAC_),
 sh(1791729318437, 'azul', A_, 'citrato sai para o citosol', 43, "lâminas 43 e 44 (NEBLI UC03 Integração II)", itens=['L43', 'L44']),
 sh(1791729318607, 'azul', A_, 'ATP-citrato liase', 44, "lâmina 44 (NEBLI UC01 BQ17)", itens=['L44', 'M4']),
 au('enzima-malica', 'Back from the <b>citrate shuttle</b>, cytosolic oxaloacetate is reduced to malate and then oxidatively decarboxylated to pyruvate by {{c1::malic enzyme}}, which supplies NADPH for fatty acid synthesis',
    'V-pilar', A_, 'enzima málica dá NADPH', 44, "lâminas 44, 78 e 81; monitoria A p. 4; gabarito Ex. 10",
    extra='The pyruvate re-enters the mitochondrion and pyruvate carboxylase makes oxaloacetate again.<br>Malic enzyme and glucose-6-phosphate dehydrogenase both reduce NADP+.' + IMG('s44'),
    itens=['L44', 'L78', 'L81', 'L82', 'M4', 'M12'], lacuna=LAC_),
 ak('nadph-fontes', 1475896526687, 'V-pilar', A_, 'NADPH da via das pentoses e da enzima málica', 81, "lâminas 81, 82 e 64; varredura HY", itens=['L81', 'L82', 'L64']),
 sh(1794895116464, 'verde', A_, 'NADPH para reações redutoras', 82, "lâmina 82 (NEBLI UC02 BQ11 Via das pentoses)", itens=['L82']),
 sh(1791729318861, 'verde', A_, 'ACC: acetil-CoA → malonil-CoA', 47, "lâmina 47 (NEBLI UC03 Integração II)", itens=['L47', 'L46']),
 sh(1792241689622, 'verde', A_, 'ACC limitante da síntese', 47, "lâmina 47 (NEBLI UC03 BQ16)", itens=['L47']),
 ak('acc-biotina', 1475896564265, 'A-aula', A_, 'ACC precisa de ATP, biotina e CO2', 47, "lâmina 47; Liao p. 20", itens=['L47', 'M24']),
 au('malonil-co2', 'The CO2 added to make <b>malonyl-CoA</b> leaves again at the {{c1::condensation}} step, and that decarboxylation drives the joining of 2 carbons to the growing chain',
    'V-pilar', A_, 'CO2 do malonil sai na condensação', 51, "lâminas 46, 47 e 51; monitoria A p. 4",
    extra='Acetyl-CoA is the primer, the first 2-carbon unit; every later unit comes from malonyl-CoA.', itens=['L51', 'L46', 'M4', 'M28'], lacuna=LAC_),
 au('fas-reacoes', ORG('<b>Fatty acid synthase</b>, steps after condensation:<br><br>β-keto group reduced to β-OH by NADPH: {{c1::reduction}}<br>Water removed, forming a double bond: {{c1::dehydration}}<br>Double bond saturated by NADPH: {{c1::reduction}}'),
    'V-pilar', A_, 'redução, desidratação, redução', 52, "lâminas 52 a 54; q-0265; prova P2 2023 p. 2",
    extra='Two NADPH are spent per turn, and the chain grows by 2 carbons.', itens=['L52', 'L53', 'L54', 'Q0265', 'M15', 'M24', 'M28'], organizador=True, lacuna=LAC_),
 ak('fas-nadph', 1475896586329, 'A-aula', A_, 'ácido graxo sintase usa NADPH', 52, "lâminas 52 e 54", itens=['L52', 'L54']),
 au('acp', '<b>Coenzyme A</b> and the {{c1::acyl carrier protein}} of fatty acid synthase hold acyl groups the same way, as thioesters on a phosphopantetheine arm made from vitamin B5',
    'A-aula', A_, 'ACP e CoA', 48, "lâmina 48",
    extra='In degradation the acyl rides on CoA, in synthesis on the acyl carrier protein.', itens=['L48'], lacuna=LAC_),
 sh(1794621310660, 'rosa', A_, 'B5 na CoA e na sintase', 48, "lâmina 48 (NEBLI UC01 BQ17)", itens=['L48']),
 au('fas-complexo', 'In mammals one multienzyme <b>fatty acid synthase</b> passes the growing chain from site to site on its acyl carrier protein, adding 2 carbons per turn until the {{c1::thioesterase}} releases palmitate',
    'A-aula', A_, 'complexo da sintase até palmitato', 56, "lâminas 49, 50, 55 e 56",
    extra='The synthase cannot go past 16 carbons, so palmitate is its product.', itens=['L49', 'L50', 'L55', 'L56'], lacuna=LAC_),
 au('palmitato-custo', 'Making <b>one palmitate</b> takes 8 acetyl-CoA, {{c1::7}} ATP to form the malonyl-CoA and {{c1::14}} NADPH for the reductions',
    'A-aula', A_, 'custo do palmitato', 57, "lâmina 57",
    extra='Seven turns, each with one malonyl-CoA (1 ATP) and two reductions (2 NADPH).', itens=['L57'], lacuna=LAC_),
 au('alongamento', 'Chains <b>longer than 16 carbons</b> are made by elongases in the {{c1::smooth endoplasmic reticulum}}, which add malonyl-CoA carbons with CoA as carrier',
    'R-detalhe', A_, 'alongamento no REL', 58, "lâmina 58; Lehninger resumo 21.1",
    extra='The 4 reactions are the same as in fatty acid synthase: condensation, reduction, dehydration, reduction.', itens=['L58', 'M28'], lacuna=LAC_),
 # B6 — triacilgliceróis
 au('g3p-adiposo', '<b>Adipocytes</b> lack {{c1::glycerol kinase}}, so they build triacylglycerol only from glycerol-3-P made from dihydroxyacetone phosphate, while the liver can also phosphorylate free glycerol',
    'V-pilar', A_, 'adiposo sem glicerol quinase', 59, "lâminas 59, 83 e 84; gabarito Ex. 11",
    extra='So glycerol released by lipolysis goes to the liver instead of being reused in the adipocyte.', itens=['L59', 'L83', 'L84', 'M12'], lacuna=LAC_),
 au('tag-sintese', '<b>Triacylglycerol synthesis</b>: two acyl-CoA esterify glycerol-3-phosphate into {{c1::phosphatidic acid}}, which loses its phosphate to diacylglycerol and takes a third acyl',
    'A-aula', A_, 'glicerol-3-P → ácido fosfatídico → TAG', 60, "lâminas 60 e 61; Lehninger resumo 21.2",
    extra='Phosphatidic acid is also the branch point for membrane glycerophospholipids.', itens=['L60', 'L61', 'M29'], lacuna=LAC_),
 ak('ffa-tag', 1472668212125, 'R-detalhe', A_, 'ácido graxo livre volta a TAG', 61, "lâmina 61", itens=['L61', 'M29']),
 # B7 — regulação
 sh(1791647348796, 'azul', A_, 'ACC + insulina e citrato', 62, "lâminas 62 e 79 (NEBLI UC03 Integração I)", itens=['L62', 'L79', 'M6', 'M11']),
 sh(1791731885378, 'azul', A_, 'insulina ativa ACC por desfosforilação', 62, "lâmina 62; prova P2 composta p. 6 (NEBLI UC03 Integração II)", itens=['L62', 'L80', 'M16', 'M6']),
 sh(1791647348971, 'azul', A_, 'ACC inibida por glucagon e palmitoil-CoA', 62, "lâminas 62, 63 e 80 (NEBLI UC03 Integração I)", itens=['L62', 'L63', 'L80']),
 sh(1791729320636, 'azul', A_, 'glucagon ↓ síntese ↑ lipólise', 63, "lâmina 63 (NEBLI UC03 BQ10)", itens=['L63']),
 au('palmitoil-freio', 'When <b>lipolysis</b> floods the cell with fatty acids, the accumulating {{c1::palmitoyl-CoA}} inhibits acetyl-CoA carboxylase and the citrate transporter, so the cell stops making fat',
    'A-aula', A_, 'palmitoil-CoA freia a síntese', 63, "lâminas 63, 65, 86 e 87",
    extra='Insulin blocks lipolysis, so less palmitoyl-CoA forms and the brake is released.', itens=['L63', 'L65'], lacuna=LAC_),
 au('insulina-ativa', ORG('<b>Insulin</b> pushes glucose carbons toward fatty acids by activating:<br><br>Glycolysis at its committed step: {{c1::phosphofructokinase-1}}<br>Pyruvate → acetyl-CoA in the matrix: {{c1::pyruvate dehydrogenase}}<br>Citrate → acetyl-CoA in the cytosol: {{c1::citrate lyase}}'),
    'V-pilar', A_, 'insulina ativa a síntese', 64, "lâmina 64",
    extra='It also supplies NADPH through the pentose phosphate pathway and malic enzyme.', itens=['L64'], organizador=True, lacuna=LAC_),
 sh(1791729319338, 'azul', A_, 'via das pentoses dá NADPH à síntese no fígado alimentado', 64, "lâmina 64 (NEBLI UC03 Integração II)", itens=['L64']),
 sh(1791729320214, 'azul', A_, 'insulina no adiposo: deposita gordura, inibe lipólise', 65, "lâminas 40 e 65 (NEBLI UC03 Integração II)", itens=['L65', 'L40']),
 sh(1791647350296, 'azul', A_, 'insulina inibe HSL', 65, "lâmina 65 (NEBLI UC03 Integração I)", itens=['L65']),
 ak('insulina-cetoacidos', 1462128264089, 'V-hy', A_, 'insulina inibe cetoácidos', 65, "lâmina 65; varredura HY", itens=['L65']),
 sh(1791731888457, 'azul', A_, 'jejum: malonil-CoA cai e CAT I abre', 85, "lâmina 85; prova P3 composta (NEBLI UC03 Integração II)", itens=['L85', 'M6', 'M20']),
 au('ciclo-futil', 'Fatty acids are not made and burned <b>at once</b> because the {{c1::malonyl-CoA}} formed during synthesis blocks carnitine acyltransferase I, keeping new fatty acids out of the mitochondrion',
    'V-prova', A_, 'malonil-CoA impede ciclo fútil', 85, "lâminas 85 e 79; gabarito Ex. 9 e 12; prova P2 composta p. 6",
    extra='Opposite hormones and separate compartments (cytosol and matrix) add to the separation.', itens=['L85', 'L79', 'M11', 'M12', 'M16'], duplicacao_ok="ganho: o porquê (ciclo fútil) que o associado 1791729319038 não diz", lacuna=LAC_),
 # B8 — exercícios
 au('cerebro-hemacia', '<b>Red cells</b> cannot oxidize fatty acids because they lack mitochondria, and the brain because long-chain fatty acids barely cross the {{c1::blood-brain barrier}}',
    'A-aula', A_, 'hemácia e cérebro não oxidam ácido graxo', 75, "lâmina 75; gabarito Ex. 6",
    extra='So the brain uses glucose and, in prolonged fasting, ketone bodies.', itens=['L75', 'M9'], lacuna=LAC_),
 au('deficit', 'On a <b>calorie deficit</b>, low insulin and high glucagon and epinephrine trigger {{c1::lipolysis}}, so the triacylglycerol stored in white adipose tissue is burned by β-oxidation',
    'R-detalhe', A_, 'emagrecimento pelo déficit', 76, "lâmina 76; gabarito Ex. 7",
    extra='Aerobic exercise raises fatty acid use further, through catecholamines.', itens=['L76', 'M10'], lacuna=LAC_),
 au('colesterol-ldl', 'Cholesterol taken up through <b>LDL receptors</b> represses {{c1::HMG-CoA reductase}}, so when the receptors are defective the liver keeps making cholesterol and plasma LDL stays high',
    'R-detalhe', A_, 'regulação do colesterol', 92, "lâminas 92 e 93; gabarito Ex. 15",
    extra='The enzyme makes mevalonate, the committed step to cholesterol.<br>Familial hypercholesterolemia is the classic receptor defect.', itens=['L92', 'L93', 'M13'], lacuna=LAC_),
 sh(1794689356184, 'verde', A_, 'conversões líquidas entre combustíveis', 93, "q-0156 (NEBLI UC01 BQ27)", itens=['Q0156', 'M17']),
 ak('lpl', 1475966610961, 'R-detalhe', A_, 'lipase lipoproteica libera ácido graxo do quilomícron', 93, "Lehninger resumo 17.1", itens=['M25']),
 # 20/11 — revisão profunda (F-20261120-CLAUDE-11): faltas e rasos da auditoria das fontes (revisao-profunda/auditoria.json), AnKing primeiro
 ak('rp-kcal-gordura', 1476502544746, 'A-aula', A_, '9 kcal por g de gordura', 3, "lâmina 3 (revisão profunda 20/11)", itens=['L3']),
 ak('rp-kcal-cho', 1476500626106, 'R-detalhe', A_, '4 kcal por g de proteína ou carboidrato', 3, "lâmina 3 (revisão profunda 20/11)", itens=['L3']),
 sh(1792240364195, 'azul', A_, 'AMPc ativa a PKA', 5, "lâmina 5 (NEBLI UC03; revisão profunda 20/11)", itens=['L5']),
 sh(1791647352594, 'azul', A_, 'termogenina desacopla', 3, "resumo P2 p. 24-25; prova M19 (NEBLI UC03; revisão profunda 20/11)", itens=['RP2']),
 sh(1795120386024, 'azul', A_, 'termogênese sem tremor no adiposo marrom', 3, "resumo P2 p. 24; prova M19 (NEBLI UC02 Hi03; revisão profunda 20/11)", itens=['RP1']),
 sh(1795120386277, 'azul', A_, 'UCP-1: calor em vez de ATP', 3, "resumo P2 p. 25; prova M19 (NEBLI UC02 Hi03; revisão profunda 20/11)", itens=['RP2']),
 ak('rp-cpt1', 1475982767539, 'A-aula', A_, 'CPT1 forma acilcarnitina', 13, "lâminas 13 e 71; Liao p. 14 (revisão profunda 20/11)", itens=['L13', 'L71', 'M22'],
    fields_override={'Text': '<div><div><div>In the <u>intermembrane space</u>, <b>fatty acyl-CoA</b> is converted to {{c1::fatty acyl-carnitine}} via the enzyme {{c2::carnitine palmitoyltransferase 1}}</div></div></div>'}),
 ak('rp-cpt2', 1475982793287, 'A-aula', A_, 'CPT2 devolve o acil à CoA', 13, "lâminas 13 e 71; Liao p. 14 (revisão profunda 20/11)", itens=['L13', 'L71', 'M22'],
    fields_override={'Text': '<b>Fatty acyl-carnitine</b> is converted into {{c1::fatty acyl-CoA}} via the enzyme {{c2::carnitine palmitoyltransferase 2}}'}),
 ak('rp-volta-rende', 1475982808199, 'V-pilar', A_, 'cada volta: 1 FADH2 e 1 NADH', 18, "lâmina 18 (revisão profunda 20/11)", itens=['L18']),
 au('rp-voltas', 'In an <b>even-chain</b> fatty acid, the <u>last round</u> of β-oxidation starts from {{c1::butyryl-CoA}}',
    'A-aula', A_, 'n/2 − 1 voltas', 18, "lâmina 18; Monitoria B p. 3; prova M18 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>butyryl-CoA = butiril-CoA<br><br>Its thiolysis gives two acetyl-CoA, so C16 yields 8 acetyl-CoA in 7 rounds',
    itens=['L18', 'M18'], lacuna=LAC_),
 sh(1791647347871, 'azul', A_, 'ATP e citrato inibem a PFK-1', 64, "Marzzoco 20.7 (NEBLI UC01 BQ28; revisão profunda 20/11)", itens=['L64']),
 sh(1794625897464, 'azul', A_, 'Krebs: 3 NADH, 1 FADH2, 1 GTP', 19, "lâminas 19 e 26 (NEBLI UC01; revisão profunda 20/11)", itens=['L19', 'L26']),
 sh(1794547299209, 'azul', A_, '3 ATP por NADH, 2 por FADH2', 20, "lâmina 20 (NEBLI UC01; revisão profunda 20/11)", itens=['L20']),
 sh(1794624628453, 'azul', A_, 'glicólise: 2 piruvato, 2 ATP, 2 NADH', 24, "lâmina 24 (NEBLI UC01; revisão profunda 20/11)", itens=['L24'] if False else ['L26']),
 sh(1794578002041, 'azul', A_, 'coenzimas por glicose', 26, "lâminas 24 e 26 (NEBLI UC01; revisão profunda 20/11)", itens=['L26']),
 au('rp-impar', 'The propionyl-CoA from an <b>odd-chain</b> fatty acid reaches succinyl-CoA using biotin and then {{c1::vitamin B12}}, so <u>unlike acetyl-CoA</u> it can feed gluconeogenesis',
    'A-aula', A_, 'ímpar: propionil-CoA', 28, "lâmina 28; Marzzoco 16.2.2 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>vitamin B12 = vitamina B12 (cobalamina)<br><br>The last round of an odd chain releases acetyl-CoA plus propionyl-CoA (C3)',
    itens=['L28'], lacuna=LAC_),
 ak('rp-propionil-carboxilase', 1476328378328, 'A-aula', A_, 'propionil-CoA → metilmalonil-CoA', 28, "lâmina 28 (revisão profunda 20/11)", itens=['L28']),
 au('rp-insaturado', 'The <u>cis</u> bond left by <b>oleate</b> after three rounds blocks {{c1::enoyl-CoA hydratase::enzyme}}, so an isomerase must first make it trans-Δ2',
    'A-aula', A_, 'insaturado: isomerase', 28, "lâmina 28; Marzzoco 16.2.1; Lehninger p. 716 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>enoyl-CoA hydratase = enoil-CoA hidratase<br><br>Double bonds at even positions, as in linoleate, also need a reductase that spends NADPH',
    itens=['L28'], lacuna=LAC_),
 au('rp-cetonicos-coa', 'When <u>oxaloacetate runs out</u>, the liver <b>frees the CoA</b> trapped in acetyl-CoA by making {{c1::ketone bodies}}, so β-oxidation can keep turning',
    'V-pilar', A_, 'para que serve a cetogênese', 31, "lâmina 31; Marzzoco 20.7; Lehninger 17.3 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>ketone bodies = corpos cetônicos<br><br>Heart, muscle and brain then burn them for energy',
    itens=['L31'], lacuna=LAC_),
 sh(1791729318263, 'azul', A_, 'acetil-CoA ativa a piruvato carboxilase', 31, "lâmina 31; q-0286 (NEBLI UC03; revisão profunda 20/11)", itens=['L31']),
 ak('rp-hmg-sintase', 1476154107246, 'A-aula', A_, 'HMG-CoA sintase', 35, "lâminas 35 e 90; Marzzoco p. 219 (revisão profunda 20/11)", itens=['L35', 'L90'],
    fields_override={'Extra': 'Thiolase first joins two acetyl-CoA into acetoacetyl-CoA, the reverse of the last β-oxidation step.<br><br><img style="width:100%;max-width:700px;height:auto" src="fdbf1055d9229d7bc69c5dd70de8cc86.jpg">'}),
 ak('rp-hmg-liase', 1476154113019, 'A-aula', A_, 'HMG-CoA liase → acetoacetato', 35, "lâminas 35 e 90 (revisão profunda 20/11)", itens=['L35', 'L90']),
 ak('rp-bhb-dh', 1476154128899, 'A-aula', A_, 'β-hidroxibutirato → acetoacetato nos tecidos', 35, "lâminas 35 e 90 (revisão profunda 20/11)", itens=['L35', 'L90']),
 ak('rp-cetona-2acetil', 1476154175158, 'R-detalhe', A_, 'um corpo cetônico dá 2 acetil-CoA', 35, "lâmina 35 (revisão profunda 20/11)", itens=['L35']),
 ak('rp-cetogenese-mito', 1476146871125, 'R-detalhe', A_, 'cetogênese na mitocôndria', 35, "lâmina 35; Marzzoco p. 219 (revisão profunda 20/11)", itens=['L35']),
 au('rp-fas-cisteina', 'Before condensing, fatty acid synthase parks the <u>acetyl</u> primer on a {{c1::cysteine::amino acid}} of its <b>ketoacyl synthase</b> domain and loads malonyl onto the acyl carrier protein (ACP)',
    'R-detalhe', A_, 'carga inicial da ácido graxo sintase', 49, "lâmina 49; Marzzoco 16.5 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>cysteine = cisteína<br><br>The acetyl then condenses with malonyl-ACP, releasing CO2',
    itens=['L49'], lacuna=LAC_),
 au('rp-dessaturacao', 'Mammals cannot insert double bonds beyond carbon {{c1::9}} <u>from the carboxyl end</u>, so <b>linoleate</b> (ω-6) and α-linolenate (ω-3) must come from the diet',
    'R-detalhe', A_, 'ácidos graxos essenciais', 49, "Marzzoco 16.6; Lehninger p. 877 (revisão profunda 20/11)",
    extra='Plant desaturases add the Δ12 and Δ15 bonds<br>From linoleate the body makes arachidonate',
    itens=['RP3'], lacuna=LAC_),
 sh(1794533397761, 'azul', A_, 'linoleico e linolênico essenciais', 49, "Marzzoco 16.6 (NEBLI UC01 BQ05; revisão profunda 20/11)", itens=['RP3']),
 ak('rp-colesterol-inicio', 1475977178654, 'R-detalhe', A_, 'colesterol começa de acetil-CoA', 92, "lâmina 92 (revisão profunda 20/11)", itens=['L92']),
 ak('rp-hmgr-limitante', 1475982656325, 'V-pilar', A_, 'HMG-CoA redutase limitante', 93, "lâmina 93 (revisão profunda 20/11)", itens=['L93']),
 ak('rp-hmgr-ativa', 1475982661050, 'A-aula', A_, 'insulina ativa a HMG-CoA redutase', 93, "lâmina 93; Marzzoco 20.8 (revisão profunda 20/11)", itens=['L93'],
    fields_override={'Text': '<div><b><i>HMG-CoA reductase</i></b> is regulated via <u>positive feedback</u> by {{c1::insulin}} and {{c2::thyroxine}}</div>'}),
 ak('rp-hmgr-inibe', 1475982665563, 'A-aula', A_, 'glucagon e colesterol inibem a HMG-CoA redutase', 93, "lâmina 93; Marzzoco 20.8 (revisão profunda 20/11)", itens=['L93', 'L92']),
 ak('rp-colesterol-hmgr', 1475966839844, 'A-aula', A_, 'colesterol alto reduz a atividade da redutase', 93, "lâminas 92-93; gabarito Ex. 15 (revisão profunda 20/11)", itens=['L92', 'L93']),
 ak('rp-colesterol-ldlr', 1475966849447, 'A-aula', A_, 'colesterol alto reduz o receptor de LDL', 93, "lâminas 92-93; gabarito Ex. 15 (revisão profunda 20/11)", itens=['L92', 'L93'],
    fields_override={'Extra': '<u>When cholesterol </u><u>↑ </u><u>in cells:</u><br>↓ HMG CoA Reductase → no synthesis<br>↑  ACAT → storage<br>↓ LDL receptor → no uptake<br><br><u>When cholesterol ↓ in cells:</u><br>↑ HMG CoA Reductase → synthesis<br>↓ ACAT→  no storage<br>↑ LDL receptor → chol uptake'}),
 sh(1794524872589, 'azul', A_, 'LDL entra por fossas de clatrina', 93, "lâminas 92-93 (NEBLI; revisão profunda 20/11)", itens=['L92']),
 ak('rp-lisossomo', 1475966816928, 'R-detalhe', A_, 'lisossomo libera colesterol do LDL', 93, "lâminas 92-93 (revisão profunda 20/11)", itens=['L92']),
 ak('rp-acat', 1475966832878, 'R-detalhe', A_, 'ACAT esterifica colesterol', 93, "lâmina 93 (revisão profunda 20/11)", itens=['L93'],
    fields_override={'Text': '<div><div><div>Inside the <u>hepatocyte</u>, <b>cholesterol</b> may be converted to {{c2::cholesteryl esters}} via the enzyme {{c3::acyl-cholesterol acyltransferase}} for storage</div></div></div>'}),
]

for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções do revisor único, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v

finalizar(CARDS, HERE, BUSCA)

# sem figura repetida: cada figura do acervo num card só (preenchido após o build, se houver repetição)
STRIP_IMG = {"acil-desidrogenase": ["ad2729aecb1958f43aa4f15be8b16774.jpg"], "acc-biotina": ["ad2729aecb1958f43aa4f15be8b16774.jpg"], "fas-nadph": ["ad2729aecb1958f43aa4f15be8b16774.jpg"], "translocase": ["ad2729aecb1958f43aa4f15be8b16774.jpg"], "biotina-propionil": ["a02a5a551edc905ded7f263c98b6c691.jpg"], "acetoacetil-krebs": ["69198febe9e563f42730eb3271b41ded.jpg"]}
STRIP_IMG.update({'rp-cpt2': ['ad2729aecb1958f43aa4f15be8b16774.jpg'], 'biotina-propionil': ['56f0724af907c9dca7f8c630e64ad450.jpg'],
  **{k: ['69198febe9e563f42730eb3271b41ded.jpg', 'fdbf1055d9229d7bc69c5dd70de8cc86.jpg'] for k in ('rp-bhb-dh', 'rp-cetogenese-mito', 'rp-cetona-2acetil', 'rp-hmg-liase')},
  'rp-hmg-sintase': ['69198febe9e563f42730eb3271b41ded.jpg'],
  **{k: ['40f34b59b0af31eefc0e9f710643631e.jpg'] for k in ('rp-colesterol-inicio', 'rp-hmgr-ativa', 'rp-hmgr-inibe')}})  # revisão profunda 20/11: figura repetida
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + LAC_ + "."
REESCRITA_MOTIVOS = {c["key"]: {"Extra": "créditos de imagem tirados do fim, largura responsiva e, quando a mesma figura se repetia em outros AnKing do deck, ela fica num card só (MEMORY §5); texto da frente igual ao original",
                                 "Text": "negrito/sublinhado tirado de dentro da lacuna quando havia (MODELOS-AUTORAL C1); palavras iguais"}
                     for c in CARDS if c["kind"] == "text"}
_SH = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
REESCRITA_MOTIVOS.update({c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"})
# revisão profunda 20/11 (revisao-profunda/qualidade.json)
REESCRITA_MOTIVOS["rp-colesterol-ldlr"] = {"Text": REESCRITA_MOTIVOS["rp-colesterol-ldlr"]["Text"], "Extra": "erro factual corrigido na cópia: com colesterol alto a HMG-CoA redutase cai e não há síntese ('→ no synthesis'; o original dizia '→ synthesis', contradizendo o irmão 1475966839844); resto do Extra preservado"}
REESCRITA_MOTIVOS["biotina-propionil"] = {"Text": REESCRITA_MOTIVOS["biotina-propionil"]["Text"], "Extra": "figura retirada (mostrava síntese de ácidos graxos, não o propionil-CoA) e linha da epimerase D → L acrescentada logo abaixo da linha original (Marzzoco 16.2.2)"}
for _k in ('rp-cpt1', 'rp-cpt2', 'rp-hmgr-ativa', 'rp-acat'):
    REESCRITA_MOTIVOS[_k] = {'Text': 'lacuna reduzida a no máximo 3 palavras tirando a sigla entre parênteses de dentro dela (MODELOS-AUTORAL B4; revisão profunda 20/11); palavras iguais', 'Extra': REESCRITA_MOTIVOS[_k]['Extra']}
REESCRITA_MOTIVOS["rp-hmg-sintase"] = {"Text": REESCRITA_MOTIVOS["rp-hmg-sintase"]["Text"], "Extra": "linha da tiolase acrescentada acima da figura (Marzzoco p. 219) e figura da via repetida retirada; a outra figura do original fica"}
VERSO = {}
DUPLICACAO = {
    "estearato-dnp": "ganho: 7 ATP do estearato com desacoplador; em sete-voltas o 7 é o número de voltas do palmitato",
    "cetogenese-oaa": "ganho: AnKing HY da cetogênese por falta de oxaloacetato; oaa-equilibrio explica a condição de entrada no Krebs",
    "malonil-co2": "ganho: aqui malonil-CoA é o doador das unidades de 2 carbonos (revisão profunda 20/11); em ciclo-futil é o inibidor da carnitina aciltransferase I",
    "rp-bhb-dh": "ganho: aqui o acetoacetato nasce do β-hidroxibutirato nos tecidos que usam; em rp-hmg-liase nasce do HMG-CoA no fígado (revisão profunda 20/11)",
    "cerebro-hemacia": "ganho: aqui a falta de mitocôndria explica por que a hemácia não oxida ácido graxo; em rp-cetogenese-mito é o lugar da cetogênese",
    "rp-colesterol-inicio": "ganho: acetil-CoA como ponto de partida do colesterol; em cetogenese-inicio é o ponto de partida dos corpos cetônicos",
    "rp-hmgr-limitante": "ganho: AnKing da enzima limitante; colesterol-ldl cobra a repressão dela pelo colesterol captado",
    "citrato-sai": "ganho: acetil-CoA exportado pelo citrato; em cetogenese-inicio é o substrato da cetogênese",
}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
    "u2bq02-s5.png": "lâmina 5: receptor, AMPc, PKA fosforilando perilipina e HSL e as três lipases (ATGL, HSL, MAG lipase) em ordem",
    "u2bq02-s13.png": "lâmina 13 (Lehninger 17-6, crédito cortado): carnitina aciltransferase I, translocase e II entre citosol e matriz",
    "u2bq02-s15.png": "lâmina 15 (Bayardo): as 4 reações da β-oxidação com FAD, NAD+ e as enzimas",
    "u2bq02-s35b.png": "lâmina 35, painel de aproveitamento (músculo, coração): β-cetoacil-CoA transferase com succinil-CoA e tiolase até 2 acetil-CoA",
    "u2bq02-s60.png": "lâmina 60: glicerol-3-P acilado duas vezes (aciltransferase, acil-CoA sintetase) até ácido fosfatídico",
    "u2bq02-s39.png": "lâmina 39: degradação (oxidação, hidratação, oxidação, quebra) lado a lado com a síntese (condensação, redução, desidratação, redução)",
    "u2bq02-s44.png": "lâmina 44: lançadeira do citrato com citrato liase, malato, enzima málica (NADPH) e piruvato voltando à mitocôndria",
}
REVISAO = {}
_V = [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]
ESCOPO = {"objetivo": "guardar, mobilizar, oxidar e sintetizar ácidos graxos e triacilglicerol, corpos cetônicos e regulação",
          "centrais": [["núcleo da aula: lipólise, β-oxidação, corpos cetônicos, síntese e regulação"] + _V],
          "exemplos": ["cetoacidose diabética", "caso clínico de obesidade"], "outras_aulas": ["via das pentoses (NADPH)", "integração metabólica (UC03)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
