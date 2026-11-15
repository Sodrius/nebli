# Especificação — 04 pH e tampões (UC01 P1, Bioquímica; 13 páginas/26 lâminas, Prof. Frederico Gueiros). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"rpe-base-bronsted": {"Extra": "crédito ou link externo tirado pela limpeza do build (MEMORY §5); conteúdo igual"}, "rpe-poliprotico": {"Extra": "crédito ou link externo tirado pela limpeza do build (MEMORY §5); conteúdo igual"}, "rpe-bicarb-sangue": {"Extra": "crédito ou link externo tirado pela limpeza do build (MEMORY §5); conteúdo igual"}, "ph-normal": {"Extra": "acrescentados os limites da aula (risco de vida acima de 7,8; acidose ≤ 7,2 e alcalose ≥ 7,6, lâmina 1); o 6,8-8 do AnKing é valor de livro e fica"}, "bronsted": {"Extra": "crédito de foto (OpenStax, CC BY) tirado do fim do Extra (MEMORY §5: sem fonte embaixo da imagem); figura e conteúdo iguais"}, "pka-log": {"Extra": "link do Khan Academy tirado do Extra (não abre no celular e não ensina no card); fórmula Ka = 10^-pKa mantida"}, "tampao-def": {"Extra": "link do Khan Academy tirado do Extra, que ficou vazio; conteúdo da frente igual"}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq04-20261112a"
SHORT = "bq04"
LESSON = "2026-uc01-bioquimica-04-ph-tampoes"
DECK = "NEBLI::UC01::P1::Bioquímica::04 pH e tampões"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
MEDIA = {"bq04-titulacao.png": "img/bq04-titulacao.png"}
IMG = lambda f: f'<img src="{f}" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (12/11/2026): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = []  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
A_ = "A-bq04"
LAC_ = ("busquei em AnKing e AnKing-MCAT (palavra: Henderson-Hasselbalch, pKa, buffer, bicarbonate buffer, titration, conjugate base, weak acid, dissociation constant, Bronsted, primary disturbance, mass action, lactic acid pKa) e nos acervos externos (Ankisthesia, Histology, Kenhub, Dorian, Lab Values), mais 14 consultas por significado incluindo notas NEBLI vivas; nenhum card cobra esta relação do item")

