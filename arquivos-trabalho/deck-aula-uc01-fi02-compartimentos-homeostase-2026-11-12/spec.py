# Especificação — 02 Compartimentos e homeostase (UC01 P1, Fisiologia de membranas; 38 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"sh-1791729316389": {"Extra": "nota NEBLI viva de outra aula, esta corrida não a altera", "Text": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1792346400518": {"Extra": "nota NEBLI viva de outra aula, esta corrida não a altera", "Text": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1791141192064": {"Extra": "verso escrito numa aula anterior (UC03, edema); nota NEBLI viva, esta corrida não a altera"}, "sh-1791169083828": {"Extra": "verso escrito numa aula anterior (UC03, edema); nota NEBLI viva, esta corrida não a altera"}, "sh-1791141192554": {"Extra": "verso escrito numa aula anterior (UC03, edema); nota NEBLI viva, esta corrida não a altera"}, "sh-1791141191517": {"Extra": "verso escrito numa aula anterior (UC03, edema); nota NEBLI viva, esta corrida não a altera"}, "sh-1791141193164": {"Extra": "verso escrito numa aula anterior (UC03, edema); nota NEBLI viva, esta corrida não a altera"}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-fi02-20261112a"
SHORT = "fi02"
LESSON = "2026-uc01-fisiologia-02-compartimentos-homeostase"
DECK = "NEBLI::UC01::P1::Fisiologia::02 Compartimentos e homeostase"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
MEDIA = {"fi02-s18.png": "img/fi02-s18.png", "fi02-s20.png": "img/fi02-s20.png"}
IMG = lambda n: f'<img src="fi02-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Palavra-chave (12/11/2026) em AnKing e Referências Externas, 14 consultas (busca/anking.txt), e nas notas NEBLI vivas (filtração, absorção, oncótica, linfa, Pc, febre/set point, tireoide). ")
EXCLUIDOS = [(1474746769550, "ICF 2/3 da água: repete o 40% do peso já no icf-40"), (1474746781048, "ECF 1/3: repete o ecf-20"),
 (1474746839955, "D2O mede água total: detalhe de método fora da aula"), (1669067498416, "dose de droga em neonato: farmacologia"),
 (1502413926571, "solução hipotônica e hemólise: conduta clínica"), (1490066159100, "fórmula de Vd de droga: farmacocinética; o autoral diluicao-volume diz a ideia da aula"),
 (1474763479662, "Starling no glomérulo: fisiologia renal, a aula só cita"), (1471466908876, "edema por proteína intersticial: patologia"),
 (1590484782258, "definição MCAT de homeostase sem o meio interno da aula"), (1474746876518, "distúrbios hiperosmóticos: fisiopatologia renal"), (1474746739040, "% de água por sexo: lacuna longa; a gordura fica no livro e no tbw-60"), (1556479650315, "definição MCAT de pressão osmótica com lacuna longa; nacl-i2 cobra a pressão que zera o fluxo"), (1556481429271, "definição MCAT de osmose com lacuna longa; equilibrio-osmotico cobra a lâmina 15"), (1461884800688, "osmorreceptores: o adh-osmolaridade já serve à lâmina 38 e a figura do verso fica pequena no celular")]  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
A_ = "A-fi02"

LAC_ = "busquei em AnKing (palavra: total body water, ICF/ECF, interstitial fluid, osmotic pressure, osmolarity, Starling/oncotic, hypotonic/hypertonic, Na-K ATPase, negative feedback/homeostasis/set point, indicator dilution, lymphatic, lipid bilayer, intracellular pH, water balance) e nos acervos externos (MCAT, Histology, Kenhub); nenhum card cobra esta relação do item"

