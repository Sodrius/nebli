# Especificação — 29 Metabolismo do glicogênio (UC02 P3, Bioquímica; 41 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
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
RUN_ID = "uc02-bq05-20261119a"
SHORT = "u2bq05"
LESSON = "2026-uc02-bioquimica-05-metabolismo-glicogenio"
DECK = "NEBLI::UC02::P3::Bioquímica::29 Metabolismo do glicogênio"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 19/11/2026"
_FIG = ("s7", "s20", "s21", "s32", "s38")
MEDIA = {f"u2bq05-{k}.png": f"img/u2bq05-{k}.png" for k in _FIG}
IMG = lambda k: f'<br><br><img src="u2bq05-{k}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (19/11/2026): seções do recurso do tema lidas inteiras (First Aid 35 Glycogen regulation, 36 Glycogen, 37 Glycogen storage diseases; B&B Glycogen; Bootcamp Glycogen 01-03; busca/secoes); palavra no NEBLI vivo (glycogen, phosphorylase, glycogenin, GSK3, PP1, GLUT4, hexokinase II); significado. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-u2bq05"
LAC_ = ("busquei nas seções de glicogênio do AnKing (First Aid, B&B, Bootcamp, Physeo, Pixorize, Sketchy, NinjaNerd), em Referências Externas e no NEBLI vivo (UC01 BQ16/21/25/27/28, UC03 Ação hormonal e Integração); nenhum card cobra esta relação do item")
M_ = "AnKing-MCAT"

