# Especificação — Transporte de água (UC01 P3, Fisiologia de membranas; 19 lâminas de transporte epitelial). Pipeline v20: todo card aponta os itens da lista.json.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {k: {"Extra": "crédito da imagem retirado de baixo da figura (MODELOS C5); conteúdo igual"} for k in ("adh-aqp2", "sigma", "nkcc-secundario", "ddp-pct")}
STRIP_IMG = {}

SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-fi30-20261113a"
SHORT = "u1fi30"
LESSON = "2026-uc01-fisiologia-30-transporte-agua"
DECK = "NEBLI::UC01::P3::Fisiologia::30 Transporte de água"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 13/11/2026"
_FIGS = [7, 11, 19]
MEDIA = {f"fi30-s{n}.png": f"img/fi30-s{n}.png" for n in _FIGS}
IMG = lambda n: f'<img src="fi30-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Significado + palavra (13/11/2026) em AnKing, acervos externos e NEBLI vivo, 23 consultas (busca/semantica.jsonl: absorção, superfície, barreiras, vias, difusão, acoplado, "
         "facilitada, primário, secundário, DDP, leaky, água, aquaporina, tonicidade, reflexão, RVI, furosemida, oncótica, secretor, reidratação, SGLT, osmorreceptor, volume) e 6 por palavra. "
         "Notas NEBLI vivas da Fisiologia 02 e 07, Biologia Celular 03 e UC08 Fisiologia. ")
EXCLUIDOS = [
 (1463844517299, "receptor V2 na basolateral: rim, não dado na aula (a aula dá a inserção de aquaporinas)"),
 (1461884867388, "ação principal do ADH: renal, coberto pelo AnKing da aquaporina-2 e pelo autoral ducto-coletor"),
 (1471466713144, "lipossolúveis cruzam o endotélio: o organizador de transporte da Fisiologia 07 já diz difusão simples"),
 (1474670498150, "CFTR: fibrose cística, não dado na aula"), (1516667142242, "rotavírus e reidratação: clínica; a reidratação entra no autoral ors"),
 (1475784210709, "classe dos diuréticos de alça: farmacologia (UC19)"),
]
FORA_DO_RECORTE = []
A_ = "A-fi30"
LAC_ = ("busquei em AnKing, acervos externos e notas NEBLI vivas por significado e palavra (23 consultas de absorção, vias, mecanismos, água, aquaporinas, tonicidade, "
        "regulação de volume e pressão oncótica, mais 6 por palavra); nenhum card cobra esta relação do item como a aula ensina")