CARDS = [
 # ── B2 compartimentos e volumes (lâminas 4, 7, 12)
 au('compartimentos-barreiras', ORG('<b>Body fluid compartments</b> and the barrier between them:<br><br>- intracellular fluid | interstitial fluid: {{c1::plasma membrane}}<br>- interstitial fluid | plasma: {{c1::capillary wall}}'), 'V-pilar', A_, 'três compartimentos e as duas barreiras', 4, "item da aula sem card de acervo",
    extra='Interstitial fluid and plasma together form the extracellular fluid.<br>Digestive, respiratory and urinary systems exchange with the outside through the plasma.', itens=['L4', 'L12', 'Q0076'], organizador=True, lacuna=LAC_),
 ak('tbw-60', 1474740478683, 'V-pilar', A_, 'água total 60% do peso', 7, "regra 60-40-20 da lâmina 7 e do livro", itens=['L7', 'BL1', 'F13-3']),
 ak('icf-40', 1474746743021, 'V-pilar', A_, 'intracelular 40% do peso', 7, "regra 60-40-20; 2/3 da água (28 L)", itens=['L7', 'BL1', 'F13-3']),
 ak('ecf-20', 1474746750596, 'V-pilar', A_, 'extracelular 20% do peso', 7, "regra 60-40-20; 1/3 da água (14 L)", itens=['L7', 'BL1', 'F13-3']),
 ak('ecf-75-25', 1474746760064, 'V-pilar', A_, 'interstício 3/4, plasma 1/4', 7, "divisão do extracelular da lâmina 7 (10,3 e 3,5 L)", itens=['L4', 'L7', 'BL4', 'F13-3']),
 ak('transcelular', 1474746765591, 'R-detalhe', A_, 'fluido transcelular', 7, "o 1% transcelular da lâmina 7", itens=['L7']),
# fora (revisão 319e7bb: reserva/aula dona): ak('ecf-inulina', 1474746837185, 'A-aula', A_, 'marcador do extracelular', 7, "volume por diluição de marcador (P1 2021 Q2, caderno P3)", itens=['F13-2', 'F59-11']),
 au('diluicao-volume', 'A <b>marker</b> that stays in one compartment, injected in a known amount, gives that compartment\'s volume as the amount divided by its {{c1::plasma concentration}}', 'A-aula', A_, 'volume = quantidade ÷ concentração', 7, "prova cobra o cálculo (P1 2021 Q2)",
    extra='An extracellular marker such as inulin gives about 14 liters in a 70-kg adult.', itens=['F13-2', 'F59-11'], lacuna=LAC_),
 # ── B3 barreiras (lâminas 8–11)
 au('membrana-x-capilar', 'The <b>plasma membrane</b> needs transporters for {{c1::ions}} and polar molecules, while the <b>fenestrated capillary</b> lets them through and holds back only {{c1::proteins}}', 'V-pilar', A_, 'o que cada barreira deixa passar', 8, "item da aula sem card de acervo",
    extra='Both let water through; lipid-soluble molecules cross the membrane directly.<br>So plasma and interstitial fluid share the same ionic composition, while the cell keeps its own.', itens=['L8', 'L9', 'L12', 'Q0076', 'F14-13', 'X1'], lacuna=LAC_),
 au('fosfolipidio-anfipatico', '<b>Membrane phospholipids</b> are {{c1::amphipathic}}: polar heads face the water and nonpolar tails form a core that blocks ions and polar molecules', 'A-aula', A_, 'fosfolipídio anfipático', 10, "item da aula sem card de acervo",
    extra='Nonpolar molecules (O2, CO2, lipids) dissolve in the core and cross it by simple diffusion.', itens=['L9', 'L10'], lacuna=LAC_),
 ak('plasma-proteinas', 1474746813236, 'V-pilar', A_, 'plasma tem mais proteína', 12, "só o plasma tem proteínas (lâminas 12 e 22)", itens=['L12', 'L22', 'Q0139']),
 # ── B4 forças (lâminas 13–19)
 ak('hidrostatica-sai', 1555811879920, 'A-aula', A_, 'pressão hidrostática tira fluido do capilar', 13, "lâmina 13 e prova (composta 2024 Q5)", origin='AnKing-MCAT', itens=['L13', 'F14-5', 'F5-6', 'V3']),
 ak('pi-ivmrt', 1554150225745, 'A-aula', A_, 'π = iMRT', 14, "fórmula da lâmina 14 (Van't Hoff)", origin='AnKing-MCAT', itens=['L14']),
 au('nacl-i2', 'A <b>150 mM NaCl</b> solution (150 mmol per liter) has an osmolarity of about {{c1::300}} mOsm per liter, because each NaCl gives two particles in water', 'V-prova', A_, 'NaCl 150 mM = 300 mOsm/L (i = 2)', 14, "prova cobra i = 2 (q-0134)",
    extra='So the pressure needed to stop water entering it from pure water is about 7.6 atm.<br>Glucose gives one particle (i = 1).', itens=['L14', 'Q0134', 'Q0176'], lacuna=LAC_),
# fora (revisão 319e7bb: reserva/aula dona): ak('osm-290', 1474758510704, 'V-pilar', A_, 'osmolalidade normal ~290', 14, "valor de referência das lâminas 14, 27 e 38", itens=['L14', 'L27']),
 au('equilibrio-osmotico', 'Water moves by <b>osmosis</b> toward the more concentrated side and stops when both sides reach the same {{c1::osmolarity}}', 'A-aula', A_, 'equilíbrio osmótico: Δπ = 0', 16, "item da aula sem card de acervo",
    extra='At that point the osmotic pressure difference is zero (osmotic equilibrium).', itens=['L15', 'L16'], lacuna=LAC_),
 ak('ultrafiltrado', 1474746809538, 'A-aula', A_, 'interstício = ultrafiltrado do plasma', 17, "ultrafiltração da lâmina 17", itens=['L17']),
 sh(1791141192064, 'azul', A_, 'filtração = saída do capilar', 17, "nota NEBLI viva que diz o item da aula", itens=['L17', 'F14-5']),
 au('starling-grafico', IMG(18) + '<br><br>Along this <b>capillary</b>, on which side does water leave the blood? {{c1::Arterial side}}', 'V-pilar', A_, 'filtração no lado arterial do gráfico', 18, "gráfico da lâmina 18",
    extra='There the hydrostatic difference (red, ~30 mmHg) exceeds the protein osmotic difference (blue, ~21 mmHg).<br>On the venous side hydrostatic pressure has fallen (~12 mmHg) and water returns.', itens=['L18'], lacuna=LAC_),
 sh(1791169083828, 'azul', A_, 'Pc maior no lado arteriolar', 18, "nota NEBLI viva que diz o item da aula", itens=['L17', 'F5-6']),
 sh(1791141192554, 'azul', A_, 'absorção = volta ao capilar', 18, "nota NEBLI viva que diz o item da aula", itens=['F14-5', 'F5-6']),
 ak('oncotica-entra', 1555812417469, 'A-aula', A_, 'pressão oncótica traz fluido ao vaso', 19, "prova (composta 2024 Q5; exercício 3)", origin='AnKing-MCAT', itens=['L13', 'F14-5', 'F5-6', 'V3', 'X3']),
 sh(1791141191517, 'verde', A_, 'pressão oncótica = proteína', 19, "nota NEBLI viva que diz o item da aula", itens=['L19', 'Q0139', 'X3']),
 au('osmotico-x-starling', '<b>Cell ↔ interstitium</b> volume is set by {{c1::osmotic}} equilibrium, and <b>interstitium ↔ plasma</b> by the balance of hydrostatic and oncotic pressures ({{c1::Starling}} forces)', 'V-pilar', A_, 'equilíbrio osmótico × Starling', 19, "prova cobra a diferença (q-0076)",
    extra='Small solutes cross the capillary freely, so only proteins exert osmotic pressure there.<br>The same balance filters plasma in the glomerulus.', itens=['L19', 'L13', 'Q0076', 'Q0139', 'Q0179'], lacuna=LAC_),
 sh(1791141193164, 'azul', A_, 'linfa devolve o excesso', 19, "nota NEBLI viva que diz o item da aula", itens=['V2']),
 # ── B5 volume celular (lâmina 20) e provas
 au('volume-celular', 'A <b>cell</b> in a {{c1::hyposmotic}} solution swells as water enters, and in a {{c1::hyperosmotic}} one it shrinks as water leaves', 'V-pilar', A_, 'hipo incha, hiper murcha', 20, "item da aula sem card de acervo",
    extra='In an isosmotic solution the volume does not change.' + '<br><br>' + IMG(20), itens=['L20'], lacuna=LAC_),
 au('hipotonica-veia', '<b>Hypotonic NaCl</b> infused into a vein lowers extracellular osmolarity, so water moves {{c1::into the cells}} and every cell swells', 'V-prova', A_, 'hipotônica na veia: células incham', 20, "prova cobra (q-0002, q-0072, caderno P1)",
    extra='NaCl staying outside does not protect the cells.<br>Volume returns only when the kidneys excrete the extra water.', itens=['Q0002', 'Q0072', 'F11-18', 'BL3'], lacuna=LAC_),
 ak('isotonica-ecf', 1474746983605, 'A-aula', A_, 'NaCl isotônico aumenta o extracelular', 20, "livro (exemplo 1) e q-0002 por contraste", itens=['BL2', 'BL3']),
 ak('isotonica-icf', 1474746988533, 'V-pilar', A_, 'NaCl isotônico não muda o intracelular', 20, "livro (exemplo 1)", itens=['BL2']),
 ak('nacl-fora', 1474746866845, 'V-pilar', A_, 'NaCl fica no extracelular', 24, "Na+ fica fora pela bomba (lâmina 24, livro)", itens=['L24', 'BL2']),
 ak('nacl-icf', 1474747019160, 'V-prova', A_, 'NaCl em excesso diminui o intracelular', 24, "q-0033, q-0139 E, P1 2021 Q4", itens=['Q0033', 'F13-4', 'Q0139', 'L24', 'BL3']),
 ak('nacl-ecf', 1474747015054, 'A-aula', A_, 'NaCl em excesso aumenta o extracelular', 24, "q-0033 e livro (exemplo 3)", itens=['Q0033', 'F13-4', 'BL3']),
 ak('volume-soluto', 1474746842357, 'A-aula', A_, 'volume depende do soluto', 24, "Na+ e Cl- dão o volume do extracelular (lâmina 24)", itens=['L24']),
 # ── B6 balanço hídrico (lâmina 21)
 au('balanco-hidrico', ORG('<b>Daily water balance</b>:<br><br>- gained from drinks, food and {{c1::metabolism}}<br>- lost in urine, feces, sweat and {{c1::breathing}}'), 'A-aula', A_, 'ganhos e perdas de água', 21, "item da aula sem card de acervo",
    extra='The kidneys adjust urine output to keep the balance and the osmotic equilibrium.', itens=['L21'], organizador=True, lacuna=LAC_),
 # ── B7 composição iônica e bomba (lâminas 22–24)
 ak('icf-cations', 1474746774149, 'V-pilar', A_, 'K+ e Mg2+ dentro', 22, "composição da lâmina 22", itens=['L22']),
 ak('icf-anions', 1474746777974, 'A-aula', A_, 'proteínas e fosfatos dentro', 22, "composição da lâmina 22", itens=['L22']),
 ak('ecf-cation', 1474746785770, 'V-pilar', A_, 'Na+ fora', 22, "composição da lâmina 22", itens=['L22', 'L24']),
 ak('ecf-anions', 1474746789715, 'A-aula', A_, 'Cl- e HCO3- fora', 22, "composição da lâmina 22", itens=['L22']),
 au('gradiente-na', 'The <b>Na+ gradient</b> built by the <b>Na+/K+-ATPase</b> powers {{c1::secondary active}} transport and lets Na+ entry depolarize excitable cells', 'A-aula', A_, 'para que serve o gradiente de Na+', 23, "lâmina 23, exercício 2 e prova (composta 2024 Q14)",
    extra='It also underlies the resting potential and water transport across epithelia.', itens=['L23', 'X2', 'F14-14'], lacuna=LAC_),
 au('ph-ic', '<b>Intracellular pH</b> is about {{c1::7.2}}, slightly lower than the 7.4 of the extracellular fluid', 'R-detalhe', A_, 'pH intracelular 7,2', 22, "resumo do veterano; pH 7,3–7,4 na lâmina 27",
    extra='Extracellular pH is one of the regulated variables (7.35 to 7.45).', itens=['V1'], lacuna=LAC_),
 # ── B8 homeostase e retroalimentação (lâminas 26–30)
 au('homeostase-def', '<b>Homeostasis</b> is the constancy of the {{c1::internal environment}} (interstitial fluid and plasma) despite changes outside the body', 'V-pilar', A_, 'homeostase = meio interno constante', 26, "definição da lâmina 26; composta 2024 Q15",
    extra='Its mechanisms keep the extracellular fluid at reference values; the cells live in it.', itens=['L26', 'F14-15', 'L30'], lacuna=LAC_),
 au('alca-org', ORG('<b>Negative feedback loop</b>:<br><br>- senses the variable and informs the center: {{c1::sensor}}<br>- compares it with the set point and sends commands: {{c1::integrating center}}<br>- acts to correct the deviation: {{c1::effector}}'), 'V-pilar', A_, 'sensor, centro, efetor', 27, "prova cobra o papel do sensor (q-0140)",
    extra='The sensor only detects and reports; the center, not the sensor, drives the effector.', itens=['L27', 'Q0140', 'L28', 'L35', 'L36'], organizador=True, lacuna=LAC_),
 au('oscilacao-ganho', 'Under <b>negative feedback</b> a regulated variable {{c1::oscillates}} around its set point, with an amplitude set by the {{c2::gain}} of the system', 'V-prova', A_, 'oscila conforme o ganho', 27, "prova cobra em três turmas (q-0141, q-0182, q-0227)",
    extra='The set point itself can move, as in fever, shifting the mean value.', itens=['Q0141', 'Q0182', 'Q0227', 'F60-7', 'F55-9'], lacuna=LAC_),
 sh(1792240188069, 'azul', A_, 'febre sobe o set point', 27, "nota NEBLI viva que diz o item da aula", itens=['F14-12', 'Q0141']),
 au('insulina-sinal', '<b>Blood glucose</b> is a regulated variable, but <b>insulin</b> is not: insulin is a {{c1::control signal}} the loop uses to correct glucose', 'A-aula', A_, 'insulina não é variável regulada', 27, "prova (composta 2024 Q11)",
    extra='Other regulated variables: extracellular pH, Ca2+ and fluid volume.', itens=['F14-11'], lacuna=LAC_),
 au('nervoso-x-endocrino', '<b>Distance regulation</b>: the nervous system acts on organs through {{c1::nerves}}, and the endocrine system through {{c1::hormones}} carried in the plasma', 'A-aula', A_, 'regulação nervosa × endócrina', 29, "lâminas 28–30",
    extra='Both sense the internal environment; the nervous system also commands the endocrine glands.', itens=['L28', 'L29', 'L30'], lacuna=LAC_),
 # ── B9 exemplos (lâminas 31–38)
# fora (revisão 319e7bb: reserva/aula dona): sh(1791729316389, 'azul', A_, 'insulina guarda glicose como glicogênio', 32, "nota NEBLI viva que diz o item da aula", itens=['L31', 'L32']),
 au('temperatura-vasodilatacao', 'When <b>body temperature</b> rises, negative feedback makes skin vessels {{c1::dilate}}, so the body loses heat', 'A-aula', A_, 'calor → vasodilatação', 34, "prova (q-0183) e exemplo das lâminas 33–34",
    extra='High temperature with vasoconstriction would push the variable further away: a broken loop.<br>Thyroid hormone and adipose tissue produce heat.', itens=['Q0183', 'L33', 'L34'], lacuna=LAC_),
# fora (revisão 319e7bb: reserva/aula dona): sh(1792346400518, 'azul', A_, 'hipotálamo anterior sente o calor', 34, "nota NEBLI viva que diz o item da aula", itens=['L33', 'L34']),
# fora (revisão 319e7bb: reserva/aula dona): sh(1792240376670, 'azul', A_, 'tireoide aumenta o metabolismo e o calor', 34, "nota NEBLI viva que diz o item da aula", itens=['L34']),
 au('o2-difusao', '<b>O2</b> reaches cells by <b>simple diffusion</b> efficiently because capillaries lie {{c1::close}} to the cells, and blood renewal plus cell consumption keep the gradient', 'A-aula', A_, 'por que a difusão do O2 basta', 35, "exercício 4",
    extra='Diffusion is slow over long distances, so the short distance is what makes it work.', itens=['X4'], lacuna=LAC_),
 ak('adh-osmolaridade', 1461884779583, 'V-pilar', A_, 'osmolaridade alta → ADH', 38, "homeostase da osmolaridade (lâminas 37–38)", itens=['L37', 'L38']),
 au('volumes-litros', ORG('<b>Body water</b> in a 70-kg adult:<br><br>- intracellular fluid: {{c1::28}} liters<br>- interstitial fluid: {{c1::10}} liters<br>- plasma: {{c1::3.5}} liters'), 'V-pilar', A_, 'litros em 70 kg', 7, "falta apontada pelo revisor", extra='Total body water is 42 L, and extracellular fluid is 14 liters.<br>The slide shows 10.3 liters of interstitial fluid (exams round it to 10.5 liters).', itens=['L7', 'F13-3'], organizador=True, lacuna=LAC_),
 au('distribuicao-agua', '<b>Distribution of ingested water</b>:<br><br>- central, through the circulation: driven by {{c1::hydrostatic}} pressure<br>- peripheral, in the tissues: by {{c1::diffusion}}, with osmotic forces added', 'A-aula', A_, 'distribuição central × periférica', 13, "falta apontada pelo revisor", extra='Hydrostatic pressure from the heart carries water to every tissue.<br>In the tissues, water then crosses the capillary wall by the Starling balance.', itens=['L13'], organizador=True, lacuna=LAC_),
 au('variaveis-referencia', ORG('<b>Regulated variables</b> and their reference values:<br><br>- body temperature: {{c1::37}} degrees Celsius<br>- extracellular osmolarity: {{c1::290}} mOsm per liter<br>- extracellular pH: {{c1::7.3 to 7.4}}'), 'V-pilar', A_, 'variáveis reguladas e valores', 27, "falta apontada pelo revisor", extra='Feedback loops keep each one near its reference value.<br>Blood glucose is also regulated, at about 130 mg/dL on the slide.', itens=['L27'], organizador=True, lacuna=LAC_),
 au('glicose-insulina', 'When <b>blood glucose</b> rises above its reference value, the pancreas releases {{c1::insulin}}, which favors storing glucose as glycogen', 'A-aula', A_, 'glicose alta → insulina', 32, "falta apontada pelo revisor", extra='This is a negative feedback loop: glucose falls back toward the set point.<br>Insulin is the control signal, not the regulated variable.', itens=['L31', 'L32'], lacuna=LAC_),
 au('proteina-plasma', 'Extra <b>plasma protein</b> cannot cross the capillary, so it raises plasma osmotic pressure and pulls water from the interstitium, and the cells then {{c1::lose}} water', 'A-aula', A_, 'proteína a mais no plasma', 19, "falta apontada pelo revisor", extra='The interstitium becomes more concentrated, so water leaves the cells.<br>Healthy kidneys would readjust the osmotic balance.', itens=['X3'], lacuna=LAC_),
]