CARDS = [
 # B1 — por que guardar glicose como glicogênio
 sh(1794895116214, 'azul', A_, 'três destinos da G6P', 2, "lâmina 2; monitoria A p. 4-5 (NEBLI UC02 Pentoses)", itens=['L2', 'M7']),
 sh(1794592657805, 'azul', A_, 'polímeros de glicose por ligação', 3, "lâminas 3 e 4 (NEBLI UC01 BQ25 Carboidratos)", itens=['L3', 'L4']),
 sh(1794592251009, 'rosa', A_, 'a ligação decide a forma: celulose', 4, "lâmina 4 (NEBLI UC01 BQ25)", itens=['L4']),
 au('figado-musculo', 'Liver glycogen is broken down to keep <b>blood glucose</b> up for the whole body, whereas glycogen stored in {{c1::skeletal muscle}} fuels only the contraction of the fibers that hold it',
    'V-pilar', A_, 'glicogênio do fígado × do músculo', 5, "lâminas 5, 8 e 29; Lehninger 15.5; gabarito ex. 8",
    extra='Liver keeps 50 to 100 g, about 10% of its mass.<br>Muscle keeps about 2% of its mass, but its large total mass holds more glycogen than the liver.',
    itens=['L5', 'L8', 'M19', 'M33'], lacuna=LAC_),
 sh(1791647345743, 'verde', A_, 'glicogênio hepático mantém a glicemia', 5, "lâminas 5 e 8 (NEBLI UC01 BQ16)", itens=['L5', 'L8']),
 sh(1794592256206, 'verde', A_, 'α-1,4 e α-1,6', 6, "lâmina 6; Liao p. 42 (NEBLI UC01 BQ25)", itens=['L6', 'M27']),
 sh(1794592658048, 'azul', A_, 'uma ponta redutora presa à glicogenina', 7, "lâmina 7; gabarito ex. 1; Liao p. 42 (NEBLI UC01 BQ25)", itens=['L7', 'M14', 'M27']),
 sh(1794592658905, 'verde', A_, 'muitas pontas não redutoras, liberação rápida', 7, "lâmina 7; monitoria A p. 1; P3 (NEBLI UC01 BQ25)", itens=['L7', 'M1', 'M24']),
 au('pontas', 'With its <b>reducing end</b> anchored to glycogenin, a glycogen chain can only grow or be shortened at its {{c1::non-reducing}} ends',
    'A-aula', A_, 'onde se faz e se quebra glicogênio', 7, "lâmina 7; gabarito ex. 1; Liao p. 42",
    extra='The bond that ties the first glucose to a tyrosine of glycogenin is neither α-1,4 nor α-1,6.' + IMG('s7'), itens=['L7', 'M14'], lacuna=LAC_),
 sh(1794590089816, 'rosa', A_, 'glicogênio pesa mais água que gordura', 3, "P3 composta p. 12-13 (NEBLI UC01 BQ25)", itens=['M24']),
 sh(1791054011372, 'azul', A_, 'GLUT4 levado à membrana pela insulina', 8, "gabarito ex. 7-8 (NEBLI UC01 BQ28)", itens=['M18', 'M19']),
 sh(1794624626453, 'azul', A_, 'transportadores de glicose por tecido', 8, "gabarito ex. 7 (NEBLI UC01 BQ28)", itens=['M18']),
 # B2 — degradação
 ak('limitante-degradacao', 1474253651773, 'A-aula', A_, 'fosforilase limita a degradação', 11, "lâminas 11 e 22", itens=['L11', 'L22']),
 au('fosforolise', '<b>Glycogen phosphorylase</b> cleaves the α-1,4 bond with inorganic phosphate instead of water, so glucose leaves already phosphorylated as {{c1::glucose-1-phosphate}} and cannot escape the cell',
    'V-pilar', A_, 'fosforólise', 12, "lâmina 12; monitoria A p. 3; Liao p. 47; gabarito ex. 3",
    extra='This saves the ATP that hexokinase would spend on free glucose.<br>The enzyme uses pyridoxal phosphate (vitamin B6) as coenzyme.', itens=['L12', 'M5', 'M30', 'M15'], lacuna=LAC_),
 au('fosfoglicomutase', '<b>Glucose-1-phosphate</b> released from glycogen enters glycolysis only after {{c1::phosphoglucomutase}} moves its phosphate from carbon 1 to carbon 6',
    'A-aula', A_, 'fosfoglicomutase', 13, "lâminas 10, 11 e 13; monitoria A p. 1 e 3; gabarito ex. 5",
    extra='The reaction is reversible, so the same enzyme feeds glycogen synthesis in the opposite direction.', itens=['L13', 'L10', 'L11', 'M2', 'M28'], lacuna=LAC_),
 ak('para-4', 1474253713155, 'A-aula', A_, 'fosforilase para a 4 resíduos', 14, "lâmina 14; monitoria A p. 3", itens=['L14', 'M5', 'M30']),
 ak('transfere-3', 1474253718794, 'A-aula', A_, 'desramificadora transfere 3', 14, "lâmina 14; monitoria A p. 4", itens=['L14', 'M6']),
 ak('glicose-livre', 1474253724106, 'A-aula', A_, 'α-1,6 glicosidase libera glicose livre', 14, "lâmina 14; monitoria A p. 4; Lehninger 15.4", itens=['L14', 'M6', 'M32']),
 ak('dextrina-limite', 1474253740038, 'A-aula', A_, 'dextrina-limite', 14, "lâmina 14", itens=['L14']),
 sh(1794626744972, 'verde', A_, 'glicose-6-fosfatase libera glicose', 11, "lâmina 11; monitoria A p. 4-5 (NEBLI UC01 BQ16)", itens=['L11', 'M7']),
 sh(1791647348371, 'rosa', A_, 'glicose-6-fosfatase no retículo', 11, "lâmina 11; Lehninger 15.4 (NEBLI UC01 BQ16)", itens=['L11', 'M32']),
 sh(1791647351870, 'azul', A_, 'glicogenólise muscular dá G6P', 11, "lâmina 11 (NEBLI UC03 Integração I)", itens=['L11', 'L5']),
 sh(1791647348245, 'verde', A_, 'músculo sem glicose-6-fosfatase', 29, "lâmina 29; P3 p. 14 (NEBLI UC01 BQ16)", itens=['L29', 'M7', 'M25']),
 sh(1794626750298, 'azul', A_, 'glucagon: G6P hepática não vai à glicólise', 26, "monitoria A p. 7 (NEBLI UC01 BQ16)", itens=['M10', 'L26']),
 sh(1794626738471, 'rosa', A_, 'glicogênio hepático dura ~8 h de jejum', 5, "lâmina 5 (NEBLI UC01 BQ16)", itens=['L5']),
 # B3 — síntese
 au('udp-glicose', 'Glucose-1-phosphate cannot form the <b>glycosidic bond</b> by itself, so it is activated with UTP into {{c1::UDP-glucose}}, and hydrolysis of the released pyrophosphate makes this step irreversible',
    'V-pilar', A_, 'UDP-glicose', 18, "lâminas 16 e 18; monitoria A p. 1; Liao p. 43-44",
    extra='The enzyme is UDP-glucose pyrophosphorylase (Leloir, Nobel 1970).', itens=['L18', 'L16', 'M2', 'M28'], lacuna=LAC_),
 ak('limitante-sintese', 1474253648328, 'A-aula', A_, 'sintase limita a síntese', 19, "lâminas 19 e 22; monitoria A p. 2", itens=['L19', 'L22', 'M3']),
 ak('sintase-14', 1474253687945, 'A-aula', A_, 'sintase forma α-1,4', 19, "lâmina 19; Liao p. 45", itens=['L19', 'M28']),
 au('glicogenina', '<b>Glycogen synthase</b> can only lengthen an existing chain, so each new particle starts on {{c1::glycogenin}}, which attaches the first glucoses to one of its own tyrosines',
    'V-prova', A_, 'glicogenina inicia', 21, "lâminas 19 e 21; monitoria A p. 2; Lehninger 15.4; prova P3 composta p. 11",
    extra='After about 6 to 8 residues the synthase takes over.<br>Without glycogenin-1, muscle and heart cells are left with almost no glycogen.' + IMG('s21'), itens=['L21', 'L19', 'M3', 'M23', 'M32'], lacuna=LAC_),
 au('ramificadora', 'When a <b>linear chain</b> reaches about 12 to 14 residues, a block of it is moved inward and joined by an α-1,6 bond by the {{c1::branching enzyme}}, creating a new non-reducing end',
    'A-aula', A_, 'enzima ramificadora', 20, "lâmina 20; monitoria A p. 2; Liao p. 46",
    extra='More branches make glycogen more soluble and give more ends for synthesis and breakdown at once.' + IMG('s20'), itens=['L20', 'M4', 'M29'], lacuna=LAC_),
 au('custo-sintese', 'Adding one glucose to glycogen costs {{c1::2}} ATP: one for <b>hexokinase</b> and one to turn the released UDP back into UTP',
    'A-aula', A_, 'custo da síntese', 23, "lâminas 16 e 23; gabarito ex. 6",
    extra='Breakdown spends no ATP, because phosphorolysis gives glucose-1-phosphate directly.', itens=['L23', 'L16', 'M17'], lacuna=LAC_),
 # B4 — regulação
 sh(1791054011246, 'azul', A_, 'glucagon: glicogenólise e gliconeogênese', 26, "lâmina 26 (NEBLI UC03 Ação hormonal)", itens=['L26', 'L25']),
 sh(1791729316389, 'azul', A_, 'insulina guarda glicogênio', 26, "lâminas 26 e 40 (NEBLI UC03 Ação hormonal)", itens=['L26', 'L40']),
 sh(1791647349446, 'verde', A_, 'glucagon no fígado, adrenalina no músculo', 25, "lâmina 25; gabarito ex. 8; monitoria A p. 6 (NEBLI UC03)", itens=['L25', 'M19', 'M9']),
 sh(1791647344895, 'verde', A_, 'fosforilase fosforilada = ativa', 27, "lâminas 27 e 39 (NEBLI UC01 BQ21)", itens=['L27', 'L39', 'M31']),
 sh(1792240370195, 'azul', A_, 'fosforilase desfosforilada = inativa', 27, "lâmina 27 (NEBLI UC01 BQ21)", itens=['L27']),
 sh(1791647345145, 'verde', A_, 'sintase fosforilada = inativa', 39, "lâmina 39 (NEBLI UC01 BQ21)", itens=['L39', 'M31']),
 sh(1792240369692, 'azul', A_, 'sintase desfosforilada = ativa', 39, "lâmina 39 (NEBLI UC03)", itens=['L39']),
 au('efeito-oposto', 'Because phosphorylation turns <b>glycogen phosphorylase</b> on and glycogen synthase off, one hormonal signal starts breakdown and stops synthesis together, avoiding a {{c1::futile}} cycle',
    'V-pilar', A_, 'regulação recíproca', 39, "lâminas 24, 25 e 39; monitoria A p. 6",
    extra='Insulin does the opposite through dephosphorylation of both enzymes.', itens=['L39', 'L24', 'L25', 'M9'], lacuna=LAC_),
 sh(1794659934150, 'azul', A_, 'fosforilase quinase: b → a', 27, "lâmina 27; gabarito ex. 2 (NEBLI UC01 BQ21)", itens=['L27', 'M15']),
 sh(1791647351996, 'azul', A_, 'AMP ativa a fosforilase muscular', 28, "lâmina 28 (NEBLI UC03)", itens=['L28']),
 sh(1792240369945, 'azul', A_, 'ATP e G6P freiam a fosforilase', 28, "lâmina 28; gabarito ex. 4 (NEBLI UC03)", itens=['L28', 'M16']),
 sh(1794623083532, 'azul', A_, 'Ca2+ e adrenalina no músculo', 28, "lâmina 28; monitoria A p. 6 (NEBLI UC01 BQ27)", itens=['L28', 'M9']),
 au('alosteria-tecido', '<b>Liver</b> phosphorylase is switched off by {{c1::glucose}}, whereas muscle phosphorylase is switched on by AMP, because liver glycogen exists to supply the blood and muscle glycogen to supply its own ATP',
    'V-prova', A_, 'alosteria por tecido', 30, "lâminas 28 e 30; gabarito ex. 12",
    extra='AMP barely changes in the liver, so the liver enzyme ignores it.', itens=['L30', 'L28', 'M22'], lacuna=LAC_),
 sh(1791647348495, 'azul', A_, 'fosforilase hepática insensível ao AMP', 30, "lâmina 30 (NEBLI UC03)", itens=['L30']),
 sh(1791647345020, 'azul', A_, 'glicose leva a fosforilase a ao estado T', 30, "lâminas 30 e 37 (NEBLI UC03)", itens=['L30', 'L37']),
 sh(1791647350546, 'rosa', A_, 'adrenalina via receptor β', 32, "lâmina 32 (NEBLI UC03)", itens=['L32']),
 au('cascata', ORG('<b>Glucagon</b> on the hepatocyte, signal in order:<br><br>Second messenger made by adenylyl cyclase: {{c1::cyclic AMP}}<br>Kinase it activates: {{c1::protein kinase A}}<br>Kinase that then converts phosphorylase b to a: {{c1::phosphorylase kinase}}'),
    'V-pilar', A_, 'cascata do AMPc', 32, "lâmina 32; gabarito ex. 2, 3 e 11; Lehninger 15.5; Liao p. 49",
    extra='Each step is an enzyme, so the signal is amplified at every level.<br>Epinephrine starts the same cascade in muscle.' + IMG('s32'), itens=['L32', 'M15', 'M21', 'M31', 'M33', 'M34'], organizador=True, lacuna=LAC_),
 sh(1791731887453, 'azul', A_, 'PKA ativa fosforilase quinase e inativa sintase', 32, "lâmina 32; monitoria A p. 6-7 (NEBLI UC03)", itens=['L32', 'M10', 'M21']),
 au('inibidor-1', 'During fasting or exercise, protein kinase A phosphorylates {{c1::inhibitor-1}}, which then blocks <b>protein phosphatase 1</b> and keeps the breakdown enzymes phosphorylated',
    'A-aula', A_, 'PKA bloqueia a PP1', 34, "lâmina 34; monitoria A p. 5-6",
    extra='Without the phosphatase, the activated state of breakdown lasts.', itens=['L34', 'M8'], lacuna=LAC_),
 au('pde', 'To stop <b>glycogen breakdown</b>, {{c1::phosphodiesterase}} converts cyclic AMP into AMP, so protein kinase A returns to its inactive form',
    'A-aula', A_, 'fosfodiesterase desliga', 35, "lâminas 35, 36 e 40; gabarito ex. 4 e 10",
    extra='Insulin activates phosphodiesterase, one of its ways of ending the glucagon signal.', itens=['L35', 'L36', 'L40', 'M16', 'M21'], lacuna=LAC_),
 sh(1791647349819, 'verde', A_, 'insulina ativa a PP1', 36, "lâminas 36 e 40 (NEBLI UC03)", itens=['L36', 'L40', 'M8', 'M16']),
 au('sensor-glicose', 'In the liver, glucose bound to phosphorylase a exposes its phosphate to <b>protein phosphatase 1</b>, so the phosphatase is freed to activate {{c1::glycogen synthase}}',
    'A-aula', A_, 'fosforilase como sensor de glicose', 37, "lâmina 37; Lehninger 15.5",
    extra='High glucose therefore switches the liver from breakdown to storage without any hormone.', itens=['L37'], lacuna=LAC_),
 sh(1791729317761, 'verde', A_, 'insulina inativa a GSK3', 38, "lâminas 38 e 40; monitoria A p. 5; P3 p. 14 (NEBLI UC03)", itens=['L38', 'L40', 'M8', 'M25', 'M26']),
 sh(1791647352121, 'azul', A_, 'sintase ativada por insulina e G6P', 38, "lâmina 38; monitoria A p. 5 (NEBLI UC03)", itens=['L38', 'M8']),
 ak('sintase-freada', 1474253702427, 'A-aula', A_, 'sintase freada por glucagon e adrenalina', 38, "lâmina 38", itens=['L38']),
 au('g6p-pp1', 'After a meal, liver glucose-6-phosphate accumulates and directly activates {{c1::protein phosphatase 1}}, which dephosphorylates and switches on <b>glycogen synthase</b>',
    'A-aula', A_, 'G6P ativa a PP1', 38, "lâmina 38; monitoria A p. 5",
    extra='This allosteric switch adds to insulin, so a high glucose load alone favors storage.' + IMG('s38'), itens=['L38', 'M8'], lacuna=LAC_),
 au('hexoquinase-ii', '<b>Insulin</b> raises glucose storage in muscle partly by inducing synthesis of {{c1::hexokinase II}}, which traps the incoming glucose as glucose-6-phosphate',
    'V-prova', A_, 'insulina induz hexoquinase II', 40, "Lehninger 15.5; P3 composta p. 14; Exercícios II Q3",
    extra='GLUT4 brings the glucose in, hexokinase II phosphorylates it and glycogen synthase stores it.', itens=['M25', 'M26', 'M33', 'L40'], lacuna=LAC_),
 # B5 — glicogenoses como exemplo
 ak('von-gierke', 1474253784387, 'A-aula', A_, 'Von Gierke: glicose-6-fosfatase', 41, "lâmina 41; monitoria A p. 8", itens=['L41', 'M11']),
 # 20/11 revisão profunda: gierke-mecanismo retirado (consequência derivável; mecanismo em g6p-pp1, hipoglicemia em von-gierke)
 ak('cori', 1474253837734, 'A-aula', A_, 'Cori: dextrina-limite', 41, "lâmina 41; monitoria A p. 8-9", itens=['L41', 'M12']),
 ak('andersen', 1474253851366, 'R-detalhe', A_, 'Andersen: ramificadora', 41, "lâmina 41", itens=['L41']),
 au('glicogenoses', ORG('<b>Glycogen storage diseases</b>, by the enzyme that is missing:<br><br>Lysosomal α-1,4-glucosidase, glycogen trapped in lysosomes: {{c1::Pompe}}<br>Muscle phosphorylase, cramps in intense exercise: {{c1::McArdle}}<br>Branching enzyme, long unbranched chains: {{c1::Andersen}}'),
    'A-aula', A_, 'glicogenoses pela enzima', 41, "lâmina 41 (tabela 21.2); monitoria A p. 9",
    extra='Von Gierke, Cori and Hers lack glucose-6-phosphatase, the debranching enzyme and liver phosphorylase.', itens=['L41', 'M13'], organizador=True, lacuna=LAC_),
 ak('hers', 1474253879101, 'A-aula', A_, 'Hers: fosforilase hepática', 41, "lâmina 41; gabarito ex. 9", itens=['L41', 'M20']),
 au('hers-mcardle', 'Missing <b>liver</b> phosphorylase threatens fasting blood glucose, whereas missing muscle phosphorylase only causes cramps in intense exercise, because the two are {{c1::isoenzymes}} from different genes',
    'V-prova', A_, 'Hers × McArdle', 41, "gabarito ex. 9; monitoria A p. 9",
    extra='In McArdle disease the normal liver enzyme keeps blood glucose up.', itens=['M20', 'M13'], lacuna=LAC_),
 au('glicogenoses-raras', "<div data-nebli-organizacao=\"true\"><b>Glycogen storage diseases</b>, rarer types by the missing enzyme:<br><br>Muscle glycolytic enzyme, type VII: {{c1::phosphofructokinase}}<br>Enzyme that activates liver phosphorylase, type VIII: {{c1::phosphorylase kinase}}</div>",
    'R-detalhe', A_, 'glicogenoses VII e VIII', 41, "lâmina 41 (falta do revisor)", extra="Type VII blocks glycolysis in muscle, so glycogen piles up and exercise is limited like McArdle.<br>Type VIII leaves liver phosphorylase unactivated, so the liver keeps its glycogen.", itens=['L41'], organizador=True, lacuna=LAC_),
 sh(1792240363843, 'azul', A_, 'Gs ativa a adenilato ciclase', 32, "lâmina 32; gabarito ex. 11 (falta do revisor; NEBLI UC01 Sinalização)", itens=['L32', 'M21']),
 # 20/11 — revisão profunda (F-20261120-CLAUDE-11): faltas da auditoria das fontes, cópias vivas e AnKing primeiro
 sh(1794592255958, 'azul', A_, 'glicogênio mantém a osmolaridade baixa', 3, "lâminas 3 e 9; Marzzoco p. 179; q-0290 (NEBLI UC01 Carboidratos; revisão profunda 20/11)", itens=['L3']),
 sh(1794592658403, 'rosa', A_, 'partícula em camadas concêntricas', 3, "Liao p. 46; Lehninger fig. 15-35 (NEBLI UC01; revisão profunda 20/11)", itens=['M29', 'M32']),
 ak('rp-desramificadora-cori', 1474253835007, 'A-aula', A_, 'desramificadora: uma enzima, duas atividades', 14, "lâmina 14; monitoria p. 4 (revisão profunda 20/11)", itens=['L14'],
    fields_override={'Text': '<div>{{c2::Cori}}<b> disease</b> is caused by a <u>deficiency</u> of the {{c1::glycogen debranching enzyme::enzyme}} (α-1,6-glucosidase and 4-α-D-glucanotransferase)</div>'}),
 ak('rp-ramificadora', 1474253697219, 'A-aula', A_, 'ramificadora faz α-1,6', 20, "lâminas 19-20; q-0290 (revisão profunda 20/11)", itens=['L20', 'L19']),
 sh(1794624646803, 'azul', A_, 'hexoquinase × glicoquinase por tecido', 22, "gabarito ex. 6 e 8; Lehninger 15.5 (NEBLI UC01 Glicólise; revisão profunda 20/11)", itens=['M19', 'L22']),
 sh(1791647349695, 'azul', A_, 'glicoquinase induzida pela insulina', 22, "gabarito ex. 8; Marzzoco p. 181 (NEBLI UC03; revisão profunda 20/11)", itens=['M19']),
 sh(1794626745222, 'azul', A_, 'G6Pase no lúmen do RE', 27, "Lehninger p. 650; Marzzoco p. 180; q-0324 (NEBLI UC01; revisão profunda 20/11)", itens=['L27']),
 sh(1794626745475, 'azul', A_, 'G6P presa vira lactato e pentoses', 41, "q-0324; Marzzoco p. 180 (NEBLI UC01; revisão profunda 20/11)", itens=['L41']),
 ak('rp-adrenalina-alfa', 1474253749691, 'A-aula', A_, 'adrenalina pelo receptor α no fígado', 32, "Marzzoco 20.1.3 (revisão profunda 20/11)", itens=['L32']),
 sh(1794624649002, 'azul', A_, 'glucagon → PKA → PFK-2', 34, "Lehninger 15.5 (NEBLI UC01 Glicólise; revisão profunda 20/11)", itens=['L34']),
 sh(1794626738724, 'azul', A_, 'alimentado → glicogênio → gliconeogênese', 38, "P3 p. 12-14; Exercícios II Q6 (NEBLI UC01; revisão profunda 20/11)", itens=['M24', 'L38']),
 sh(1794624627553, 'rosa', A_, 'SGLT e GLUT2 no rim', 38, "gabarito ex. 7 (NEBLI UC01 Glicólise; revisão profunda 20/11)", itens=['M18']),
]