CARDS = [
 au('absorver', 'Intestinal <b>absorption</b> means moving a nutrient from the lumen into the {{c1::bloodstream}}, not just into the enterocyte',
    'A-aula', A_, 'o que é absorver', 2, "lâmina 2 e apostila",
    extra='Nutrients are absorbed as small molecules or ions, after digestion.', itens=['L2', 'L3', 'L4', 'L18'], lacuna=LAC_),
 au('eficiencia', 'Gut absorption is efficient thanks to its {{c1::structure}} and selective thanks to its <b>transport mechanisms</b>',
    'A-aula', A_, 'eficiência × seletividade', 5, "lâmina 5",
    extra='Structure means a huge surface drained by nearby capillaries and lymphatics.', itens=['L5'], lacuna=LAC_),
 au('superficie', 'The intestinal <b>mucosa</b> offers an absorptive surface of about {{c1::200 to 500}} m², some 600 times a smooth tube of the same size',
    'A-aula', A_, 'superfície de absorção', 6, "lâmina 6 e apostila",
    extra='Capillaries and lymphatics close to the epithelium drain nutrients fast, so they do not pile up in the mucosa.', itens=['L6'], lacuna=LAC_),
 sh(1791023296918, 'azul', A_, 'microvilosidades, vilosidades e pregas', 7, "nota NEBLI viva (UC08 Fisiologia)", itens=['L7']),
 au('barreiras', ORG('<b>Barriers</b> an absorbed nutrient crosses:<br><br>- enterocyte membrane facing the lumen: {{c1::luminal membrane}}<br>- enterocyte membrane facing the tissue: {{c1::basolateral membrane}}<br>- wall of the vessel that carries it away: {{c1::endothelium}} (capillary or lymphatic)'),
    'A-aula', A_, 'barreiras absortivas', 7, "lâmina 7",
    extra='Circular folds, villi and microvilli build the surface, and the junctional complex seals the cells together.<br><br>' + IMG(7), itens=['L7'], organizador=True, lacuna=LAC_),
 au('vias', ORG('<b>Epithelial routes</b> of absorption:<br><br>- through the luminal and basolateral membranes: {{c1::transcellular}}<br>- between cells, through the junctional complexes: {{c1::paracellular}}'),
    'V-pilar', A_, 'transcelular × paracelular', 8, "lâminas 8 e 15, apostila",
    extra='The paracellular route is always passive and carries ions, water and small molecules.', itens=['L8', 'L15'], organizador=True, lacuna=LAC_),
 sh(1791000304527, 'azul', A_, 'junção oclusiva barra a via paracelular', 8, "nota NEBLI viva (UC08 Fisiologia)", itens=['L15']),
 sh(1794523231492, 'azul', A_, 'tipos de transporte', 9, "nota NEBLI viva (Fisiologia 07)", itens=['L9', 'L12', 'L13', 'BL4']),
 au('acoplado', ORG('<b>Coupled transport</b> by direction:<br><br>- both solutes move the same way: {{c1::cotransport}}<br>- solutes move in opposite directions: {{c1::countertransport}}'),
    'A-aula', A_, 'co × contra-transporte', 11, "lâminas 10–11 e livro",
    extra='Countertransporters are also called exchangers.<br>Carriers move ions, amino acids and sugars, while channels move ions and water.<br><br>' + IMG(11), itens=['L10', 'L11', 'BL1', 'Q0181'], organizador=True, lacuna=LAC_),
 sh(1794523233466, 'azul', A_, 'carregador satura', 12, "nota NEBLI viva (Fisiologia 07)", itens=['L12']),
 au('eletroquimico', 'For <b>ions</b>, the force behind facilitated diffusion is the {{c1::electrochemical}} gradient: concentration plus membrane potential',
    'A-aula', A_, 'gradiente eletroquímico', 12, "lâmina 12 e livro",
    extra='An ion is drawn toward the side of opposite charge.', itens=['L12', 'BL2'], lacuna=LAC_),
 sh(1794523231042, 'azul', A_, 'ativo primário usa ATP', 13, "nota NEBLI viva (Fisiologia 07)", itens=['L13']),
 sh(1794523241618, 'azul', A_, 'Na+/glicose é ativo secundário', 14, "nota NEBLI viva (Fisiologia 07)", itens=['L14']),
 sh(1791000310976, 'azul', A_, 'Na+/K+-ATPase basolateral do enterócito', 14, "nota NEBLI viva (Fisiologia 07)", itens=['L14', 'F1-2']),
 sh(1794523242542, 'azul', A_, 'SGLT1 no enterócito', 14, "nota NEBLI viva (Fisiologia 07)", itens=['F1-2']),
 sh(1791000306802, 'azul', A_, 'GLUT-2 na saída', 14, "nota NEBLI viva (Fisiologia 07)", itens=['F1-2']),
 au('enterocito', ORG('<b>Enterocyte glucose uptake</b> by step:<br><br>- basolateral pump keeps Na+ low inside: {{c1::Na+/K+-ATPase}}<br>- luminal carrier lets Na+ drag glucose in: {{c1::SGLT1}}<br>- basolateral exit down the gradient: {{c1::GLUT2}}'),
    'V-pilar', A_, 'cadeia do enterócito', 14, "apostila §2.4",
    extra='The pump pays in ATP for the glucose that SGLT1 brings in uphill.<br>SGLT means sodium-glucose linked transporter and GLUT glucose transporter.', itens=['F1-2', 'L14'], organizador=True, lacuna=LAC_),
 au('ddp-transepitelial', 'In the <b>paracellular route</b>, ions follow both their concentration gradient and the {{c1::transepithelial}} potential difference',
    'A-aula', A_, 'DDP transepitelial', 16, "lâmina 16 e apostila",
    extra='A cation drifts toward the more negative side, even against its concentration.', itens=['L16'], lacuna=LAC_),
 ak('ddp-pct', 1474932464289, 'A-aula', A_, 'cotransporte deixa a luz negativa', 16, "potencial transepitelial (lâmina 16)", itens=['L16']),
 au('leaky-tight', ORG('<b>Intestinal epithelium</b> along its length:<br><br>- duodenum and jejunum, loose junctions, low gradients and voltage: {{c1::leaky}}<br>- ileum and colon, sealed junctions, high gradients and voltage: {{c1::tight}}'),
    'V-pilar', A_, 'leaky × tight', 19, "lâmina 19 e apostila",
    extra='Leaky segments absorb fast through the paracellular route, while tight ones spend more energy and fine-tune the final composition.<br><br>' + IMG(19), itens=['L19'], organizador=True, lacuna=LAC_),
 au('agua-segue', '<b>Water</b> is never pumped: it crosses the epithelium only by {{c1::osmosis}}, following the absorbed solute',
    'V-pilar', A_, 'água segue o soluto', 19, "apostila, gabarito P2 e livro",
    extra='To move water, the epithelium moves salt and nutrients.<br>The intestine also needs aquaporins in both membranes.', itens=['F1-1', 'F51-1', 'BL2', 'F1-3'], lacuna=LAC_),
 sh(1791000310852, 'azul', A_, 'absorção intestinal de água é passiva', 19, "nota NEBLI viva (UC08 Fisiologia)", itens=['F1-1']),
 au('aquaporina', 'An <b>aquaporin</b> is a {{c1::channel}}, not a carrier or pump: it only speeds osmosis in the direction the gradient sets',
    'A-aula', A_, 'aquaporina é canal', 19, "apostila e P2/P3 (Q6)",
    extra='It spends no energy.<br>Flow direction comes from osmotic and hydrostatic pressure differences.', itens=['F1-4', 'F54-1'], lacuna=LAC_),
 au('ducto-coletor', 'In the <b>collecting duct</b>, aquaporins sit permanently in the basolateral membrane, and ADH adds them to the {{c1::apical}} membrane by inserting vesicles',
    'V-prova', A_, 'ADH e aquaporinas', 19, "prova (q-0180) e apostila",
    extra='ADH is antidiuretic hormone.<br>Water then follows the salty medullary interstitium, and the urine is concentrated.', itens=['Q0180', 'F1-4'], lacuna=LAC_),
 ak('adh-aqp2', 1475101613908, 'A-aula', A_, 'ADH insere aquaporina-2', 19, "ADH e aquaporinas (q-0180)", itens=['Q0180']),
 au('epitelio-secretor', 'An epithelium that <b>secretes</b> isotonic NaCl takes Cl- in through a basolateral NKCC and lets it out through an apical {{c1::Cl- channel}}, while Na+ and water follow between the cells',
    'V-prova', A_, 'epitélio secretor de NaCl', 19, "prova (q-0181) e resumo P3",
    extra='NKCC is the Na+-K+-2Cl- cotransporter, and the basolateral Na+/K+-ATPase keeps it running.<br>Secretory epithelia line glands, while absorptive ones line the gut and kidney tubules.<br><br>' + IMG(11), itens=['Q0181', 'F55-3'], lacuna=LAC_),
 sh(1794507379014, 'azul', A_, 'hipo e hiperosmótico mudam o volume', 19, "nota NEBLI viva (Fisiologia 02)", itens=['Q0159']),
 au('tonicidade', '300 mM sucrose is <b>isotonic</b> to red cells, but 300 mM {{c1::urea}} is hypotonic, because it enters the cell',
    'A-aula', A_, 'osmol efetivo', 19, "livro, apostila e prova (q-0159)",
    extra='Tonicity counts only solutes that cannot cross the membrane.<br>A hypertonic solution of such a solute always shrinks the cell.', itens=['BL3', 'F1-5', 'Q0159'], lacuna=LAC_),
 au('reflexao', 'An isosmotic solution still makes red cells swell when its solute has a <b>reflection coefficient</b> {{c1::below 1}}, because then it is hypotonic',
    'A-aula', A_, 'coeficiente de reflexão', 19, "prova (q-0135) e resumo P3",
    extra='Effective osmotic pressure is σRTC: σ = 1 for an impermeant solute, σ = 0 for one that crosses freely.', itens=['Q0135', 'F55-1'], lacuna=LAC_),
 ak('sigma', 1520719709530, 'A-aula', A_, 'σ é o coeficiente de reflexão', 19, "coeficiente de reflexão (q-0135)", itens=['Q0135']),
 au('rvi', 'After shrinking in a <b>hypertonic</b> medium, a cell takes up solutes and recovers its volume, ending with its osmolarity {{c1::raised}} to match the outside',
    'V-prova', A_, 'recuperação de volume', 19, "provas (q-0136, q-0177, q-0138) e resumo P3",
    extra='Solutes enter through the Na+-K+-2Cl- and Na+-Cl- cotransporters and the Cl-/HCO3- exchanger.<br>An animal cell cannot hold a pressure difference, so it ends in osmotic equilibrium.', itens=['Q0136', 'Q0177', 'Q0138', 'F55-2'], lacuna=LAC_),
 au('volume-regulacao', ORG('<b>Cell volume regulation</b>:<br><br>- after shrinking, ions enter through cotransporters: {{c1::regulatory volume increase}}<br>- after swelling, K+ and Cl- leave: {{c1::regulatory volume decrease}}'),
    'A-aula', A_, 'RVI × RVD', 19, "resumo P3",
    extra='In the decrease, K+ and Cl- leave through K+-Cl- cotransport and K+ and Cl- channels, and water follows.', itens=['F55-2'], organizador=True, lacuna=LAC_),
 au('furosemida', 'Furosemide blocks the Na+-K+-2Cl- cotransporter, so <b>volume recovery</b> after hypertonic stress becomes {{c1::slower}} but still happens',
    'A-aula', A_, 'furosemida e RVI', 19, "provas (q-0137, q-0178)",
    extra='Other entry routes and organic osmolytes still work, only more slowly.', itens=['Q0137', 'Q0178'], lacuna=LAC_),
 ak('nkcc-secundario', 1475023217098, 'A-aula', A_, 'NKCC é ativo secundário', 19, "cotransporte Na+-K+-2Cl- (q-0137)", itens=['Q0137']),
 au('osmorreceptor', 'Cells that sense <b>tonicity</b> through changes in their own volume need {{c1::mechanosensitive}} ion channels in the membrane',
    'A-aula', A_, 'osmorreceptores', 19, "P1 caderno (Q36)",
    extra='Stretch of the membrane opens or closes these channels and changes the cell potential.', itens=['F10-1'], lacuna=LAC_),
 sh(1791141191517, 'azul', A_, 'pressão oncótica', 19, "nota NEBLI viva (Fisiologia 02)", itens=['Q0009']),
 au('edema', 'If albumin leaks into the interstitium, the plasma <b>oncotic pressure</b> that holds water in the vessel falls, causing interstitial {{c1::edema}}',
    'V-prova', A_, 'edema por albumina', 19, "prova (q-0009) e apostila",
    extra='Small solutes balance quickly, so only the large proteins set this force.', itens=['Q0009'], lacuna=LAC_),
 sh(1794507374469, 'azul', A_, 'volume de distribuição', 19, "nota NEBLI viva (Fisiologia 02)", itens=['Q0032']),
 au('nutrientes', ORG('<b>Nutrients</b> the gut absorbs:<br><br>- amino acids, fatty acids and sugars, in large amounts: {{c1::macronutrients}}<br>- Na+, K+, Cl- and HCO3-, which water follows: {{c1::electrolytes}}<br>- vitamins and trace minerals, in small amounts: {{c1::micronutrients}}'),
    'A-aula', A_, 'o que se absorve', 3, "lâminas 3–4 (falta apontada pelo revisor)",
    extra='Water absorption is tied to electrolyte absorption.', itens=['L3', 'L4'], organizador=True, lacuna=LAC_),
 au('secretor-absortivo', '<b>Secretory</b> epithelia include {{c1::salivary glands}} and pancreatic ducts, while <b>absorptive</b> ones include the {{c1::intestinal mucosa}} and renal tubules',
    'A-aula', A_, 'secretor × absortivo', 19, "resumo P3 (falta apontada pelo revisor)",
    extra='Both use the same machinery in opposite directions: secretion moves Cl- out, absorption moves Na+ and nutrients in, and water follows.', itens=['F55-3'], lacuna=LAC_),
 au('transportadores', ORG('<b>Membrane transport proteins</b>:<br><br>- carry water only, driven by osmotic pressure difference: {{c1::aquaporins}}<br>- let ions through, down their electrochemical gradient: {{c1::ion channels}}<br>- bind a molecule and ferry it across, saturable: {{c1::carriers}}<br>- use ATP directly to build gradients: {{c1::ATP-dependent transporters}}'),
    'A-aula', A_, 'classes de transportadores', 10, "Berne e Levy (falta apontada pelo revisor)",
    extra='The ATP-dependent ones create the gradients that channels and carriers then use.', itens=['BL1'], organizador=True, duplicacao_ok="aquaporins também é resposta de agua-segue; o ganho é o mapa das quatro classes", lacuna=LAC_),
]
# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05/07, 13/11): achados de auditoria-completude.json; AnKing, MCAT e NEBLI vivo antes de autoral (busca/semantica.jsonl, chaves rev-*).
RPE_ = "revisão pós-entrega: " + LAC_ + ". Busca de 13/11 por significado (rev-osm, rev-oncotic, rev-adh, rev-sglt, rev-animalcell, rev-nkcc) em AnKing, MCAT e NEBLI vivo: nenhum card diz esta relação."
CARDS += [
 au('rpe-digestao-produtos', ORG('<b>Digestion</b> cuts nutrients into absorbable units:<br><br>- proteins into amino acids and: {{c1::oligopeptides}}<br>- carbohydrates into: {{c1::monosaccharides}}<br>- lipids into fatty acids and: {{c1::monoacylglycerols}}'), 'A-aula', A_, 'o que se absorve', 3, "lâminas 3, 4 e 18", extra='Only small molecules and ions cross the epithelium, so polymers must be broken down first.', itens=['L3', 'L4', 'L18'], lacuna=RPE_, organizador=True),
 au('rpe-drenagem', 'Capillaries and lymphatics next to the <b>absorptive epithelium</b> carry nutrients away fast, which keeps the {{c1::gradient}} from lumen to tissue', 'A-aula', A_, 'drenagem rápida mantém o gradiente', 6, "lâmina 6", extra='If nutrients piled up in the mucosa, uptake would stall.<br>Draining them lets the huge surface work at full speed.', itens=['L6'], lacuna=RPE_),
 au('rpe-capilar-linfatico', 'Past the enterocyte, most absorbed nutrients enter the villus capillaries, while fats enter the central {{c1::lymphatic}} vessel', 'A-aula', A_, 'capilar e linfático do vilo', 7, "lâmina 7; apostila §1.3", extra='These endothelia are the third and fourth barriers, after the apical and basolateral membranes.', itens=['L7'], lacuna=RPE_),
 ak('rpe-lipossoluvel', 1471466713144, 'A-aula', A_, 'lipossolúvel cruza por difusão simples', 9, "lâminas 9-10: critério da difusão simples", itens=['L9']),
 au('rpe-criterio-difusao', 'Only {{c1::lipid-soluble}} solutes cross the bilayer by simple diffusion, so ions, glucose and amino acids need transport proteins', 'A-aula', A_, 'critério: lipossolúvel × proteína', 10, "lâminas 9-10; Berne e Levy cap. 1 p. 7", extra='The bilayer core is oily, so gases and small lipids dissolve in it, while charged or polar solutes cannot.', itens=['L9', 'L10'], lacuna=RPE_),
 au('rpe-sglt-estequiometria', '<b>SGLT1</b> couples {{c1::two}} Na+ to each glucose, so it can concentrate glucose about 10,000-fold inside the enterocyte', 'A-aula', A_, '2 Na+ por glicose', 14, "Berne e Levy cap. 1 p. 17", extra='Each coupled Na+ contributes about 100-fold, from its own gradient and from the negative membrane voltage.<br>That lets the gut clear nearly all glucose from the lumen.', itens=['L14', 'BL4'], lacuna=RPE_),
 au('rpe-onde-absorve', 'Along the gut, nutrients are absorbed mainly in the {{c1::proximal}} segments, while water and electrolytes keep being absorbed all the way to the colon', 'A-aula', A_, 'onde cada coisa é absorvida', 19, "lâmina 19", extra='The leaky proximal segments take the bulk of the load.<br>The tight distal segments use gradients and voltage to finish the water and electrolytes.', itens=['L19'], lacuna=RPE_),
 au('rpe-gradiente-agua', 'As absorbed solutes build up, osmolarity rises from lumen to cell to {{c1::interstitium}}, and water follows across both membranes through aquaporins', 'A-aula', A_, 'ordem do gradiente osmótico', 19, "P2 gabarito Q4; lâmina 19; apostila §3.2", extra='Both the apical and the basolateral membrane need aquaporins, or water would stall inside the cell.', itens=['F51-1', 'L19'], lacuna=RPE_),
 au('rpe-secrecao-nacl', ORG('<b>Isotonic NaCl secretion</b>, step by step:<br><br>- keeps cell Na+ low, basolateral: {{c1::Na+/K+-ATPase}}<br>- loads Cl- into the cell, basolateral: {{c1::NKCC cotransporter}}<br>- lets Cl- out to the lumen, apical: {{c1::Cl- channel}}<br>- then water follows the salt by: {{c1::osmosis}}'), 'V-prova', A_, 'secreção de NaCl em etapas', 19, "q-0181 (P3 discursiva); resumo de veterano P3 p5", extra='The negative lumen pulls Na+ between the cells, so NaCl and water end up on the luminal side.', itens=['Q0181', 'F55-3'], lacuna=RPE_, organizador=True),
 au('rpe-ducto-equilibrio', '<b>Collecting-duct</b> cells always have basolateral aquaporins, so their cytoplasm stays in osmotic {{c1::equilibrium}} with the hyperosmotic medullary interstitium', 'A-aula', A_, 'ducto coletor em equilíbrio com o interstício', 19, "q-0180 alternativa B; P3 Q7", extra='The controlled step is the apical membrane, where ADH inserts aquaporins and lets water leave the lumen.', itens=['Q0180'], lacuna=RPE_),
 au('rpe-ducto-numero', 'The collecting duct sets its water permeability by the {{c1::number}} of apical aquaporins inserted with ADH, not by opening gates on them', 'A-aula', A_, 'aquaporina regulada por número', 19, "q-0180 alternativa C; Berne e Levy cap. 1 p. 7", extra='Without ADH the aquaporin vesicles are retrieved and the apical membrane becomes almost waterproof.', itens=['Q0180'], lacuna=RPE_),
 au('rpe-sem-parede', 'An <b>animal cell</b> has no wall to hold a hydrostatic pressure, so water flow stops only when inside and outside {{c1::osmolarity}} are equal', 'A-aula', A_, 'célula animal: fluxo para com osmolaridades iguais', 19, "q-0138 (P3 Q5); resumo de veterano P3 p3", extra='After recovering volume in a hypertonic medium, the cell sits in osmotic equilibrium at a higher osmolarity.', itens=['Q0138', 'Q0136'], lacuna=RPE_),
 ak('rpe-osmolaridade', 1559945217522, 'A-aula', A_, 'osmolaridade conta partículas', 19, "P3 Q1; resumo de veterano P3 p3", itens=['F55-1']),
 au('rpe-nacl-300', 'A 150 mM <b>NaCl</b> solution has an osmolarity of about {{c1::300}} mOsm/L, because each NaCl dissociates into two particles', 'A-aula', A_, 'osmolaridade do NaCl 150 mM', 19, "P3 Q1; Berne e Levy cap. 1 p. 15", extra='Osmotic pressure counts particles, not their size or charge.<br>That is why 150 mM NaCl is about isosmotic with plasma.', itens=['F55-1', 'Q0159'], lacuna=RPE_),
 au('rpe-pressao-76', 'Facing pure water across a water-only membrane, 150 mM <b>NaCl</b> stops gaining water when a hydrostatic pressure of about {{c1::7.6 atm}} balances its osmotic pressure', 'A-aula', A_, 'pressão osmótica de NaCl 150 mM', 19, "P3 Q1 (resposta 7,6 atm); Berne e Levy Fig. 1-9", extra='π = nCRT = 2 × 0.15 × 0.082 × 310, about 7.6 atm.<br>Osmosis stops when the opposing hydrostatic pressure matches it.', itens=['F55-1'], lacuna=RPE_),
 sh(1794507375566, 'azul', A_, 'plasma tem mais proteína que o interstício', 19, "nota NEBLI viva (Fisiologia 02): base da P3 Q6a e da pressão oncótica (q-0009)", itens=['Q0009']),
 ak('rpe-oncotica-puxa', 1555812417469, 'A-aula', A_, 'oncótica puxa líquido para o vaso', 19, "P2 gabarito Q8; q-0009", itens=['Q0009']),
 au('rpe-plasma-hiperosmotico', 'Counting its proteins, <b>plasma</b> has a {{c1::higher}} osmotic pressure than the interstitium, and that difference is the oncotic pressure', 'A-aula', A_, 'plasma × interstício', 19, "P3 Q6a; caderno P1 Q45", extra='Small solutes equilibrate across the capillary wall, while proteins stay in the plasma.', itens=['Q0009'], lacuna=RPE_),
 au('rpe-oncotica-constante', 'Along a <b>capillary</b> the oncotic pressure stays about {{c1::constant}}, while hydrostatic pressure falls from the arterial to the venous end', 'A-aula', A_, 'oncótica constante no capilar', 19, "P2 gabarito Q8; resumo de veterano P1", extra='Filtration wins at the arterial end and uptake at the venous end, where hydrostatic pressure drops below the oncotic pull.', itens=['Q0009'], lacuna=RPE_),
 au('rpe-secretor-absortivo', 'Epithelia that move solutes toward the lumen, such as salivary glands, are {{c1::secretory}}, while those that move them toward the interstitium, such as the gut, are absorptive', 'R-detalhe', A_, 'secretor × absortivo', 19, "resumo de veterano P3 p5", extra='The same parts, arranged the other way, do both jobs.', itens=['F55-3'], lacuna=RPE_),
]