CARDS = [
 # B1 — pH e química de ácidos e bases (páginas 1-4)
 ak('ph-normal', 1475177759507, 'A-aula', A_, 'faixa normal e compatível com a vida', 1, "lâmina 1: pH arterial 7,35-7,45 e risco de vida fora de 6,8-7,8", itens=['L1'],
    extra_add='The lecture puts the risk to life below 6.8 or above 7.8.<br>It calls blood pH of 7.2 or lower acidosis and 7.6 or higher alkalosis.'),
 au('ph-dobra', 'Because <b>pH</b> is the negative log of [H+], a fall in blood pH from 7.4 to 7.1 means free H+ has {{c1::doubled}}', 'A-aula', A_, 'escala log: −0,3 de pH = dobro de H+', 2,
    "lâminas 2 e 9 (Swan & Pitts); lista de exercícios q1",
    extra='pH 7.4 is about 40 nmol/L of free H+, and 7.1 about 80.<br>One pH unit is a tenfold change in [H+].<br>Swan and Pitts: 14 mmol/L of H+ infused into dogs raised free H+ only from 36 to 72 nmol/L.',
    itens=['L2', 'L9', 'F4-1'], lacuna=LAC_),
 ak('bronsted', 1555639959911, 'A-aula', A_, 'ácido de Brønsted doa próton', 2, "lâmina 2: conceito de Brønsted-Lowry", itens=['L2b']),
 au('base-conjugada', 'When a <b>Brønsted-Lowry acid</b> such as H2CO3 gives up its H+, what remains, HCO3-, is its {{c1::conjugate base}}', 'A-aula', A_, 'ácido vira base conjugada', 2, "lâmina 2: pares conjugados (H2CO3/HCO3-, NH4+/NH3)",
    extra='A base is the H+ receiver.<br>NH4+ gives up H+ and becomes NH3.', itens=['L2b'], lacuna=LAC_),
 au('forca-acido', ORG('<b>Acids in water:</b><br><br>- <b>fully</b> dissociated, base barely takes H+ back: {{c1::strong}} acid (HCl)<br>- <b>partly</b> dissociated, base readily takes H+ back: {{c1::weak}} acid (acetic acid)'),
    'A-aula', A_, 'ácido forte × fraco', 3, "lâmina 3: ácidos fortes e fracos e suas bases conjugadas",
    extra='Only a weak acid leaves acid and conjugate base side by side in equilibrium, which is what a buffer needs.<br>Ka = [A-][H+]/[HA] measures how far it dissociates.',
    itens=['L3'], organizador=True, lacuna=LAC_),
 ak('ka-forte', 1557891047292, 'A-aula', A_, 'Ka alto = ácido forte', 3, "lâmina 3: quanto maior o Ka, mais forte o ácido", itens=['L3b']),
 ak('pka-log', 1559952252954, 'A-aula', A_, 'pKa = −log Ka', 4, "lâmina 4: definição de pKa", itens=['L4']),
 ak('pk-forte', 1475178114939, 'A-aula', A_, 'ácido forte tem pK menor', 4, "lâmina 4: quanto maior o pKa, mais fraco o ácido", itens=['L4']),
 au('pka-org', ORG('<b>pKa</b> (pH at which the acid is half dissociated) of some biological weak acids:<br><br>- histidine side chain: {{c1::6.0}}<br>- H2PO4-/HPO4 2-: {{c1::7.2}}<br>- lactic acid: {{c1::3.86}}<br>- acetic acid: {{c1::4.8}}'),
    'A-aula', A_, 'pKas de importância biológica', 4, "lâminas 4 e 9: pKas de importância biológica; Lehninger 2.3",
    extra='Only groups with pKa near 7 buffer well in the body.<br>Lactic acid, 3.5 units below blood pH, is almost all lactate and has already released its H+.',
    itens=['L4b'], organizador=True, lacuna=LAC_),
 # B2 — tampão, Henderson-Hasselbalch e titulação (páginas 5-8)
 ak('tampao-def', 1559953450602, 'A-aula', A_, 'tampão = ácido fraco + sal', 5, "lâmina 5: tampão é ácido fraco com sua base conjugada", itens=['L5']),
 au('tampao-mecanismo', 'In an <b>acetate buffer</b>, added H+ is taken up by acetate to form acetic acid, so only the {{c1::ratio}} of acetate to acetic acid changes and pH falls a little',
    'V-pilar', A_, 'como o tampão segura o pH', 5, "lâminas 5-6; q-0090; lista q3; Lehninger fig. 2-19",
    extra='Added OH- is neutralized by H+ released from acetic acid.<br>0.09 M of H+ takes a 0.11 M acetate buffer from pH 4.7 to 3.7.<br>The same acid in pure water gives pH 1.',
    itens=['L5b', 'L5c', 'Q0090', 'LV1', 'F5-1'], lacuna=LAC_),
 ak('hh', 1475178112018, 'V-pilar', A_, 'equação de Henderson-Hasselbalch', 6, "lâminas 6-7: dedução e usos da equação", itens=['L6', 'L7b']),
 ak('ph-igual-pk', 1475178130947, 'V-pilar', A_, 'pH = pKa quando [A-] = [HA]', 7, "lâmina 7; provas 2020/2021 (tampão de pKa 7,4 + HCl volta a 7,4)", itens=['L7', 'Q0036', 'Q0143', 'F13-1']),
 au('tampao-calculo', 'A <b>buffer</b> at pH 8 holds 80 mmol of A- and 20 mmol of HA. Adding 30 mmol of HCl leaves {{c1::50}} mmol of each, so the pH falls to the buffer\'s pKa', 'V-prova', A_, 'tampão + HCl até A- = HA', 7, "provas 2020 e 2021 (q-0036, q-0143): resolução da prova dá 7,4; o gabarito B do banco diverge",
    extra='HCl turns 30 mmol of A- into HA.<br>log 1 = 0, so pH = pKa, here 7.4.', itens=['Q0036', 'Q0143', 'F13-1'], lacuna=LAC_),
 sh(1794530055697, 'azul', A_, 'cada unidade de pH acima do pKa = 10× base', 7, "nota NEBLI viva (UC19 farmacocinética): razão 10:1 a uma unidade do pKa (lista q4)", itens=['L7b', 'F5-2']),
 ak('faixa-1', 1475178138461, 'V-pilar', A_, 'faixa efetiva pKa ± 1', 8, "lâmina 8: faixa efetiva de tamponamento entre pKa − 1 e pKa + 1; discursiva do tampão (pKa ± 1)", itens=['Q0346', 'F5-3']),
 au('titulacao', 'On the <b>titration curve</b> of a weak acid, the flat stretch around the midpoint, where pH barely moves as OH- is added, is the {{c1::buffering region}}',
    'A-aula', A_, 'região de tamponamento na curva', 8, "lâmina 8 (curva do acetato); lista q2",
    extra='Its midpoint is pH = pKa (4.76 for acetic acid), where [HA] = [A-].<br>Below it acetic acid predominates, above it acetate.<br><br>' + IMG('bq04-titulacao.png'),
    itens=['L8', 'F4-2', 'F62-1'], lacuna=LAC_),
 au('eficiencia', 'A <b>buffer</b> resists pH change best when its pKa is close to the target pH and its total {{c1::concentration}} is high',
    'V-prova', A_, 'fatores da eficiência do tampão', 8, "lista q5; discursiva do tampão hidropônico (q-0346); resumo de veterano",
    extra='A 0.1 M buffer absorbs ten times more acid than a 0.01 M one.<br>For pH 5 to 6, acetate (pKa 4.5) works.<br>At pH 6 to 7 it is almost all acetate, so phosphate (pKa 7.2) is used.',
    itens=['F5-3', 'F10-2', 'Q0346', 'F16-1', 'F17-1'], lacuna=LAC_),
 # B3 — tampões fisiológicos e bicarbonato (páginas 9-11)
 au('volatil', 'Each day the body makes about {{c1::12 mol}} of <b>CO2</b>, a volatile acid exhaled by the lungs, but only {{c1::0.1 mol}} of <b>fixed acids</b>',
    'A-aula', A_, 'ácido volátil × fixo', 9, "lâmina 9: produção normal de ácido corporal",
    extra='Fixed (metabolic) acids, such as lactic, sulfuric and phosphoric acid, cannot be exhaled and must be buffered.<br>So ventilation handles most of the daily acid load.',
    itens=['L9b'], lacuna=LAC_),
 au('compartimentos', ORG('<b>Main buffers</b> by compartment:<br><br>- <b>plasma</b>: {{c1::bicarbonate}} and {{c1::hemoglobin}}<br>- <b>inside cells</b>: {{c1::phosphate}} and {{c1::proteins}}'),
    'V-pilar', A_, 'tampões por compartimento', 10, "lâminas 1 e 10: sistemas tampão mais importantes e composição do tampão do plasma",
    extra='Interstitial fluid relies on bicarbonate and phosphate.<br>Share of plasma buffering: bicarbonate 64%, hemoglobin 28%, other proteins 7%, phosphate 1%.<br>Hemoglobin buffers through its many histidines.',
    itens=['L10', 'L10b', 'L1b'], organizador=True, lacuna=LAC_),
 au('plasma-pct', 'In <b>plasma</b> buffering, bicarbonate accounts for about {{c1::64%}} and hemoglobin for about {{c1::28%}}', 'R-detalhe', A_, 'composição do tampão do plasma', 10, "lâmina 10: composição do tampão do plasma",
    extra='Other proteins give 7% and phosphate only 1%.<br>Bicarbonate leads even though its pKa is 6.1.', itens=['L10b'], lacuna=LAC_),
 ak('his-hb', 1609095650448, 'A-aula', A_, 'Hb tampona pela histidina', 10, "lâmina 10: histidina (hemoglobina) no tampão do plasma; Lehninger 2.3", origin="Ankisthesia", itens=['LV2', 'L10']),
 ak('bicarb-pk', 1475178187786, 'A-aula', A_, 'pKa do bicarbonato 6,1', 10, "lâminas 4 e 10: pKa 6,1", itens=['L10c', 'L4b']),
 ak('bicarb-ha', 1475178170007, 'A-aula', A_, 'CO2 é o ácido do tampão bicarbonato', 10, "lâminas 10-11: CO2 no papel do ácido", itens=['L10c']),
 au('sistema-aberto', 'The <b>bicarbonate buffer</b> works at blood pH 7.4, over a unit above its pKa of 6.1, because it is an {{c1::open}} system with the lungs exhaling its CO2',
    'V-pilar', A_, 'bicarbonato = sistema aberto', 10, "lâminas 10-11; Marzzoco 1.4; Lehninger 2.3",
    extra='Added H+ makes CO2, which the lungs exhale.<br>In a closed system that CO2 would accumulate and pH would fall much more.<br>Added OH- is neutralized when H2CO3 dissociates to replace the lost H+.',
    itens=['L10c', 'L11', 'LV3', 'LV5'], lacuna=LAC_),
 ak('hh-bicarb', 1475178177038, 'A-aula', A_, 'HH do bicarbonato com pCO2', 11, "lâmina 11; provas 2020/2021/2024", itens=['L11b', 'F15-1']),
 au('razao-20', 'In normal <b>plasma</b>, HCO3- outnumbers dissolved CO2 by about {{c1::20}} to 1, which keeps pH at 7.4',
    'A-aula', A_, 'razão 20:1 dá pH 7,4', 11, "resumo de veterano; provas 2020/2021/2024 (12/1,2 = 10 → 7,1)",
    extra='24 mM HCO3- over 1.2 mM CO2 (0.03 × 40 mmHg).<br>pH = 6.1 + log 20 = 6.1 + 1.3 = 7.4.',
    itens=['F10-1', 'F15-1'], lacuna=LAC_),
 au('paciente-71', 'Plasma with HCO3- of 12 mM (normal 24) and dissolved CO2 of 1.2 mM has pH {{c1::7.1}}, a {{c2::metabolic}} <b>acidosis</b>', 'V-prova', A_, 'caso HCO3- 12 e CO2 1,2', 11, "provas 2020, 2021 e 2024 (q-0037, q-0144, q-0151, q-0152); lista q7",
    extra='pH = 6.1 + log (12/1.2) = 6.1 + 1 = 7.1.<br>HCO3- is low while CO2 is normal, so the cause is metabolic.<br>Breathing faster then lowers CO2.', itens=['Q0151', 'Q0037', 'Q0144', 'Q0152', 'F5-4', 'F15-1'], lacuna=LAC_),
 # B4 — alterações do pH sanguíneo (página 12-13)
 au('disturbio-regra', 'In a blood <b>acid-base disorder</b>, a primary change in {{c1::HCO3-}} marks a metabolic cause, and a primary change in {{c1::CO2}} a respiratory cause',
    'V-prova', A_, 'HCO3- = metabólico, CO2 = respiratório', 12, "lâmina 12; provas 2020, 2021, 2024; lista q7",
    extra='Metabolic: acid gain consumes HCO3-, acid loss raises it.<br>Respiratory: CO2 follows ventilation and moves HCO3- the same way by mass action.<br>Example: pH 7.1 with HCO3- 12 mM (normal 24) is metabolic acidosis.',
    itens=['Q0144', 'Q0152', 'F5-4', 'F12-1', 'F14-1', 'L12', 'L12b', 'L12c', 'L12d'], lacuna=LAC_),
 ak('macid-prim', 1475203888674, 'V-prova', A_, 'acidose metabólica: ↓HCO3-', 12, "lâmina 12; provas 2020/2024", itens=['L12', 'Q0144', 'Q0152']),
 ak('macid-comp', 1475203892902, 'V-prova', A_, 'compensação: hiperventila, ↓PCO2', 12, "lâmina 12; q-0037, q-0145; Lehninger (tronco encefálico)", itens=['L12', 'Q0037', 'Q0145', 'LV4']),
 ak('racid-prim', 1475203952057, 'V-prova', A_, 'acidose respiratória: hipoventila, ↑CO2', 12, "lâmina 12", itens=['L12b']),
 ak('racid-massa', 1475204002830, 'A-aula', A_, '↑CO2 eleva HCO3- por ação das massas', 12, "lâmina 12: acidose respiratória com ↑HCO3-", itens=['L12b']),
 ak('ralk-prim', 1475204019349, 'A-aula', A_, 'alcalose respiratória: hiperventila, ↓CO2', 12, "lâmina 12; objetivo 13 (hiperventilação)", itens=['L12c', 'L13']),
 au('ralk-massa', '<u>Lowered</u> CO2 (respiratory alkalosis) causes a {{c1::decrease}} in <b>HCO3-</b> by mass action', 'A-aula', A_, '↓CO2 baixa HCO3-', 12, "lâmina 12: alcalose respiratória com ↓HCO3-",
    extra='Less CO2 pulls CO2 + H2O ⇌ H2CO3 ⇌ HCO3- + H+ to the left.<br>pH rises while HCO3- falls.', itens=['L12c'], lacuna=LAC_),
 ak('malk-prim', 1475203905213, 'A-aula', A_, 'alcalose metabólica: ↑HCO3- ou ↓H+', 12, "lâmina 12; objetivo 13 (vômito no verso AnKing)", itens=['L12d', 'L13']),
 ak('malk-comp', 1475203917075, 'V-prova', A_, 'compensação: hipoventila, ↑PCO2', 12, "lâmina 12; q-0153 (vômitos → pH 7,6)", itens=['L12d', 'Q0153']),
]

# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05): auditoria de completude + seções inteiras do recurso (busca/secoes)
CARDS += [
 au('rpe-ph-compartimentos', ORG('<b>Normal pH</b> by compartment:<br><br>- arterial plasma: 7.35 to 7.45<br>- venous plasma: {{c1::7.31}} to 7.41<br>- inside cells: {{c1::6.7}} to {{c1::7.1}}'), 'A-aula', A_, 'pH venoso e intracelular', 1, "lâmina 1",
    extra='Venous blood carries more CO2, so its pH is slightly lower.<br>Cells make acids, so their interior is more acidic than plasma.', itens=['L1'], organizador=True, lacuna=LAC_),
 au('rpe-ph-escala', 'A <b>neutral</b> solution has [H+] equal to [OH-], which at 25 degrees Celsius is pH {{c1::7}}', 'A-aula', A_, 'pH = −log[H+] e neutro', 2, "lâmina 2",
    extra='pH is the negative log of [H+].<br>Below 7 is acidic and above 7 is basic.<br>Each pH unit is a tenfold change in [H+].', itens=['L2'], lacuna=LAC_),
 ak('rpe-base-bronsted', 1559946485118, 'A-aula', A_, 'base de Brønsted aceita H+', 2, "lâmina 2: base recebe H+ (seção MCAT Acid-Base)", itens=['L2b']),
 au('rpe-acetico', 'In 0.1 M <b>acetic acid</b> only about {{c1::1.3}}% of the molecules ionize, which is why the Ka of a weak acid is a very small number', 'R-detalhe', A_, 'ácido acético ioniza pouco', 3, "lâmina 3",
    extra='[H+] = [A-] = 0.0013 M and [HA] = 0.0987 M.<br>Ka = 1.78 x 10^-5, so pKa is 4.75.', itens=['L3b', 'L3'], lacuna=LAC_),
 au('rpe-fosforico', ORG('<b>Phosphoric acid</b> (H3PO4) loses its H+ in three steps:<br><br>- H3PO4 to H2PO4-: pKa {{c1::2.1}}<br>- H2PO4- to HPO4 2-: pKa {{c1::7.2}}<br>- HPO4 2- to PO4 3-: pKa {{c1::12.3}}'), 'A-aula', A_, 'três pKas do fosfato', 4, "lâminas 4 e 9",
    extra='Only the middle pair, H2PO4- and HPO4 2-, has a pKa near blood pH.<br>The other two pairs are too far from 7.4 to buffer there.', itens=['L4b'], organizador=True, lacuna=LAC_),
 ak('rpe-poliprotico', 1559946921266, 'R-detalhe', A_, 'ácido poliprótico perde mais de um H+', 4, "lâminas 4 e 9: fosfato com três pKas (seção MCAT Acid-Base)", itens=['L4b']),
 au('rpe-preparo', 'A <b>buffer</b> is made by mixing a weak acid with its salt, or by adding {{c1::strong base}} to the weak acid until about half of it is ionized', 'A-aula', A_, 'como se prepara um tampão', 5, "lâmina 5; Marzzoco; q-0346",
    extra='0.05 mol acetic acid plus 0.05 mol sodium acetate in 1 L make a 0.1 M buffer at pH 4.7.<br>So do 0.1 mol acetic acid plus enough NaOH to reach pH 4.7.', itens=['L5', 'Q0346'], lacuna=LAC_),
 au('rpe-oh-neutraliza', 'In a <b>buffer</b>, added OH- meets the H+ that the weak acid releases and is turned into {{c1::water}}', 'V-pilar', A_, 'HA neutraliza o OH- adicionado', 5, "lâmina 5",
    extra='The weak acid (HA) is the reserve that answers added base, so [A-] rises and [HA] falls.<br>The conjugate base is the reserve that answers added acid.', itens=['L5b'], lacuna=LAC_),
 au('rpe-esgotamento', 'Once added H+ has used up the buffer\'s {{c1::conjugate base}}, the solution stops buffering and pH falls <b>sharply</b>', 'V-prova', A_, 'tampão esgota', 5, "lâmina 5; q-0090 (alternativas A e D); lista q2c",
    extra='A buffer softens a pH change but does not erase it.<br>Its capacity is set by the moles of A- and HA present.', itens=['L5c', 'Q0090'], lacuna=LAC_),
 au('rpe-por-que-1', 'At 1 pH unit above the pKa the base to acid ratio is 10 to 1, and beyond that too little {{c1::HA}} is left to neutralize added <b>OH-</b>', 'A-aula', A_, 'por que a faixa é pKa ± 1', 8, "lâmina 8; lista q2c; Marzzoco",
    extra='Outside pKa plus or minus 1 the curve turns steep.<br>At pH 6.7 an acetate buffer has 1 acetic acid for 100 acetate and no longer buffers.<br><br>' + IMG('bq04-titulacao.png'), itens=['L8', 'F4-2'], lacuna=LAC_),
 au('rpe-swan-pitts', 'When dogs received 14 mmol/L of H+, free [H+] rose only from 36 to {{c1::72}} nmol/L, because body <b>buffers</b> absorbed almost all of it', 'A-aula', A_, 'experimento de Swan & Pitts', 9, "lâmina 9",
    extra='Of 14,000,000 nmol/L infused, only 36 nmol/L stayed free.<br>Blood pH fell from 7.44 to 7.14.', itens=['L9'], lacuna=LAC_),
 au('rpe-40nm', 'Blood at pH 7.4 holds about 40 nM of free H+, so adding only 0.1 µM more drops <b>pH</b> to about {{c1::6.85}}', 'A-aula', A_, '[H+] de 40 nM no sangue', 9, "lista q1",
    extra='40 nM plus 100 nM gives 140 nM of H+.<br>The log scale makes a small amount of H+ matter a lot.', itens=['F4-1'], lacuna=LAC_),
 ak('rpe-tampoes-lec', 1475178146449, 'A-aula', A_, 'tampões do líquido extracelular', 10, "lâmina 10: fluido extracelular com fosfato e bicarbonato (seção First Aid Buffers)", itens=['L10']),
 ak('rpe-bicarb-sangue', 1555792610095, 'V-pilar', A_, 'bicarbonato é o principal tampão do sangue', 10, "lâmina 10: bicarbonato 64% do tampão do plasma (seção MCAT Bicarbonate Buffer)", itens=['L10', 'L10b']),
 ak('rpe-bicarb-base', 1475178159080, 'A-aula', A_, 'HCO3- é a forma base', 10, "lâminas 10-11 (seção Costanzo Buffering)", itens=['L10c']),
 au('rpe-cadeia', 'In blood, CO2 + H2O ⇌ {{c1::H2CO3}} ⇌ H+ + {{c1::HCO3-}}, the main <b>buffer</b> pair', 'V-pilar', A_, 'cadeia do tampão bicarbonato', 10, "lâminas 10-11",
    extra='H2CO3 is carbonic acid and HCO3- is bicarbonate.<br>CO2 is the acid form and HCO3- the base form, with a pKa of 6.1.', itens=['L10c'], lacuna=LAC_),
 au('rpe-aberto-fechado', 'Adding 12 mM of H+ to plasma (HCO3- 24 mM, CO2 1.2 mM) gives pH 7.1 in the open system, but a <b>closed</b> system would fall to about {{c1::6.1}}', 'A-aula', A_, 'aberto × fechado em números', 11, "lâmina 11; objetivo 10; Marzzoco 1.4",
    extra='Open: the lungs exhale the new CO2, so only HCO3- falls, from 24 to 12.<br>Closed: CO2 rises to 13.2 mM and the ratio drops to about 1.', itens=['L11', 'LV5'], lacuna=LAC_),
 au('rpe-razao-4', 'A <b>buffer</b> with pKa 7.4 at pH 8 has a base to acid ratio of about {{c1::4}}, because pH minus pKa is 0.6', 'V-prova', A_, 'razão base/ácido a partir do pH', 7, "provas 2020/2021 (q-0143, q-0036)",
    extra='log 4 is about 0.6.<br>So 100 mmol of buffer holds 80 mmol A- and 20 mmol HA.', itens=['Q0036', 'Q0143'], lacuna=LAC_),
 au('rpe-hh-inversa', 'Blood with pH 7.03 and dissolved CO2 of 1.1 mM has HCO3- of about {{c1::9.4}} mM, below the normal 24, so the acidosis is <b>metabolic</b>', 'A-aula', A_, 'HH invertida para achar HCO3-', 11, "lista q6-q7",
    extra='pH minus pKa is 7.03 minus 6.1, or 0.93, a ratio near 8.5.<br>So HCO3- is 8.5 times 1.1 mM.', itens=['F5-4'], lacuna=LAC_),
 ak('rpe-co2-sobe', 1475204000469, 'A-aula', A_, '↑CO2 baixa o pH', 12, "lâmina 12: acidose respiratória (seção B&B Acid-Base Principles)", itens=['L12b']),
 ak('rpe-co2-cai', 1475204021869, 'A-aula', A_, '↓CO2 eleva o pH', 12, "lâmina 12: alcalose respiratória (seção B&B Acid-Base Principles)", itens=['L12c']),
 ak('rpe-quimiorreceptor', 1473462274943, 'A-aula', A_, 'quimiorreceptor e hiperventilação', 12, "q-0145; Lehninger (tronco encefálico) (seção B&B Extra)", itens=['Q0145', 'LV4']),
 au('rpe-comp-acidemia', 'Low blood pH speeds breathing, more CO2 is exhaled, and the equilibrium CO2 + H2O ⇌ H2CO3 ⇌ H+ + HCO3- shifts {{c1::left}}, so <b>pH</b> rises', 'V-prova', A_, 'compensação da acidemia em etapas', 12, "q-0145; q-0037",
    extra='Less CO2 means less H+ is formed.<br>This is why blood at pH 7.1 comes with fast breathing and low CO2.', itens=['Q0145', 'Q0037'], lacuna=LAC_),
 au('rpe-comp-alcalemia', 'High blood pH slows breathing, CO2 builds up, and the equilibrium CO2 + H2O ⇌ H2CO3 ⇌ H+ + HCO3- shifts {{c1::right}}, so <b>pH</b> falls back', 'V-prova', A_, 'compensação da alcalemia em etapas', 12, "q-0153",
    extra='More CO2 means more H+ is formed.<br>This is why the alkalosis of vomiting comes with slow breathing and high CO2.', itens=['Q0153'], lacuna=LAC_),
 au('rpe-vomito', 'Repeated <b>vomiting</b> loses stomach HCl and raises blood pH, a {{c1::metabolic}} alkalosis', 'A-aula', A_, 'vômito → alcalose metabólica', 13, "q-0153 (prova 2024)",
    extra='Less H+ in the body means HCO3- rises.<br>Breathing slows, so CO2 rises to bring the pH back down.', itens=['Q0153', 'L13'], lacuna=LAC_),
 au('rpe-escolha', 'For a buffer at pH 6 to 7, phosphate (pKa 7.2) fits, but acetic acid (pKa 4.8) is almost all {{c1::acetate}} there and cannot neutralize added <b>base</b>', 'V-prova', A_, 'escolher o tampão pelo pKa', 8, "q-0346; discursiva composta",
    extra='Above pKa plus 1 almost no acetic acid is left.<br>Acetic acid suits pH 3.8 to 5.8 instead.', itens=['Q0346', 'F16-1', 'F17-1'], lacuna=LAC_),
]

# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): propostas em arquivos-trabalho/revisao-bioquimica-uc01-2026-11-14/bq04.json,
# decisões em aplicado-bq04.json. Retirar = sair do spec (o instalador suspende com NEBLI::retirado::<retirado-motivos.json>).
BQR_ = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
BQR_RETIRAR = {"rpe-comp-acidemia", "rpe-comp-alcalemia", "plasma-pct", "rpe-bicarb-base", "rpe-co2-sobe", "rpe-co2-cai"}
CARDS = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
CARDS += [
 au('bqr-org-disturbios', ORGD('<b>Blood acid-base disorders</b>, read from the bicarbonate system:<br><br>- low pH, <u>low HCO3-</u>, CO2 falls by compensation: {{c1::metabolic acidosis}}<br>- low pH, <u>high CO2</u>, HCO3- rises by mass action: {{c1::respiratory acidosis}}<br>- high pH, <u>high HCO3-</u>, CO2 rises by compensation: {{c1::metabolic alkalosis}}<br>- high pH, <u>low CO2</u>, HCO3- falls by mass action: {{c1::respiratory alkalosis}}'),
    'V-pilar', A_, 'quadro dos quatro distúrbios', 12, "lâmina 12 (quadro dos quatro distúrbios); prova P1 2021 resolvida (HCO3- em falta = metabólica, CO2 em excesso = respiratória)",
    extra='The variable that moved first names the cause: HCO3- for metabolic, CO2 for respiratory.<br>In a metabolic disorder the lungs move CO2 the same way as HCO3-, which pulls pH back toward 7.4.',
    itens=['L12', 'L12b', 'L12c', 'L12d', 'F14-1'], organizador=True, lacuna=BQR_),
 ak('bqr-hco3-normal', 1475200506347, 'A-aula', A_, 'HCO3- normal 24 mM', 11, "gabarito da lista P1 q7 e prova P1 2021 resolvida: o HCO3- normal de 24 mM é o ponto de partida de todo cálculo de distúrbio", itens=['F15-1', 'F5-4', 'F14-1']),
]
_BQR_EXTRA_ADD = {  # cópias AnKing: acrescentar ao Extra, sem apagar o original
 'macid-comp': 'Less CO2 pulls CO2 + H2O ⇌ H2CO3 ⇌ H+ + HCO3- to the left, so less H+ forms and pH rises toward normal.',
 'malk-comp': 'Retained CO2 pushes the equilibrium to the right, forming H+ and bringing pH back down.',
 'bicarb-pk': 'Carbonic acid itself has a pKa near 3.6.<br>6.1 is the apparent pKa that counts dissolved CO2 as the acid, since dissolved CO2 outnumbers H2CO3 by hundreds to one.',
}
_BQR_EXTRA = {  # autorais: verso refeito (abrangência)
 'razao-20': '24 mM HCO3- over 1.2 mM CO2 (0.03 × 40 mmHg).<br>pH = 6.1 + log 20 = 6.1 + 1.3 = 7.4.<br>The lungs adjust CO2 within minutes and the kidneys adjust HCO3- over days, so together they hold the ratio.',
 'volatil': 'Fixed (metabolic) acids, such as lactic, sulfuric and phosphoric acid, cannot be exhaled and must be buffered.<br>Sulfuric acid comes from the sulfur amino acids (methionine, cysteine) and phosphoric acid from phospholipids.',
 'rpe-ph-compartimentos': 'Venous blood carries more CO2, so its pH is slightly lower.<br>Cells make acids, so their interior is more acidic than plasma.<br>Textbooks give 6.0 to 7.4 inside cells, depending on cell type.',
 'eficiencia': 'A 0.1 M buffer absorbs ten times more acid than a 0.01 M one.<br>Buffering capacity is the amount of acid or base a buffer absorbs before its pH moves one unit.',
}
for _c in CARDS:
    if _c["key"] in _BQR_EXTRA_ADD:
        _c["extra_add"] = (_c["extra_add"] + "<br>" if _c.get("extra_add") else "") + _BQR_EXTRA_ADD[_c["key"]]
    if _c["key"] in _BQR_EXTRA:
        _c["extra"] = _BQR_EXTRA[_c["key"]]