REESCRITA_MOTIVOS.update({k: {"Extra": "revisão pós-entrega: uma linha da aula acrescentada ao Extra sem apagar o original, ligando o card ao item; créditos de imagem tirados"} for k in ("rpe-evans", "rpe-sal-osm")})
CORRECOES = {"diluicao-volume": ["<b>Volume of distribution</b> of a marker = amount injected ÷ its {{c1::concentration}}; for an extracellular marker such as inulin in a 70-kg adult it is about {{c2::14}} liters", "A marker that does not leave a compartment is diluted only in it, so the volume it shows is that compartment's.<br>Inulin stays outside the cells, so it measures the extracellular fluid."], "equilibrio-osmotico": ["<b>Osmotic pressure</b> depends on the number of dissolved {{c1::particles}}, so water moves to the side that has more of them until the pressures are equal", "At that point the osmotic pressure difference is zero (osmotic equilibrium).<br>One NaCl gives two particles and one glucose gives one."], "osmotico-x-starling": ["<b>Water distribution</b> across each barrier:<br><br>- cell | interstitial fluid, across the plasma membrane: balance of total {{c1::osmolarity}}<br>- interstitial fluid | plasma, across the capillary: {{c1::hydrostatic}} pressure against {{c1::protein}} osmotic pressure", "Small solutes cross the capillary freely, so only proteins exert osmotic pressure there.<br>This balance is the Starling balance, and it also filters plasma in the glomerulus."], "hipotonica-veia": ["<b>Hypotonic NaCl</b> infused into a vein lowers the osmolarity of the <u>extracellular</u> fluid, so water moves {{c1::into the cells}}", "Every cell swells, and NaCl staying outside does not protect them.<br>Volume returns only when the kidneys excrete the extra water."], "ph-ic": ["<b>Intracellular</b> pH is about {{c1::7.2}}, slightly lower than the extracellular pH of about 7.4", "Extracellular pH is one of the regulated variables (7.3 to 7.4 on the course slides)."], "homeostase-def": ["<b>Homeostasis</b> is the constancy of the internal environment, made of {{c1::interstitial fluid}} and {{c1::plasma}}, despite changes outside the body", "Its mechanisms keep the extracellular fluid at reference values.<br>The cells live in this fluid and take their nutrients and O2 from it."], "alca-org": ["<b>Negative feedback loop</b>:<br><br>- detects the variable and reports its value: {{c1::sensor}}<br>- compares it with the set point and decides: {{c1::integrator}}<br>- changes the variable back toward the set point: {{c1::effector}}", "The sensor only detects and reports; the integrator, not the sensor, drives the effector.<br>Example: low blood O2 is detected and breathing increases."], "oscilacao-ganho": ["Under <b>negative feedback</b> a regulated variable does not stay fixed: it <u>oscillates</u> around its set point, with an amplitude set by the {{c1::gain}} of the system", "The set point itself can move, as in fever, shifting the mean value."], "insulina-sinal": ["After a meal, {{c1::glucose}} is the <b>regulated variable</b> and {{c2::insulin}} is the <b>control signal</b> of the loop", "Other regulated variables: extracellular pH, Ca2+ and fluid volume.<br>A hormone is the tool that corrects the variable, not the value held at the set point."], "nervoso-x-endocrino": ["<b>Endocrine</b> regulation reaches distant organs because the hormone travels in the {{c1::plasma}}, and the {{c2::nervous}} system also commands the endocrine glands", "Both sense the internal environment and act on organs such as heart, kidneys, liver and lungs."], "temperatura-vasodilatacao": ["When <b>body temperature</b> rises above its set point, negative feedback makes the skin vessels {{c1::dilate}}", "More blood reaches the skin and the body loses heat.<br>High temperature with vasoconstriction would push the variable further away: a broken loop.<br>Thyroid hormone and adipose tissue produce heat."]}  # revisor único, aceitas
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _c['text'], _c['extra'] = CORRECOES[_c['key']]
        if '<br><br>-' in _c['text']:
            _c['text'] = ORG(_c['text']); _c['organizador'] = True