CORRECOES = {"absorver": ["Intestinal <b>absorption</b> means moving a nutrient from the lumen into the {{c1::bloodstream}}, not just into the enterocyte", "The lumen is continuous with the outside, so a nutrient only counts as absorbed once it crosses the wall.<br>After digestion the gut takes up small molecules (amino acids, fatty acids, sugars), ions and water; fats leave through lymph."], "eficiencia": ["<b>Gut absorption</b>: a huge surface drained by nearby capillaries makes it {{c1::efficient}}, and a dedicated transport mechanism for each nutrient makes it {{c2::selective}}", "Structure gives speed, transporters give choice.<br>Fast alone would let toxins through, selective alone would be too slow."], "barreiras": ["<div data-nebli-organizacao=\"true\"><b>Barriers</b> an absorbed nutrient crosses:<br><br>- enterocyte membrane that carries the microvilli: {{c1::luminal membrane}}<br>- opposite enterocyte membrane, facing the lamina propria: {{c1::basolateral membrane}}<br>- wall of the capillary or lymphatic that carries it away: {{c1::endothelium}}</div>", "Circular folds, villi and microvilli build the surface, and the junctional complex seals the cells together.<br><br><img src=\"fi30-s7.png\" style=\"width:100%;max-width:700px;height:auto\">"], "eletroquimico": ["For <b>ions</b>, facilitated diffusion is driven by the {{c1::electrochemical}} gradient", "It sums the concentration gradient and the membrane potential.<br>A cation is pulled toward the negative side, even against its concentration."], "leaky-tight": ["<div data-nebli-organizacao=\"true\"><b>Leaky</b> and <b>tight</b> epithelium along the gut:<br><br>- loose junctions, easy paracellular flow, low voltage: {{c1::duodenum and jejunum}}<br>- sealed junctions, high gradients and high voltage: {{c1::ileum and colon}}</div>", "Leaky segments absorb fast through the paracellular route, while tight ones spend more energy and fine-tune the final composition.<br><br><img src=\"fi30-s19.png\" style=\"width:100%;max-width:700px;height:auto\">"], "agua-segue": ["<b>Water</b> crosses the intestinal epithelium only by osmosis, so it needs an osmotic gradient and {{c1::aquaporins}} in both the apical and basolateral membranes", "Water is never pumped: it follows the solute that the epithelium absorbs.<br>Oral rehydration works this way: Na+ and glucose enter through SGLT1 and water follows."], "aquaporina": ["An <b>aquaporin</b> moves water only by osmosis, in the direction the gradient sets, and spends no ATP, so it is a {{c1::channel}}", "It is not a carrier (nothing is bound and carried) and not a pump.<br>Flow direction comes from osmotic and hydrostatic pressure differences."], "ducto-coletor": ["In <b>collecting-duct</b> cells, the basolateral membrane always has aquaporins, and ADH makes the apical membrane permeable to water by {{c1::inserting vesicles}} that carry them", "Water enters apically only with ADH, then leaves through the basolateral aquaporins into the salty medulla.<br>Without ADH the vesicles are retrieved and the urine is dilute."], "epitelio-secretor": ["An epithelium that <b>secretes</b> isotonic NaCl takes Cl- in through a basolateral NKCC and lets it out through an apical {{c1::Cl- channel}}, while Na+ and water follow between the cells", "NKCC is the Na+-K+-2Cl- cotransporter, and the basolateral Na+/K+-ATPase keeps the Na+ gradient that drives it.<br>The Cl- leaving makes the lumen negative, which pulls Na+ through the junctions.<br>NKCC is a cotransporter, like the one in the figure.<br><br><img src=\"fi30-s11.png\" style=\"width:100%;max-width:700px;height:auto\">"], "tonicidade": ["Red cells keep their volume in 300 mM <b>sucrose</b>, which cannot cross the membrane, but swell in 300 mM <b>urea</b>, which can: sucrose is an {{c1::effective}} osmole and urea an {{c1::ineffective}} one", "Both solutions are isosmotic, but only sucrose is isotonic. Urea is hypotonic.<br>Tonicity counts only solutes that cannot cross the membrane."], "rvi": ["After shrinking in a <b>hypertonic</b> medium, a cell takes up solutes and recovers its volume, ending with an osmolarity {{c1::above}} the original 290 mOsm/L", "Solutes enter through Na+-K+-2Cl- and Na+-Cl- cotransport and the Cl-/HCO3- exchanger.<br>An animal cell cannot hold a pressure difference, so it ends in osmotic equilibrium with the medium."], "volume-regulacao": ["<div data-nebli-organizacao=\"true\"><b>Cell volume regulation</b>:<br><br>- shrunken cell, regulatory volume increase (RVI): {{c1::Na+-K+-2Cl-}} cotransport brings solutes in<br>- swollen cell, regulatory volume decrease (RVD), ions that leave: {{c1::K+ and Cl-}}</div>", "RVI also uses Na+-Cl- cotransport and the Cl-/HCO3- exchanger.<br>RVD uses K+-Cl- cotransport and K+ and Cl- channels; water follows the solutes in both."], "furosemida": ["<b>Furosemide</b> blocks the Na+-K+-2Cl- cotransporter, so <b>volume recovery</b> after hypertonic stress becomes {{c1::slower}}", "Recovery still happens: other entry routes and organic osmolytes keep working, only more slowly."]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True
FORMATACAO = {"absorver": {"extra": "The lumen is continuous with the outside, so a nutrient only counts as absorbed once it crosses the wall.<br>After digestion the gut takes up small molecules (amino acids, fatty acids, sugars), ions and water.<br>Fats leave through lymph."}, "agua-segue": {"extra": "Water is never pumped: it follows the solute that the epithelium absorbs.<br>Oral rehydration works this way: Na+ and glucose enter through the sodium-glucose linked transporter (SGLT1) and water follows."}, "ducto-coletor": {"text": "In <b>collecting-duct</b> cells, the basolateral membrane always has aquaporins, and antidiuretic hormone (ADH) makes the apical membrane permeable to water by {{c1::inserting vesicles}} that carry them"}, "secretor-absortivo": {"text": "In a <b>secretory</b> epithelium such as the salivary gland, the ion actively moved into the lumen is {{c1::Cl-}}, and Na+ and water follow"}}
for _c in CARDS:
    if _c['key'] in FORMATACAO:
        _c.update(FORMATACAO[_c['key']])
_central = [c['key'] for c in CARDS if c['kind'] == 'autoral' and c['cod'] in ('V-pilar', 'V-prova')]
ESCOPO_ = {"objetivo": "transporte epitelial e de água: absorção, vias, mecanismos, leaky × tight, osmose, aquaporinas, tonicidade, volume celular e pressão oncótica",
          "centrais": [["agua"] + _central],
          "exemplos": ["ors"],
          "outras_aulas": ["tipos de transporte (Fisiologia 07, associadas)", "compartimentos e osmolaridade (Fisiologia 02, associadas)", "absorção de nutrientes em detalhe (UC08 Fisiologia, associadas)"]}

for _c in CARDS:  # organizador: conjunto no mesmo índice (gate de indução, v8+)
    if _c.get('organizador'):
        _c['text'] = _re.sub(r'\{\{c\d+::', '{{c1::', _c['text'])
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
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = ESCOPO_
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
for _c in CARDS:
    if _c["key"] == "nkcc-secundario": _c["extra"] = "Carrier powered by Na<sup>+</sup> moving down its electrochemical gradient, using no ATP itself"
REESCRITA_MOTIVOS.setdefault("nkcc-secundario", {})["Extra"] = "erro corrigido: o cotransportador não é bomba, é carregador movido pelo gradiente de Na+ (auditoria pós-entrega A25)"