for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções do revisor único, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v

finalizar(CARDS, HERE, BUSCA)

# sem figura repetida: cada figura do acervo num card só (preenchido após o build, se houver repetição)
STRIP_IMG = {**{k: ['8412e62f35b76d85fa69d4b05169138d.webp'] for k in ('von-gierke', 'cori', 'andersen', 'hers', 'rp-desramificadora-cori')}, **{k: ['efa5f694282cbb6c7645043c363f2f6a.webp'] for k in ('para-4', 'dextrina-limite', 'sintase-freada', 'rp-adrenalina-alfa')}}  # revisão profunda 20/11
REESCRITA_MOTIVOS_RP = {'rp-desramificadora-cori': {'Text': 'lacuna reduzida a glycogen debranching enzyme; as duas atividades ficam visíveis entre parênteses (MODELOS-AUTORAL B4; revisão profunda 20/11)'}}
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
DUPLICACAO = {"g6p-pp1": "ganho: a G6P torna a sintase b substrato melhor para a PP1 após a refeição (alosteria); inibidor-1 cobra a PP1 bloqueada no jejum", "hers-mcardle": "ganho: contraste Hers × McArdle pela gravidade; o organizador e o AnKing pedem a enzima de cada doença", "sensor-glicose": "ganho: a glicose hepática libera a PP1 para a sintase (mecanismo do sensor); limitante-sintese só diz qual enzima limita"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"u2bq05-s7.png": "lâmina 7: partícula com pontos de ramificação e cadeia com α-1,4 e α-1,6, extremidades redutora e não redutoras", "u2bq05-s20.png": "lâmina 20: enzima ramificadora transfere bloco terminal α-1,4 e cria ligação α-1,6", "u2bq05-s21.png": "lâmina 21: glicogenina (Tyr194) inicia, glicogênio sintase alonga, ramificadora ramifica até a partícula", "u2bq05-s32.png": "lâmina 32: glucagon/adrenalina, adenilato ciclase, AMPc, PKA, fosforilase quinase, fosforilase b → a, sintase a → b", "u2bq05-s38.png": "lâmina 38: glicogênio sintase b fosforilada (GSK3, CKII) e a desfosforilada (PP1), com insulina, glucagon, G6P e glicose"}
REVISAO = {}
_V = [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]
ESCOPO = {"objetivo": "como o glicogênio é feito, quebrado e regulado de forma recíproca no fígado e no músculo", "centrais": [["núcleo: estrutura, degradação, síntese, regulação recíproca"] + _V], "exemplos": ["glicogenoses (Von Gierke, Cori, McArdle, Hers)"], "outras_aulas": ["glicólise e gliconeogênese (UC01)", "ação hormonal e integração (UC03)", "carboidratos (UC01)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