# Revisão pós-entrega (F-20261113-CLAUDE-01/03): auditoria de completude independente (auditoria-completude.json)
RPE_ = "revisão pós-entrega: " + LAC_
CARDS += [
 au('rpe-nervoso', 'The <b>nervous system</b> monitors the internal environment (blood pressure, osmolarity, O2, glucose, temperature) and corrects it by commanding {{c1::effector}} organs such as heart, kidneys, liver and lungs', 'A-aula', A_, 'regulação nervosa: o que detecta e comanda', 28, "lâmina 28", extra='It acts at a distance by commands, while endocrine regulation acts by hormones carried in the plasma.', itens=['L28'], lacuna=RPE_),
 au('rpe-glicogenio', 'When <b>blood glucose</b> falls below its reference value, stored {{c1::glycogen}} is broken down and glucose is released into the plasma', 'A-aula', A_, 'glicose baixa: quebra de glicogênio', 32, "lâmina 32", extra='Same negative feedback loop as after a meal, in the opposite direction: the response opposes the deviation.', itens=['L32'], lacuna=RPE_),
 au('rpe-calor', 'When <b>body temperature</b> falls below 37 degrees, the nervous system activates heat production by the {{c1::thyroid}} and by adipose tissue', 'A-aula', A_, 'temperatura baixa: tireoide e tecido adiposo', 34, "lâmina 34", extra='The effectors push the variable back up toward the set point; plasma and interstitial fluid spread the heat.', itens=['L34'], lacuna=RPE_),
 au('rpe-starling-valores', 'Along a <b>capillary</b>, the protein osmotic difference stays near {{c1::21}} mmHg, so fluid is filtered while the hydrostatic difference is above it (~30 mmHg, arterial end) and absorbed when it falls below (~12 mmHg, venous end)', 'V-prova', A_, 'valores do gráfico de Starling', 18, "lâmina 18; prova composta 2024 Q5", extra='The hydrostatic difference is what falls along the capillary; the protein osmotic difference is almost constant.<br><br><img src="fi02-s18.png" style="width:100%;max-width:700px;height:auto">', itens=['L18', 'F14-5'], lacuna=RPE_),
 au('rpe-ultrafiltracao', 'In <b>ultrafiltration</b>, {{c1::hydrostatic}} pressure pushes water and small solutes out of the capillary while proteins are held back, as the glomerulus filters plasma', 'A-aula', A_, 'ultrafiltração', 17, "lâmina 17; q-0139, q-0179", extra='The filtrate has the small solutes of plasma but almost no protein, which is why interstitial fluid is an ultrafiltrate of plasma.', itens=['L17', 'Q0139', 'Q0179'], lacuna=RPE_),
 au('rpe-pressao-para', 'Across a <b>semipermeable membrane</b>, the hydrostatic pressure that stops net water entry into a solution equals its osmotic pressure: for 150 mM NaCl it is about {{c1::7.6}} atm', 'V-prova', A_, 'pressão que zera o fluxo (7,6 atm)', 14, "q-0134, q-0176; lâmina 14", extra='π = iRTC with i = 2, since NaCl gives two particles (300 mOsm/L).<br>Using i = 1 would wrongly give 3.8 atm.', itens=['Q0134', 'Q0176', 'L14'], lacuna=RPE_),
 au('rpe-glicemia', 'The reference value of <b>blood glucose</b> in the course slides is about {{c1::130}} mg/dL', 'R-detalhe', A_, 'glicemia de referência', 27, "lâminas 27 e 32", extra='Glucose is a regulated variable, like temperature (37 degrees), osmolarity (290 mOsm/L) and extracellular pH (7.3 to 7.4).', itens=['L27', 'L32'], lacuna=RPE_),
 au('rpe-agua-gordura', '<b>Total body water</b> is a smaller fraction of body weight when there is more {{c1::adipose}} tissue, because fat holds little water', 'A-aula', A_, 'água corporal cai com gordura', 5, "Berne e Levy cap. 2", extra='The 60% is an average: newborns have about 75% water, and the fraction falls with age.<br>So men have a higher fraction than women on average.', itens=['BL1'], lacuna=RPE_),
 ak('rpe-evans', 1474746821687, 'A-aula', A_, 'marcador do volume plasmático', 7, "prova P1 2021 Q2 (AnKing do tema: Costanzo Body fluids)", itens=['F13-2'], extra_add='A marker that stays in one compartment measures that compartment: volume = amount injected ÷ concentration.'),
 ak('rpe-sal-osm', 1474747022806, 'A-aula', A_, 'sal em excesso: osmolaridade sobe', 22, "Berne e Levy cap. 2 (AnKing do tema)", itens=['BL3'], extra_add='Water leaves the cells toward the saltier extracellular fluid, so ICF shrinks and ECF grows.'),
 au('rpe-isotonica', '<b>Isotonic NaCl</b> infused into a vein expands only the {{c1::extracellular}} fluid, because osmolarity does not change and Na+ stays outside the cells', 'A-aula', A_, 'por que a isotônica não muda o ICF', 22, "Berne e Levy cap. 2", extra='No osmotic gradient appears across the plasma membrane, so cell volume does not change.<br>Hypotonic NaCl, in contrast, makes cells swell.', itens=['BL2'], lacuna=RPE_, duplicacao_ok='ganho: o porquê (osmolaridade igual, Na+ fora pela bomba) que o livro pede; o card antigo só diz onde o NaCl fica'),
 au('rpe-aquaporinas', '<b>Selective water channels</b> in the plasma membrane are the {{c1::aquaporins}}, and the direction of water flow through them follows the osmotic and hydrostatic pressure differences', 'A-aula', A_, 'aquaporinas', 9, "q-0139 D, q-0179 IV; resumo de veterano P1 p. 4", extra='They only let water cross faster; they do not pump it.', itens=['Q0139', 'Q0179', 'L9'], lacuna=RPE_),
 au('rpe-dipolo', '<b>Water</b> has no net charge but partial charges (oxygen negative, hydrogens positive): it is a {{c1::dipole}}, so it crosses the nonpolar lipid core poorly', 'A-aula', A_, 'água é dipolo', 9, "lâmina 9; resumo de veterano P1 p. 4", extra='Polar molecules and ions need proteins to cross; nonpolar molecules dissolve in the lipid core.', itens=['L9'], lacuna=RPE_),
 au('rpe-edema', '<b>Plasma hydrostatic pressure</b>, higher than in the interstitium because of the heart, is balanced by plasma protein osmotic pressure; when this balance fails, fluid accumulates in the interstitium as {{c1::edema}}', 'A-aula', A_, 'balanço hidrostática × oncótica e edema', 19, "resumo de veterano P1 p. 4 (IMPORTANTE); lâminas 18 e 19; compilado 2023 p6 Q1", extra='Pressure pushes fluid out of the capillary and plasma proteins pull it back; the lymphatics return the excess.', itens=['V3', 'F5-6', 'X3'], lacuna=RPE_),
 au('rpe-pressao-arterial', 'In the <b>blood pressure loop</b>, receptors in the {{c1::arterial}} walls report to the brain, which adjusts cardiac output and vascular resistance', 'A-aula', A_, 'laço da pressão arterial', 28, "resumo de veterano P1 p. 5; lâmina 28", extra='Sensor, integrator and effectors of a negative feedback loop: the correction opposes the deviation.', itens=['L28', 'Q0140'], lacuna=RPE_),
 au('rpe-glicose-compartimentos', '<b>Glucose</b> concentration is similar in plasma and interstitial fluid but near zero in the {{c1::intracellular}} fluid, because cells use it as they take it in', 'R-detalhe', A_, 'glicose nos compartimentos', 10, "resumo de veterano P1 p. 4", extra='Plasma and interstitial fluid also share ions; only plasma has much protein.', itens=['F14-13'], lacuna=RPE_),
]