for _c in CARDS:
    if _c["key"] == "malk-prim":  # F-20261113-CLAUDE-09: lista clínica de causas tirada do Extra; figura AnKing fica
        _c["fields_override"] = {"Extra": '<div><img src="0e7e633ce068dc739fda90e4ffddcd3f.webp" width="950px"><br></div>'}
REESCRITA_MOTIVOS.setdefault("malk-prim", {})["Extra"] = "F-20261113-CLAUDE-09: clínica tirada do Extra (causas de alcalose metabólica por cloreto urinário: vômito, diuréticos, fibrose cística, Bartter, Gitelman etc.); figura AnKing igual"
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): mecanismo/abrangência acrescentado ao Extra sem apagar o original"} for k in _BQR_EXTRA_ADD})

finalizar(CARDS, HERE, BUSCA)

_FIX = {'rpe-base-bronsted': 'A/an {{c2::Brønsted-Lowry}}&nbsp;<b>base</b> is a substance that {{c1::accepts H<sup>+</sup>}}.', 'rpe-poliprotico': '{{c1::Polyprotic acids}}&nbsp;are acids that can lose <b>more than one</b> {{c2::proton}} per molecule.', 'rpe-tampoes-lec': '<div>The major buffers of the <u>extracellular fluid</u> are {{c1::bicarbonate}} (HCO<sub>3</sub><sup>-</sup>) and {{c2::phosphate}}</div>', 'rpe-co2-sobe': '<div><div><div><u>Increased</u> CO<sub>2</sub> causes a(n) {{c1::decrease}} in <b>arterial pH</b> </div></div></div>', 'rpe-co2-cai': '<div><div><div><u>Decreased</u> CO<sub>2</sub>, secondary to hyperventilation, causes a(n) {{c1::increase}} in <b>arterial pH</b> </div></div></div>', 'rpe-quimiorreceptor': '<div>In response to {{c2::decreased}} <b>pH</b> sensed by <b>chemoreceptors</b>, the breathing rate {{c1::increases}} (hyperventilation)</div>', 'ka-forte': '{{c2::High}}&nbsp;<i>K<sub>a</sub></i>&nbsp;= {{c1::strong}} acid.', 'bronsted': 'A/an {{c1::Brønsted-Lowry}} acid is a <u>proton</u> {{c2::donor}}.', 'pk-forte': '<div>A <b>strong acid</b> (e.g., HCl) has a(n) {{c1::lower}} <b>pK</b> than a weak acid</div>', 'hh': '<div>The <b>Henderson-Hasselbalch equation</b> for <i>any</i> <u>buffer</u> states that:</div><br><div>{{c2::pH}} = pK<sub>a</sub> + log ({{c1::[A<sup>-</sup>]/[HA]}})</div>', 'hh-bicarb': '<div>The Henderson-Hasselbalch equation for the <b>bicarbonate</b> buffer (HCO<sub>3</sub><sup>-</sup>/CO<sub>2</sub>) states that:</div><br><div>{{c2::pH}} = 6.1 + log ([HCO<sub>3</sub><sup>-</sup>] / (0.03 × {{c1::P<sub>CO2</sub>}}))</div>', 'bicarb-pk': '<div>The pKa of the <b>bicarbonate</b> buffer (HCO<sub>3</sub><sup>-</sup>/CO<sub>2</sub>) is {{c1::6.1}}</div>', 'his-hb': '<b>Hemoglobin</b> acts as a buffer at physiologic pH because of the <u>high concentration</u> of {{c2::histidine}}.', 'macid-prim': '<div>The <i>primary disturbance</i> in <b>metabolic acidosis</b> is a(n) {{c2::decrease}} in {{c1::HCO<sub>3</sub><sup>-</sup>}}</div>', 'macid-comp': '<div><u>Low</u> arterial pH (metabolic acidosis) causes <i>compensatory</i> {{c1::hyper}}<b>ventilation</b> with consequent {{c1::decreased}} <b>P<sub>CO2</sub></b></div>', 'racid-prim': 'The <i>primary disturbance</i> in <b>respiratory acidosis</b> is {{c1::hypo}}<u>ventilation</u>, which results in {{c1::increased}} <b>CO<sub>2</sub></b>', 'racid-massa': '<div><u>Raised</u> CO<sub>2</sub> (respiratory acidosis) causes a(n) {{c1::increase}} in <b>HCO<sub>3</sub><sup>-</sup></b> by mass action</div>', 'ralk-prim': '<div>The <i>primary disturbance</i> in <b>respiratory alkalosis</b> is {{c1::hyper}}<u>ventilation</u>, which results in {{c1::decreased}} <b>CO<sub>2</sub></b></div>', 'malk-prim': '<div>The <i>primary disturbance</i> in <b>metabolic alkalosis</b> is a(n) {{c2::increase}} in {{c1::HCO<sub>3</sub><sup>-</sup>}} OR a(n) {{c2::decrease}} in {{c1::H<sup>+</sup>}}</div>', 'malk-comp': '<div><u>High</u> arterial pH (metabolic alkalosis) causes <i>compensatory</i> {{c1::hypo}}<b>ventilation</b> with consequent {{c1::increased}} <b>P<sub>CO2</sub></b></div>'}
_FIX_MOT = {'rpe-base-bronsted': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'rpe-poliprotico': 'lacuna longa (“losing more than a single proton per molecule”) reduzida a “proton” e dica “doing what?” removida (MODELOS B4, B5); sentido igual', 'rpe-tampoes-lec': 'sigla e negrito tirados de dentro da lacuna (MODELOS B4, C1); sentido igual', 'rpe-co2-sobe': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'rpe-co2-cai': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'rpe-quimiorreceptor': '“(hyperventilation)” e sublinhado tirados da lacuna (MODELOS B4, C1); sentido igual', 'ka-forte': 'dica de alternativa “strong or weak” removida da lacuna (MODELOS B5, conferência final); sentido igual', 'bronsted': 'sublinhado tirado de dentro da lacuna e lacuna reduzida ao termo que se decora (MODELOS B4, C1); sentido igual', 'pk-forte': 'sublinhado tirado de dentro da lacuna e negrito reduzido (MODELOS C1); sentido igual', 'hh': 'lacuna da equação inteira reduzida à razão [A-]/[HA] (MODELOS B4: 1–3 palavras); equação igual', 'hh-bicarb': 'lacuna da equação inteira reduzida à PCO2 do denominador e negrito só em “bicarbonate” (MODELOS B4, C1); equação igual', 'bicarb-pk': 'negrito reduzido ao tampão (MODELOS C1: só o fragmento que discrimina); sentido igual', 'his-hb': 'negrito tirado de dentro da lacuna (MODELOS C1); sentido igual', 'macid-prim': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'macid-comp': '“Decreased” arterial pH trocado por “Low”, que não entrega a resposta “decreased” (MODELOS B3); negrito fora da lacuna; sentido igual', 'racid-prim': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'racid-massa': '“Increased” CO2 trocado por “Raised”, que não entrega “increase” (MODELOS B3); formatação fora da lacuna; sentido igual', 'ralk-prim': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'malk-prim': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'malk-comp': '“Increased” arterial pH trocado por “High”, que não entrega “increased” (MODELOS B3); negrito fora da lacuna; sentido igual'}
for _k, _v in _FIX.items():
    _c = next((c for c in CARDS if c["key"] == _k), None)
    if _c is None: continue  # retirada na revisão F-20261114-CLAUDE-01
    _c["text"] = _v
    REESCRITA_MOTIVOS.setdefault(_k, {})["Text"] = _FIX_MOT[_k]

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"rpe-esgotamento": "ganho: aqui é o esgotamento do tampão; em base-conjugada é a definição do par", "rpe-aberto-fechado": "ganho: aqui é o pH do sistema fechado em números; em bicarb-pk é o pKa do par", "rpe-co2-sobe": "ganho: aqui o CO2 baixa o pH; em ralk-massa a queda do CO2 baixa o HCO3-", "rpe-co2-cai": "ganho: aqui a queda do CO2 eleva o pH; em racid-massa o CO2 alto eleva o HCO3-", "ralk-prim": "ganho: aqui hiperventilação é o defeito primário (alcalose respiratória); em macid-comp é a compensação da acidose metabólica", "ralk-massa": "ganho: espelho de racid-massa; aqui a queda de CO2 baixa o HCO3-", "malk-comp": "ganho: aqui hipoventilação é a compensação da alcalose metabólica; em racid-prim é o defeito primário da acidose respiratória"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    _c = next((c for c in CARDS if c["key"] == _k), None)
    if _c is not None: _c["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq04-titulacao.png": "lâmina 8 (cópia da turma): curva de titulação do ácido acético com o ponto de inflexão em pH = pKa (4,76) e a região de tamponamento 3,76-5,76 destacada"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "como o tampão segura o pH: ácido fraco/base conjugada, Henderson-Hasselbalch, pKa ± 1, bicarbonato como sistema aberto e leitura de acidose/alcalose", "centrais": [["ácidos", "forca-acido", "pk-forte", "pka-org"], ["tampão", "tampao-def", "tampao-mecanismo", "rpe-oh-neutraliza", "rpe-esgotamento", "rpe-razao-4", "rpe-escolha", "hh", "ph-igual-pk", "faixa-1", "titulacao", "eficiencia"], ["fisiológicos", "compartimentos", "sistema-aberto", "razao-20", "rpe-bicarb-sangue", "rpe-cadeia"], ["distúrbios", "paciente-71", "tampao-calculo", "disturbio-regra", "macid-prim", "macid-comp", "malk-comp"], ["revisão Bioquímica UC01", "bqr-org-disturbios"]], "exemplos": ["vomito"], "outras_aulas": ["curva de titulação de aminoácidos e pI (06 Aminoácidos)", "efeito Bohr, transporte de CO2 e anidrase carbônica (12-13 Hemoglobina)", "pH × atividade enzimática (20 Enzimas I)", "compensação renal (fisiologia renal)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# formatação final independente (15/11, gate 12): correções do revisor de formatação (texto, extra); None = não mexe
FMTFINAL = {"rpe-ph-compartimentos": ['<div data-nebli-organizacao="true"><b>Normal pH</b> by compartment:<br><br>- arterial plasma: 7.35 to 7.45<br>- venous plasma: {{c1::7.31}} to {{c1::7.41}}<br>- inside cells: {{c1::6.7}} to {{c1::7.1}}</div>', None]}  # 7.31 saía da conta com o 7.41 visível (MODELOS B3)
for _c in CARDS:
    if _c["key"] in FMTFINAL:
        _t, _x = FMTFINAL[_c["key"]]
        if _t: _c["text"] = _t
        if _x is not None: _c["extra"] = _x