FORMATACAO_RPE = {"rpe-agua-gordura": ["<b>Total body water</b> is a smaller fraction of body weight when there is more {{c1::adipose}} tissue", "Fat holds little water, so more fat means a lower water fraction.<br>Men average a higher fraction than women, and newborns have about 75%."], "volumes-litros": ["<div data-nebli-organizacao=\"true\"><b>Body water</b> in a 70-kg adult:<br><br>- intracellular fluid: {{c1::28}} liters<br>- interstitial fluid: about {{c1::10}} liters<br>- plasma: {{c1::3.5}} liters</div>", "Total body water is 42 liters, and extracellular fluid is 14 liters.<br>Interstitial fluid is 10.3 liters on the slide (exams round it to 10.5 liters)."], "membrana-x-capilar": ["The <b>plasma membrane</b> needs transporters for {{c1::ions}} and polar molecules, while the <b>fenestrated capillary</b> lets them through and holds back only {{c1::proteins}}", "Both let water through, and lipid-soluble molecules cross the membrane directly.<br>So plasma and interstitial fluid share the same ions, while the cell keeps its own.<br>Leaked protein returns to the blood by the lymphatics."], "rpe-glicose-compartimentos": ["<b>Glucose</b> concentration is similar in plasma and interstitial fluid, but in the <b>intracellular</b> fluid it is {{c1::near zero}}", "Cells use glucose as fast as they take it in.<br>Plasma and interstitial fluid also share ions; only plasma has much protein."], "rpe-starling-valores": ["Along a <b>capillary</b>, the protein osmotic difference stays near {{c1::21}} mmHg, so fluid is <b>filtered</b> where the hydrostatic difference is higher and absorbed where it is lower", "The hydrostatic difference falls from about 30 mmHg (arterial end) to 12 mmHg (venous end).<br>The protein osmotic difference is almost constant.<br><br><img src=\"fi02-s18.png\" style=\"width:100%;max-width:700px;height:auto\">"], "rpe-edema": ["<b>Plasma hydrostatic pressure</b> is balanced by plasma protein osmotic pressure, and when this <b>balance fails</b>, fluid accumulates in the interstitium as {{c1::edema}}", "The heart makes plasma hydrostatic pressure higher than in the interstitium, pushing fluid out.<br>Plasma proteins pull it back, and the lymphatics return the excess."], "rpe-isotonica": ["<b>Isotonic NaCl</b> infused into a vein expands only the {{c1::extracellular}} fluid", "Osmolarity does not change and sodium stays outside the cells, so no osmotic gradient appears across the plasma membrane.<br>Hypotonic NaCl, in contrast, makes cells swell."]}
for _c in CARDS:
    if _c["key"] in FORMATACAO_RPE:
        _c["text"], _c["extra"] = FORMATACAO_RPE[_c["key"]]
        if _c.get("kind") == "autoral": _c["cores"] = {}

finalizar(CARDS, HERE, BUSCA)

# Forma (gate 7): negrito/itálico/sublinhado sai de dentro da lacuna nas cópias de acervo; o resto do texto fica igual.
from nebli.spec_lib import _call as _ac
_srcs = {c["src"]: c for c in CARDS if c["kind"] == "text"}
for _n in _ac("notesInfo", notes=list(_srcs)):
    _t = _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|strong|em)>", "", m.group(2)) + "}}", _t, flags=_re.S)
    _novo = _re.sub(r"\s*\(bicarbonate\)\s*\}\}", "}} (bicarbonate)", _novo)
    if _novo != _t:
        _c = _srcs[_n["noteId"]]
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "formatação (negrito/itálico/sublinhado) tirada de dentro da lacuna; texto igual"

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"rpe-sal-osm": "ganho: osmolaridade sobe com sal em excesso (hipertônico); no isotônico é o volume do ECF que sobe", "nacl-fora": "ganho: o card antigo diz onde o NaCl fica; o novo (rpe-isotonica) dá o porquê do livro", "homeostase-def": "ganho: o par define o meio interno da homeostase; no ultrafiltrado é a relação plasma → interstício", "nacl-ecf": "ganho: contraste com o isotônico — excesso de sal também aumenta o extracelular, mas tira água das células"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"fi02-s18.png": "gráfico da lâmina 18: ΔPh cai do lado arterial ao venoso e cruza Δπ; embaixo o capilar com setas de filtração e reabsorção — é a figura que a aula usa para Starling", "fi02-s20.png": "lâmina 20: hemácia em solução iso, hipo e hiperosmótica com setas de água — mostra o volume celular"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "compartimentos, barreiras e forças que fixam o volume de cada um; homeostase por retroalimentação negativa", "centrais": [["volumes", "volumes-litros", "variaveis-referencia"], ["compartimentos e barreiras", "compartimentos-barreiras", "membrana-x-capilar"], ["forças: osmose e Starling", "rpe-pressao-para", "rpe-starling-valores", "nacl-i2", "starling-grafico", "osmotico-x-starling"], ["volume celular", "volume-celular", "hipotonica-veia"], ["homeostase e retroalimentação", "homeostase-def", "alca-org", "oscilacao-ganho"]], "exemplos": ["glicose-glicogenio", "temperatura-vasodilatacao", "o2-respiracao"], "outras_aulas": ["proteínas de membrana (Biocel 03)", "regulação de volume e coeficiente de reflexão (Transporte de água 30)", "potencial de repouso (15)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# ── Conferência de fim de UC01 (bq16/conferencia-uc01-nebli34.json, 14/11/2026): clínica (F-20261113-CLAUDE-04/09)
UC1F_RETIRAR = {
 "sh-1792240188069": "clínica: febre × hipertermia, citocinas, PGE2 e experimento do lagarto (sinal clínico); associada de outra aula, sai só deste deck",
 "sh-1791141191517": "clínica: verso sugere hipoalbuminemia (perda de albumina tira água dos vasos); associada de outra aula, sai só deste deck",
}
UC1F_TEXTO = {
 "rpe-edema": ['<b>Plasma hydrostatic pressure</b> is balanced by plasma protein osmotic pressure, and when this <b>balance fails</b>, fluid accumulates in the {{c1::interstitium}}',
               'The heart makes plasma hydrostatic pressure higher than in the interstitium, pushing fluid out.<br>Plasma proteins pull it back, and the lymphatics return the excess.'],
}
_IMG_VOL = '<img src="2ae72a995cc6a24a59d2cddb14d2504f.webp" width="950px">'
_SAL = 'Net gain of <b>Na<sup>+</sup></b> in excess of <b>H<sub>2</sub>O</b> → ICF flows into ECF to compensate for increased osmolarity<br><br><img src="2ae72a995cc6a24a59d2cddb14d2504f.webp" width="950">'
UC1F_OVERRIDE = {  # tabela de causas (SIADH, queimadura, diarreia, diabetes insípido, insuficiência adrenal) e fatores do ADH (nicotina, álcool, opioides) tirados
 "isotonica-ecf": {"Extra": _IMG_VOL},
 "isotonica-icf": {"Extra": _IMG_VOL},
 "nacl-icf": {"Extra": _SAL},
 "nacl-ecf": {"Extra": _SAL},
 "rpe-sal-osm": {"Extra": 'Excess Na<sup>+</sup> and Cl<sup>-</sup> → increased ECF osmolarity → fluid shifts from ICF to ECF due to osmosis → ECF volume expansion, ICF volume contraction<br><br>' + _IMG_VOL + '<br><br>Water leaves the cells toward the saltier extracellular fluid, so ICF shrinks and ECF grows.'},
 "adh-osmolaridade": {"Extra": '<div>- Sensed by osmoreceptors in the anterior hypothalamus</div><br><div>- Large changes in blood volume override osmotic regulation to preserve circulation</div>'},
}
for _c in CARDS:
    if _c["key"] in UC1F_TEXTO:
        _c["text"], _c["extra"] = UC1F_TEXTO[_c["key"]]
        _f = next(iter(_c["flags"].values()))
        _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _c["text"]))}
    if _c["key"] in UC1F_OVERRIDE:
        _c.setdefault("fields_override", {}).update(UC1F_OVERRIDE[_c["key"]]); _c.pop("extra_add", None)
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = "F-20261113-CLAUDE-09: clínica tirada do Extra"
CARDS[:] = [c for c in CARDS if c["key"] not in UC1F_RETIRAR]
UC1F_ = "conferência de fim de UC01: " + LAC_
CARDS += finalizar([
 au('uc1f-set-point', 'A regulated variable that keeps oscillating around a <b>higher value</b> than before shows that the {{c1::set point}} itself was raised, not that regulation failed',
    'A-aula', A_, 'set point deslocado (sem a febre como exemplo clínico)', 27, "composta 2024 Q12; lâmina 27",
    extra='Negative feedback still works: it now defends the new reference value.<br>A failure of regulation would let the variable drift without oscillating around any value.',
    itens=['F14-12', 'Q0141'], lacuna=UC1F_),
], HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in UC1F_RETIRAR]
