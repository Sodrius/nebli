# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"sh-1794621315136": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621314271": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621313826": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621313499": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621313245": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794547286957": {"Extra": "nota NEBLI viva", "Text": "nota NEBLI viva"}, "sh-1794577993092": {"Extra": "nota NEBLI viva", "Text": "nota NEBLI viva"}, "sh-1794591714208": {"Extra": "nota NEBLI viva", "Text": "nota NEBLI viva"}, "sh-1794591713709": {"Extra": "nota NEBLI viva", "Text": "nota NEBLI viva"}, "sh-1794547288157": {"Extra": "nota NEBLI viva", "Text": "nota NEBLI viva"}, "sh-1794577999438": {"Extra": "nota NEBLI viva", "Text": "nota NEBLI viva"}, "sh-1794621309437": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794562115924": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647354671": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647354421": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647353546": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647350421": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647351446": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647351321": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794547286257": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq27-20261113a"
SHORT = "bq27c"
LESSON = "2026-uc01-bioquimica-27-introducao-metabolismo"
DECK = "NEBLI::UC01::P2::Bioquímica::27 Introdução ao metabolismo"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 + FEEDBACKS até F-20261113-CLAUDE-09, 13/11/2026"
MEDIA = {f"bq27-s{n}.png": f"img/bq27-s{n}.png" for n in (3, 4, 28, 36, 39, 44, 51, 57, 59, 61, 64, 75, 76)}
IMG = lambda n: f'<img src="bq27-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (13/11/2026): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = [(1554147575293, 'MCAT ΔU = Q − W contradiz a convenção da lâmina 13 (ΔU = q + w); card autoral da lâmina no lugar'), ]  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
A_ = "A-bq27"
LAC_ = ("busquei em AnKing, AnKing-MCAT e acervos externos (palavra: Gibbs, free energy, exergonic, endergonic, enthalpy, entropy, spontaneous, first/second law, exothermic, coupled reaction, ATP hydrolysis, phosphoanhydride, high-energy, phosphocreatine, phosphoenolpyruvate, thioester, acetyl-CoA, redox, reduction potential, NAD+, FAD, hydride, catabolism, anabolism, equilibrium constant, activation energy, open/closed/isolated system, Mg, kinase, Faraday, Nernst; significado: 16 consultas; seções First Aid Metabolism 01-06, Bootcamp Energy Production); nenhum card cobra a relação deste item como a aula pede")

CARDS = [
 au('combustao-lenta', '<b>Respiration</b> is a slow combustion of carbon and hydrogen: oxidizing nutrients to {{c1::CO2 and H2O}} releases the energy cells use', 'A-aula', A_, 'respiração = combustão lenta', 1, "lâmina 1 (Lavoisier); lista IQUSP (obtém-se energia oxidando alimentos)",
    extra='Unlike a flame, the cell releases it in many small enzymatic steps and captures part of it as ATP.', itens=['L1', 'F4-4'], lacuna=LAC_),
 au('mapa', 'The metabolic map is a network of thousands of reactions organized into <b>pathways</b>, defined sequences of {{c1::enzymatic}} reactions that work in a coordinated way', 'R-detalhe', A_, 'vias metabólicas', 2, "lâmina 2; Marzzoco cap. 8",
    extra='Metabolism obtains, stores and uses energy, and turns precursors into the organism\'s own compounds.', itens=['L2'], lacuna=LAC_),
 au('catab-anab', ORG('<b>Metabolism</b> has two faces:<br><br>- breaks nutrients down to CO2, H2O and NH3, making ATP and NADH: {{c1::catabolism}}<br>- builds macromolecules from precursors, spending ATP and NADPH: {{c1::anabolism}}') + '<br>' + IMG(3), 'V-pilar', A_, 'catabolismo × anabolismo', 3, "lâminas 3 e 93; resumo P2 completo",
    extra='ATP, NADH, NADPH and FADH2 are the shared currency that links the two.', itens=['L3', 'L93', 'F45-1'], organizador=True, lacuna=LAC_),
 au('convergencia', '<b>Catabolic pathways</b> of carbohydrates, fats and proteins converge on a few intermediates, mainly {{c1::acetyl-CoA}}, while anabolic pathways diverge from them', 'V-pilar', A_, 'convergência para acetil-CoA', 4, "lâmina 4; lista IQUSP (Mapa II); resumo P2 completo",
    extra='Depending on a few central metabolites simplifies regulation and lets one fuel replace another.<br><br>' + IMG(4), itens=['L4', 'F4-7', 'F45-3'], lacuna=LAC_),
 ak('ak-acetilcoa-fontes', 1556906750109, 'A-aula', A_, 'acetil-CoA de três fontes', 4, "lâmina 4; Mapa II", origin='AnKing-MCAT', itens=['L4', 'F4-7']),
 au('estrategias', 'Pathways begin with a highly {{c1::exergonic}}, irreversible step, which gives them direction and a single point of <b>regulation</b>', 'A-aula', A_, 'passo inicial irreversível', 4, "resumo P2 completo (estratégias gerais)",
    extra='Separate irreversible steps let synthesis and breakdown be controlled independently; compartments avoid futile cycles.', itens=['F45-3'], lacuna=LAC_),
 au('tipos-reacao', ORG('<b>Metabolic reaction types</b>:<br><br>- moves a phosphoryl or glycosyl group: {{c1::group transfer}}<br>- electrons pass from one compound to another: {{c1::oxidation-reduction}}<br>- forms a C=C by removing water or ammonia: {{c1::elimination}}<br>- rearranges a molecule into its isomer: {{c1::isomerization}}'), 'A-aula', A_, 'tipos de reação', 4, "resumo P2 completo",
    extra='Rearrangement, breaking and remaking C-C bonds, is the fifth type.', itens=['F45-2'], organizador=True, lacuna=LAC_),
 au('aberto-longe-equilibrio', 'A living organism is an <b>open system</b> kept in a steady state by a constant supply of energy; reaching {{c1::equilibrium}} with its surroundings means death', 'V-pilar', A_, 'vida longe do equilíbrio', 8, "resumo P2 completo; Marzzoco cap. 8",
    extra='Its steady state is like a reservoir whose inflow equals its outflow.', itens=['F45-1', 'BL4', 'L5'], lacuna=LAC_),
 au('fototrofo', 'Organisms that oxidize compounds for energy are <b>chemotrophs</b>, unlike {{c1::phototrophs}}, which use light; humans oxidize carbohydrates, lipids and proteins', 'R-detalhe', A_, 'quimiotrófico × fototrófico', 5, "resumo P2",
    extra='Animals oxidize organic compounds (chemoorganotrophs).', itens=['F44-2'], lacuna=LAC_),
 au('sistemas', ORG('<b>Thermodynamic systems</b>:<br><br>- exchange matter and energy, e.g. an uncapped tube: {{c1::open}}<br>- exchange only energy, e.g. a stoppered tube: {{c1::closed}}<br>- exchange nothing, e.g. a thermos: {{c1::isolated}}'), 'A-aula', A_, 'aberto, fechado, isolado', 8, "lâminas 7 e 8",
    extra='The system is what we study; the surroundings are everything else, where the exchanged energy is measured.', itens=['L7', 'L8'], organizador=True, lacuna=LAC_),
 au('energia-trabalho', 'In thermodynamics, <b>energy</b> is the capacity to do {{c1::work}}, that is, to move something against a force (lifting a weight)', 'A-aula', A_, 'energia = capacidade de trabalho', 9, "lâminas 9-11",
    extra='Work = force × distance, measured in joules; an expanding gas or a battery driving a motor can lift a weight.', itens=['L9', 'L10', 'L11'], lacuna=LAC_),
 au('energia-interna', 'The total capacity of a <b>system</b> to do work is its {{c1::internal energy}} (U), the kinetic plus potential energy of its molecules', 'A-aula', A_, 'energia interna', 12, "lâminas 12, 14 e 15",
    extra='A compressed spring, a charged battery or steam have more internal energy than after they release it.', itens=['L12', 'L14', 'L15'], lacuna=LAC_),
 au('calor', '<b>Heat</b> is energy transferred because of a difference in {{c1::temperature}}', 'A-aula', A_, 'calor', 16, "lâminas 16 e 17",
    extra='A process that releases heat is exothermic; one that absorbs heat is endothermic; a calorimeter measures it.', itens=['L16', 'L17'], lacuna=LAC_),
 au('primeira-lei', 'The <b>first law of thermodynamics</b>: in any change, energy is neither created nor destroyed, only {{c1::transformed}}, so the energy of the universe is constant', 'V-pilar', A_, '1ª lei', 19, "lâminas 6 e 19; resumo P2 completo",
    extra='It says nothing about whether a reaction will happen; only that energy balances if it does.', itens=['L6', 'L19', 'L18'], lacuna=LAC_),
 ak('ak-entalpia', 1554179698661, 'A-aula', A_, 'entalpia = energia das ligações', 21, "lâminas 20 e 21", origin='AnKing-MCAT', itens=['L20', 'L21']),
 au('entalpia-nao-define', 'The <b>enthalpy change</b> (ΔH), the heat exchanged at constant pressure, does not by itself decide whether a reaction is {{c1::spontaneous}}', 'A-aula', A_, 'ΔH não define espontaneidade', 21, "lâmina 21; q-0150",
    extra='ΔH < 0 is exothermic, ΔH > 0 endothermic; some endothermic processes still happen on their own because entropy rises.', itens=['L21', 'L17'], lacuna=LAC_),
 au('segunda-lei', 'The <b>second law of thermodynamics</b>: in every spontaneous process the {{c1::entropy}} of the universe increases', 'V-pilar', A_, '2ª lei', 23, "lâminas 6, 23 e 27",
    extra='Entropy (S) measures disorder.', itens=['L6', 'L23', 'L27'], lacuna=LAC_),
 ak('ak-entropia', 1554162107585, 'A-aula', A_, 'entropia', 27, "lâmina 27", origin='AnKing-MCAT', itens=['L27']),
 au('vida-segunda-lei', 'An ordered living organism does not violate the <b>second law</b>, because it creates local order only by increasing the disorder of its {{c1::surroundings}}', 'V-pilar', A_, 'vida e 2ª lei', 23, "lista IQUSP; resumo P2 completo",
    extra='It takes in ordered nutrients and releases CO2, H2O and heat.', itens=['F4-2', 'F45-1'], lacuna=LAC_),
 au('espontaneo', 'A <b>spontaneous</b> change tends to happen without external influence, but it need not be {{c1::fast}}', 'V-pilar', A_, 'espontâneo ≠ rápido', 24, "lâminas 24-26",
    extra='A hot metal block cooling is spontaneous.', itens=['L24', 'L25'], lacuna=LAC_),
 au('glicose-lenta', '<b>Glucose oxidation</b> by O2 is spontaneous yet practically does not occur in a test tube, because spontaneity depends on free energy, not on {{c1::rate}}', 'V-pilar', A_, 'glicose: espontânea e lenta', 26, "lâmina 26; q-0338",
    extra='Rate depends on the activation energy, which enzymes lower in cells.', itens=['L26', 'Q0338'], lacuna=LAC_),
 au('entropia-glicose', '<b>Glucose oxidation</b> (glucose + 6 O2 → 6 CO2 + 6 H2O) turns 7 molecules, one of them a solid, into 12 molecules of gas and liquid, so {{c1::entropy}} increases (ΔS > 0)', 'A-aula', A_, 'ΔS > 0 na oxidação da glicose', 28, "lâmina 28",
    extra='More molecules and freer states mean more disorder.<br><br>' + IMG(28), itens=['L28'], lacuna=LAC_),
 ak('ak-gibbs-eq', 1554149282610, 'V-pilar', A_, 'ΔG = ΔH − TΔS', 30, "lâminas 29, 30 e 32; lista IQUSP", origin='AnKing-MCAT', itens=['L29', 'L30', 'L32']),
 ak('ak-gibbs-combina', 1554178963737, 'A-aula', A_, 'G combina H e S', 29, "lâmina 29", origin='AnKing-MCAT', itens=['L29']),
 au('temperatura-kelvin', 'In the <b>Gibbs equation</b> (ΔG = ΔH − TΔS), temperature must be {{c1::absolute}}, because it measures the thermal energy that drives disorder', 'R-detalhe', A_, 'T absoluta', 29, "lâmina 29",
    extra='T in kelvin = °C + 273.', itens=['L29'], lacuna=LAC_),
 ak('ak-dg-menor', 1554206974108, 'V-pilar', A_, 'ΔG < 0 espontâneo', 30, "lâmina 30", origin='AnKing-MCAT', itens=['L30']),
 ak('ak-dg-igual', 1554207000179, 'A-aula', A_, 'ΔG = 0 equilíbrio', 30, "lâmina 30", origin='AnKing-MCAT', itens=['L30']),
 ak('ak-dg-maior', 1554207011457, 'A-aula', A_, 'ΔG > 0 não espontâneo', 30, "lâmina 30", origin='AnKing-MCAT', itens=['L30']),
 sh(1794621313826, 'azul', A_, 'ΔG > 0 precisa de energia', 30, 'nota NEBLI viva de outra aula', itens=['L30']),
 sh(1794621313245, 'azul', A_, 'exergônica libera', 32, 'nota NEBLI viva de outra aula', itens=['L32']),
 sh(1794621313499, 'azul', A_, 'endergônica requer', 32, 'nota NEBLI viva de outra aula', itens=['L32']),
 au('exemplos-sinal', ORG('<b>Sign of ΔG°\'</b>:<br><br>- ATP + H2O → ADP + Pi: {{c1::negative}}<br>- amino acids → protein + H2O: {{c1::positive}}<br>- protein + H2O → amino acids: {{c1::negative}}'), 'A-aula', A_, 'sinais de ΔG', 32, "lâmina 32; lista IQUSP (q. 8)",
    extra='Hydrolysis of a protein in the gut is favorable; its synthesis needs ATP.', itens=['L32', 'F4-5'], organizador=True, lacuna=LAC_),
 au('sinais-dh-ds', ORG('<b>ΔG = ΔH − TΔS</b>, spontaneous at:<br><br>- ΔH < 0 and ΔS > 0: {{c1::all}} temperatures<br>- ΔH > 0 and ΔS < 0: {{c1::no}} temperature<br>- ΔH < 0 and ΔS < 0: only {{c1::low}} temperature<br>- ΔH > 0 and ΔS > 0: only {{c1::high}} temperature'), 'V-pilar', A_, 'sinais de ΔH e ΔS', 30, "q-0150 (P1 2024)",
    extra='With ΔH < 0 and ΔS > 0 both terms make ΔG negative, so temperature cannot reverse it.', itens=['Q0150', 'F15-1', 'F48-1', 'L30'], organizador=True, lacuna=LAC_),
 ak('ak-hs-1', 1554179533561, 'A-aula', A_, 'ΔH<0, ΔS>0', 30, "q-0150", origin='AnKing-MCAT', itens=['Q0150']),
 ak('ak-hs-2', 1554179495880, 'A-aula', A_, 'ΔH>0, ΔS<0', 30, "q-0150", origin='AnKing-MCAT', itens=['Q0150']),
 ak('ak-hs-3', 1554179572907, 'A-aula', A_, 'ΔH<0, ΔS<0', 30, "q-0150", origin='AnKing-MCAT', itens=['Q0150']),
 ak('ak-hs-4', 1554179164493, 'A-aula', A_, 'ΔH>0, ΔS>0', 30, "q-0150", origin='AnKing-MCAT', itens=['Q0150']),
 au('energia-util', '<b>ΔG</b> is the energy available to do useful {{c1::work}}, which is why some reactions only occur coupled to others', 'A-aula', A_, 'ΔG = trabalho útil', 31, "lâmina 31",
    extra='Cells work at constant temperature and pressure, exactly the conditions where ΔG is the criterion.', itens=['L31'], lacuna=LAC_),
 au('celula-nao-usa-calor', '<b>Cells</b> cannot use heat as a source of work because they are at constant {{c1::temperature}}; heat only does work flowing to a colder region', 'A-aula', A_, 'célula não usa calor', 34, "lâminas 34 e 38",
    extra='The energy the cell uses is the Gibbs free energy.', itens=['L34', 'L38'], lacuna=LAC_),
 ak('ak-dg-q', 1554206949122, 'V-pilar', A_, 'ΔG = ΔG° + RT ln Q', 33, "lâminas 33-35; q-0154", origin='AnKing-MCAT', itens=['L33', 'L35', 'Q0154']),
 au('dg-padrao-real', '<b>ΔG°\'</b> uses 1 M of every reactant and product at pH 7, while the ΔG that decides the direction in the cell uses the actual {{c1::concentrations}}', 'V-pilar', A_, 'ΔG°\' × ΔG', 35, "lâminas 33-35; q-0154 (c)",
    extra='With all concentrations at 1 M, ln Q = 0 and ΔG = ΔG°\'.', itens=['L35', 'L33', 'Q0154', 'F46-1', 'F48-1'], lacuna=LAC_),
 ak('ak-dg-k', 1554206631612, 'V-pilar', A_, 'ΔG° = −RT ln K', 33, "q-0154; q-0142", origin='AnKing-MCAT', itens=['Q0154', 'Q0142']),
 au('equilibrio-dinamico', 'At <b>chemical equilibrium</b> both reactions keep going at equal {{c1::rates}}, and the concentrations on the two sides need not be equal', 'A-aula', A_, 'equilíbrio dinâmico', 33, "lista IQUSP (espontaneidade, q. 1)",
    extra='The reverse reaction does not wait for the forward one to finish.', itens=['F4-1'], lacuna=LAC_),
 au('k-calculo', 'For <b>fructose 6-phosphate</b> ⇌ glucose 6-phosphate with an equilibrium constant of 0.97, ΔG°\' = −RT ln 0.97 is slightly {{c1::positive}}, so under standard conditions the reaction runs slightly backward', 'V-prova', A_, 'K < 1 → ΔG°\' > 0', 33, "q-0154 (a), P2 2024",
    extra='K ≈ 1 means ΔG°\' ≈ 0 (about +0.1 kJ/mol).', itens=['Q0154', 'F46-1'], lacuna=LAC_),
 au('q-calculo', 'In a <b>cell</b> with 1.5 mM fructose 6-phosphate and 0.5 mM glucose 6-phosphate, the reaction quotient (0.33) is below the equilibrium constant (0.97), so ΔG is {{c1::negative}} and the reaction runs toward glucose 6-phosphate', 'V-prova', A_, 'Q < K → ΔG < 0', 33, "q-0154 (b), P2 2024",
    extra='ΔG = ΔG°\' + RT ln Q ≈ +0.1 + 2.6 × ln 0.33 ≈ −2.8 kJ/mol.<br>The bank\'s answer inverts Q ([F6P]/[G6P]); Q is products over reactants.', itens=['Q0154', 'F46-1'], lacuna=LAC_),
 au('enzima-nao-muda-dg', 'An <b>enzyme</b> lowers the energy of the transition state and raises the rate constant, but does not change ΔG, the equilibrium constant or {{c1::reversibility}}', 'V-pilar', A_, 'enzima e termodinâmica', 26, "q-0338 (P2)",
    extra='It speeds the forward and reverse reactions equally, so equilibrium is reached faster at the same point.', itens=['Q0338', 'L26', 'F48-1'], lacuna=LAC_),
 ak('ak-estado', 1554160043835, 'R-detalhe', A_, 'função de estado', 26, "lâmina 26 (estado inicial e final)", origin='AnKing-MCAT', itens=['L26']),
 au('acoplamento', 'In <b>coupling</b>, glucose + Pi → glucose 6-phosphate has ΔG°\' > 0, but glucose + ATP → glucose 6-phosphate + ADP is {{c1::negative}}, because ATP takes part in a different, favorable reaction', 'V-pilar', A_, 'acoplamento com ATP', 36, "lâminas 36 e 40; Marzzoco cap. 8; lista IQUSP",
    extra='ATP does not "donate" energy: its hydrolysis alone would only release heat.<br><br>' + IMG(36), itens=['L36', 'L40', 'BL1', 'F4-3', 'F44-1'], lacuna=LAC_),
 au('aditivo', 'Standard free-energy changes of sequential reactions are {{c1::additive}}, so a favorable <b>step</b> can pull an unfavorable one through a common intermediate', 'V-pilar', A_, 'ΔG aditivos', 37, "lâmina 37",
    extra='ΔG°\'(A→C) = ΔG°\'1 + ΔG°\'2.', itens=['L37', 'L40', 'L38'], lacuna=LAC_),
 au('sintese-atp', '<b>Syntheses</b> and transport against a gradient have ΔG°\' > 0 and happen only through steps involving {{c1::ATP}}, such as phosphorylating a reactant', 'A-aula', A_, 'ΔG>0 com ATP', 36, "lista IQUSP (q. 5, 7, 9); Marzzoco cap. 8",
    extra='A cell without ATP cannot synthesize, pump or contract, so it is not viable.', itens=['F4-3', 'F4-6', 'BL1'], lacuna=LAC_),
 au('mg-atp', 'Kinases use <b>Mg-ATP</b>: the Mg2+ shields the negative charges of the phosphates, leaving the terminal phosphate open to attack by the {{c1::C6 hydroxyl}} of glucose', 'A-aula', A_, 'Mg2+ nas quinases', 39, "lâminas 39 e 55",
    extra='The true substrate of kinases is MgATP2−.<br><br>' + IMG(39), itens=['L39', 'L55'], lacuna=LAC_),
 au('ciclo-atp', '<b>ATP</b> links the two halves of metabolism: {{c1::catabolism}} regenerates it from ADP + Pi, and biosynthesis, contraction, active transport and thermogenesis spend it', 'V-pilar', A_, 'ciclo ATP-ADP', 41, "lâminas 41 e 54",
    extra='ATP is the charged battery, ADP + Pi the dead one.', itens=['L41', 'L54'], lacuna=LAC_),
 ak('ak-motor', 1554126079011, 'A-aula', A_, 'ATP para trabalho mecânico', 41, "lâmina 41", origin='AnKing-MCAT', itens=['L41']),
 au('atp-estrutura', '<b>ATP</b> has adenine, ribose and three phosphates; the α phosphate is joined by an {{c1::ester}} bond and the β and γ phosphates by phosphoanhydride bonds', 'V-pilar', A_, 'estrutura do ATP', 44, "lâminas 43-45 e 51",
    extra='An anhydride forms from two acids with loss of water; ADP lacks γ, AMP has only α.<br><br>' + IMG(44), itens=['L44', 'L43', 'L45', 'L51', 'L50'], lacuna=LAC_),
 au('anidrido-alta', 'Hydrolysis of the two <b>phosphoanhydride</b> bonds of ATP releases much more free energy than hydrolysis of the {{c1::phosphate ester}} bond', 'A-aula', A_, 'anidrido alta, éster baixa', 51, "lâminas 51-53 e 63",
    extra='ATP → ADP + Pi and ADP → AMP + Pi release about −30 kJ/mol each; AMP → adenosine + Pi only −14 kJ/mol.<br><br>' + IMG(51), itens=['L51', 'L52', 'L53', 'L63'], lacuna=LAC_),
 ak('ak-atp-30', 1560086492891, 'A-aula', A_, 'ATP: −30 kJ/mol', 52, "lâmina 52", origin='AnKing-MCAT', itens=['L52']),
 au('atp-por-que', ORG('<b>ATP hydrolysis</b> is strongly exergonic because:<br><br>- negative charges are separated, less {{c1::repulsion}}<br>- free phosphate is stabilized by {{c1::resonance}}<br>- ADP ionizes, releasing H+<br>- products are more {{c1::solvated}} than ATP'), 'V-pilar', A_, 'base química da hidrólise do ATP', 47, "lâminas 42, 47-49",
    extra='All four make the products more stable than ATP + water.', itens=['L47', 'L48', 'L42', 'L49'], organizador=True, lacuna=LAC_),
 au('atp-estavel', 'Despite its very negative ΔG of hydrolysis, <b>ATP</b> is kinetically {{c1::stable}} in the cell: a high activation energy means it is hydrolyzed only by enzymes', 'V-pilar', A_, 'ATP estável cineticamente', 57, "lâmina 57; Marzzoco cap. 8",
    extra='That is why only controlled ATPases spend it.<br><br>' + IMG(57), itens=['L57'], lacuna=LAC_),
 au('atp-outras', 'Besides making reactions possible, <b>ATP</b> modulates enzymes, binding {{c1::allosteric}} sites or donating phosphate to them through protein kinases', 'R-detalhe', A_, 'outras funções do ATP', 41, "Marzzoco cap. 8",
    extra='Released from cells, ATP also acts on purinergic receptors as a neurotransmitter.', itens=['BL2'], lacuna=LAC_),
 au('ricos-energia', ORG('Standard free energy of <b>hydrolysis</b>, highest first:<br><br>- {{c1::phosphoenolpyruvate}} (−62 kJ/mol)<br>- 1,3-bisphosphoglycerate (−49)<br>- {{c1::phosphocreatine}} (−43)<br>- ATP to ADP (−30)<br>- {{c1::glucose 6-phosphate}} (−14)'), 'A-aula', A_, 'escala de energia de hidrólise', 63, "lâminas 56, 58, 63, 64 e 77",
    extra='Phosphorylated compounds and thioesters such as acetyl-CoA (−31) also release much energy.<br><br>' + IMG(64), itens=['L63', 'L64', 'L77', 'L56', 'L58'], organizador=True, lacuna=LAC_),
 au('atp-meio', '<b>ATP</b> sits in the middle of the phosphate-transfer scale, so it can {{c1::receive}} phosphate from high-energy compounds such as PEP and give it to low-energy ones such as glucose', 'V-pilar', A_, 'ATP no meio da escala', 64, "lâmina 64",
    extra='This makes ATP a carrier between energy-yielding and energy-using reactions.', itens=['L64'], lacuna=LAC_),
 au('pep', 'Hydrolysis of <b>phosphoenolpyruvate</b> is the most exergonic of the series because the enol pyruvate released converts spontaneously into the more stable {{c1::keto}} form', 'A-aula', A_, 'PEP e tautomerização', 59, "lâmina 59",
    extra='ΔG°\' = −61.9 kJ/mol.<br><br>' + IMG(59), itens=['L59'], lacuna=LAC_),
 au('bpg', '<b>1,3-Bisphosphoglycerate</b> carries an acyl phosphate, an {{c1::anhydride}} bond, whose hydrolysis gives a carboxylate stabilized by ionization and resonance', 'A-aula', A_, '1,3-BPG', 60, "lâmina 60",
    extra='ΔG°\' = −49.3 kJ/mol; glycolysis uses it to make ATP.', itens=['L60'], lacuna=LAC_),
 au('fosfocreatina', '<b>Phosphocreatine</b> is the energy reserve of skeletal muscle: at rest ATP phosphorylates creatine, and in effort the phosphate returns to {{c1::ADP}}', 'V-pilar', A_, 'fosfocreatina', 61, "lâminas 61 e 65",
    extra='ΔG°\' of hydrolysis −43 kJ/mol; creatine is stabilized by resonance.<br><br>' + IMG(61), itens=['L61', 'L65'], lacuna=LAC_),
 ak('ak-creatina-mcat', 1559598260789, 'A-aula', A_, 'creatina-fosfato → ATP', 61, "lâmina 61", origin='AnKing-MCAT', itens=['L61']),
 ak('ak-tioester', 1556906266938, 'A-aula', A_, 'acetil-CoA tioéster', 62, "lâmina 62", origin='AnKing-MCAT', itens=['L62']),
 sh(1791647351446, 'azul', A_, 'ATP: 2 s', 65, "nota NEBLI viva (AnKing): lâmina 65", itens=['L65']),
 sh(1791647351321, 'azul', A_, 'fosfocreatina: 2-7 s', 65, "nota NEBLI viva (AnKing): lâmina 65", itens=['L65']),
 ak('ak-anaerobico', 1476502696604, 'A-aula', A_, '1º minuto anaeróbio', 66, "lâminas 66 e 67", itens=['L66', 'L67']),
 ak('ak-aerobico', 1476502701177, 'A-aula', A_, 'minutos: aeróbio', 68, "lâmina 68", itens=['L68']),
 ak('ak-glicolise-anaerobica', 1474154340790, 'A-aula', A_, 'só glicólise sem O2', 66, "lâmina 66", itens=['L66']),
 au('musculo-fontes', ORG('<b>Muscle ATP source</b> by length of maximal effort:<br><br>- seconds (jump, 100 m): ATP and {{c1::phosphocreatine}}<br>- 1-2 minutes (200-400 m): glycogen to {{c1::lactate}}<br>- beyond ~3 minutes (marathon): {{c1::aerobic oxidation}}'), 'A-aula', A_, 'fontes de energia muscular', 65, "lâminas 65-68; lista IQUSP (seção C)",
    extra='Glycogen breakdown starts anaerobic because O2 supply rises slowly; later fatty acids gain weight.', itens=['L65', 'L66', 'L67', 'L68', 'F4-8'], organizador=True, lacuna=LAC_),
 au('carboidrato-anaerobio', '<b>Carbohydrates</b> are the only fuel that can be oxidized {{c1::anaerobically}}, which is why intense effort depends on muscle glycogen', 'A-aula', A_, 'carboidrato anaeróbio', 66, "lâmina 66",
    extra='At maximal effort ATP use rises about 120-fold while O2 use rises only about 25-fold.', itens=['L66'], lacuna=LAC_),
 ak('ak-redox', 1555641405070, 'V-pilar', A_, 'redox', 69, "lâminas 69 e 78", origin='AnKing-MCAT', itens=['L69', 'L78']),
 ak('ak-oxidado', 1555642401571, 'A-aula', A_, 'oxidado perde elétrons', 69, "lâminas 69 e 70", origin='AnKing-MCAT', itens=['L69', 'L70', 'L79']),
 ak('ak-reduzido', 1555643039425, 'A-aula', A_, 'reduzido ganha elétrons', 69, "lâminas 69 e 70", origin='AnKing-MCAT', itens=['L69', 'L70', 'L79']),
 ak('ak-oxidante', 1555642438666, 'A-aula', A_, 'agente oxidante', 70, "lâmina 70", origin='AnKing-MCAT', itens=['L70']),
 ak('ak-redutor', 1555643249303, 'A-aula', A_, 'agente redutor', 70, "lâmina 70", origin='AnKing-MCAT', itens=['L70']),
 ak('ak-pot-reducao', 1560017477498, 'A-aula', A_, 'potencial de redução', 69, "lâmina 69", origin='AnKing-MCAT', itens=['L69']),
 ak('ak-pot-padrao', 1560017835444, 'A-aula', A_, 'potencial padrão', 80, "lâmina 80", origin='AnKing-MCAT', itens=['L80']),
 ak('ak-dg-nfe', 1560029331994, 'V-pilar', A_, 'ΔG° = −nFE°', 71, "lâminas 71 e 83", origin='AnKing-MCAT', itens=['L71', 'L83']),
 au('nernst', 'The standard <b>reduction potential</b> is measured with oxidized and reduced forms at 1 M and pH 7; at other concentrations the actual potential depends on their {{c1::ratio}} (Nernst equation)', 'R-detalhe', A_, 'Nernst', 80, "lâmina 80",
    extra='E = E°\' + (2.3RT/nF) log [oxidized]/[reduced].', itens=['L80'], lacuna=LAC_),
 au('celula-eletroquimica', 'Like a <b>battery</b>, an electrochemical cell produces a current of {{c1::electrons}} from a spontaneous redox reaction, so electron flow can do biological work', 'R-detalhe', A_, 'fluxo de elétrons = trabalho', 84, "lâmina 84",
    extra='Fe2+ + Cu2+ → Fe3+ + Cu+ is the slide\'s simple example.', itens=['L84', 'L70', 'L79'], lacuna=LAC_),
 au('aceptores', '<b>Electrons</b> removed in metabolism are collected by universal acceptors: NAD+ (or NADP+) and {{c1::FAD}} (or FMN)', 'V-pilar', A_, 'aceptores universais', 85, "lâmina 85; lista IQUSP",
    extra='Reduced, they carry the electrons to the respiratory chain or to biosynthesis.', itens=['L85', 'F4-4'], lacuna=LAC_),
 ak('ak-carregadores', 1476660888646, 'A-aula', A_, 'NADH, NADPH, FADH2 carregam elétrons', 85, "lâmina 85", itens=['L85']),
 ak('ak-nad-catab', 1476660867190, 'A-aula', A_, 'NAD+ catabolismo', 85, "lâminas 3 e 85", itens=['L85', 'L3']),
 ak('ak-nadph-anab', 1476660873231, 'A-aula', A_, 'NADPH anabolismo', 85, "lâminas 3 e 85", itens=['L85', 'L3']),
 au('nad-hidreto', '<b>NAD+</b> accepts a {{c1::hydride ion}}, a proton with two electrons, on its nicotinamide ring, and the second proton removed from the substrate goes to the water', 'V-pilar', A_, 'NAD+ recebe hidreto', 75, "lâminas 75, 82 e 86",
    extra='NADP+ differs only by an extra phosphate on the adenosine ribose.<br><br>' + IMG(75), itens=['L75', 'L82', 'L86'], lacuna=LAC_),
 au('fad', '<b>FAD</b> and FMN accept two electrons as two hydrogen {{c1::atoms}} on the isoalloxazine ring, and can take them one at a time through a semiquinone', 'A-aula', A_, 'FAD recebe 2 H', 76, "lâminas 76 e 87",
    extra='FMN is FAD without the AMP part.<br><br>' + IMG(76), itens=['L76', 'L87'], lacuna=LAC_),
 sh(1794621309437, 'azul', A_, 'niacina no NAD', 82, 'nota NEBLI viva de outra aula', itens=['L82']),
 au('formas-eletrons', ORG('<b>Redox transfers</b> by form:<br><br>- Fe2+ to Cu2+: as single {{c1::electrons}}<br>- AH2 → A: as hydrogen {{c1::atoms}}<br>- NAD+ → NADH: as a {{c1::hydride ion}}<br>- R-CH3 + ½ O2: directly to oxygen'), 'A-aula', A_, 'formas de transferir elétrons', 88, "lâmina 88",
    extra='In each, the donor is oxidized and the acceptor reduced.', itens=['L88'], organizador=True, lacuna=LAC_),
 sh(1794547286257, 'azul', A_, 'O2 aceptor final', 89, "nota NEBLI viva: lâmina 89", itens=['L89']),
 au('complexos', 'The electron carriers of the inner <b>mitochondrial membrane</b> form four complexes, plus two mobile carriers outside them: coenzyme Q and {{c1::cytochrome c}}', 'R-detalhe', A_, 'quatro complexos', 92, "lâmina 92",
    extra='Their organization in the membrane makes electron transfer efficient.', itens=['L92'], lacuna=LAC_),
 au('mapa-dieta', '<b>Mammals</b> cannot make glucose from fatty acids because the two carbons of acetyl-CoA leave as {{c1::2 CO2}} in the Krebs cycle, with no net oxaloacetate', 'A-aula', A_, 'ácido graxo não vira glicose', 4, "lista IQUSP (Mapa II); Marzzoco cap. 8; P2 turma 93 e P3 (dietas)",
    extra='Protein can give glucose and fatty acids; glucose cannot give protein, since it lacks routes to several amino acids.', itens=['BL3', 'F4-7', 'F44-3', 'F46-2', 'F60-1'], lacuna=LAC_),
 au('dieta-proteina', 'Fed a single macronutrient, an <b>animal</b> survives only on {{c1::protein}}, the one that can give rise to the other two', 'A-aula', A_, 'só proteína basta', 4, "P2 turma 93 e P3 (dietas); Marzzoco cap. 8",
    extra='Organisms store carbohydrate and fat, but not protein.', itens=['F46-2', 'F60-1', 'F44-3'], lacuna=LAC_),
 au('rev27-01', '<b>Catabolic pathways</b> converge and anabolic pathways diverge, while a pathway whose last product regenerates its first reactant, like the Krebs cycle, is {{c1::cyclic}}', 'A-aula', A_, 'rev27-01', 4, 'revisor: L4', extra='Slide 4 shows the three shapes: converging, diverging and cyclic.', itens=['L4'], lacuna=LAC_),
 au('rev27-02', 'In thermodynamics, the region being studied is the {{c1::system}}, and everything else, where the exchanged energy is measured, is the {{c2::surroundings}}', 'A-aula', A_, 'rev27-02', 7, 'revisor: L7', extra='A test tube is the system and the water bath around it is the surroundings.', itens=['L7'], lacuna=LAC_),
 au('rev27-03', '<b>Internal energy</b> changes as ΔU = q + w, where q is the heat entering the system and w is the work done {{c1::on}} the system', 'A-aula', A_, 'rev27-03', 13, 'revisor: L13', extra='Energy leaving the system takes a negative sign: −q as heat, −w as work.', itens=['L13'], lacuna=LAC_),
 au('rev27-04', ORG('<b>Heat exchange</b> in a process:<br><br>- releases heat to the surroundings, ΔH < 0: {{c1::exothermic}}<br>- absorbs heat from the surroundings, ΔH > 0: {{c1::endothermic}}'), 'A-aula', A_, 'rev27-04', 17, 'revisor: L17', extra='ΔH is the heat exchanged at constant pressure.<br>A calorimeter measures it from the temperature change.', itens=['L17'], organizador=True, lacuna=LAC_),
 au('rev27-05', '<b>Q</b>, the reaction quotient, is [{{c1::products}}] / [{{c1::reactants}}] at any moment, and the reaction runs forward when Q is {{c2::below}} K', 'A-aula', A_, 'rev27-05', 33, 'revisor: L33 / Q-0154', extra="ΔG = ΔG°' + RT ln Q is negative when Q < K, zero when Q = K and positive when Q > K.", itens=['L33', 'Q0154'], lacuna=LAC_),
 au('rev27-06', "In ΔG = ΔG°' + RT ln Q, R is the gas constant (8.31 J/(mol·K)) and T the absolute temperature, so at 37 °C (310 K) RT ≈ {{c1::2.6 kJ/mol}}", 'A-aula', A_, 'rev27-06', 33, 'revisor: L33 / Q-0154', extra="The same RT is used for ΔG°' = −RT ln K.", itens=['L33', 'Q0154'], lacuna=LAC_),
 au('rev27-07', 'Phosphoenolpyruvate, acetyl phosphate, phosphocreatine and ATP are examples of {{c1::high-energy}} compounds', 'A-aula', A_, 'rev27-07', 56, 'revisor: L56', extra='Their hydrolysis releases much more free energy than that of a phosphate ester.', itens=['L56'], lacuna=LAC_),
 au('rev27-08', 'Muscle ATP lasts {{c1::1-2 seconds}} of intense effort, and phosphocreatine, stored at {{c2::3-5 times}} the ATP concentration, extends it to about 6-8 seconds', 'A-aula', A_, 'rev27-08', 65, 'revisor: L65', extra='Phosphocreatine is made at rest from creatine + ATP.<br>Examples: 100 m sprint, 25 m swim, weight lifting, tennis serve, high jump.', itens=['L65'], lacuna=LAC_),
 au('rev27-09', 'Muscle glycogen breakdown is stimulated by {{c1::Ca2+}}, which also triggers contraction, and by {{c2::adrenaline}}, which rises during exercise', 'A-aula', A_, 'rev27-09', 66, 'revisor: L66', extra='It starts anaerobic because the muscle O2 reserve (myoglobin) is small.', itens=['L66'], lacuna=LAC_),
 au('rev27-10', 'In intense exercise, ATP hydrolysis rises about {{c1::120-fold}} but O2 consumption only {{c2::25-fold}}, so the first glycogen breakdown is anaerobic', 'A-aula', A_, 'rev27-10', 66, 'revisor: L66', extra='Blood O2 supply cannot rise at once in proportion to the demand.', itens=['L66'], lacuna=LAC_),
 au('rev27-11', 'Per second, glycolysis to lactate makes ATP {{c1::faster}} than aerobic oxidation, but with a low yield per glucose, which is why a 400 m sprint is faster than a marathon', 'A-aula', A_, 'rev27-11', 67, 'revisor: L67 / IQUSP C.2', extra='Aerobic oxidation is slower but yields much more ATP and lasts for hours.', itens=['L67', 'F4-8'], lacuna=LAC_),
 au('rev27-12', "In ΔG°' = −n F ΔE°', n is the number of {{c1::electrons}} transferred and F, the Faraday constant, is about {{c2::96.5 kJ/(V·mol)}}", 'A-aula', A_, 'rev27-12', 71, 'revisor: L71 / L90', extra="A positive ΔE°' gives a negative ΔG°' (favorable reaction).", itens=['L71', 'L90'], lacuna=LAC_),
 au('rev27-13', "<b>ΔE°'</b> = E°' of the {{c1::oxidant}} − E°' of the reductant: pyruvate (−0.19 V) accepting electrons from NADH (−0.32 V) gives ΔE°' = {{c2::+0.13 V}}", 'A-aula', A_, 'rev27-13', 73, 'revisor: L73 / L81', extra="A positive ΔE°' means a negative ΔG°' (about −25 kJ/mol for n = 2), so pyruvate + NADH → lactate + NAD+ is favorable.", itens=['L73', 'L81'], lacuna=LAC_),
 au('rev27-14', ORG("<b>Standard reduction potentials</b> E°':<br><br>- NAD+ / NADH: {{c1::−0.32 V}}<br>- pyruvate / lactate: {{c1::−0.19 V}}<br>- O2 / H2O: {{c1::+0.82 V}}"), 'A-aula', A_, 'rev27-14', 72, 'revisor: L72 / L74', extra="Electrons flow from lower to higher E°': NADH to pyruvate or to O2.<br>Free FAD/FADH2 is −0.22 V.", itens=['L72', 'L74'], organizador=True, lacuna=LAC_),
 au('rev27-15', '<b>Glucose</b> can be converted into {{c1::fatty acids}} through acetyl-CoA, but not into {{c2::protein}}, which needs all the amino acids', 'A-aula', A_, 'rev27-15', 4, 'revisor: P2 turma 93 q3 (dietas) / IQUSP B.3 / P3 caderno', extra='Glucose → pyruvate → acetyl-CoA → fatty acids.<br>Several amino acids cannot be made from glucose.', itens=['F46-2', 'F60-1', 'F4-7'], lacuna=LAC_),
 au('rev27-16', 'From amino acids, mammals can make both {{c1::glucose}} and {{c1::fatty acids}}, the latter through acetyl-CoA', 'A-aula', A_, 'rev27-16', 4, 'revisor: P2 turma 93 q3 (dietas) / IQUSP B.3 / P3 caderno', extra='Fatty acids cannot give back protein or net glucose.', itens=['F46-2', 'F60-1', 'F4-7'], lacuna=LAC_),
 au('rev27-17', 'The conversion of pyruvate to acetyl-CoA is {{c1::irreversible}}, so acetyl-CoA from fatty acids cannot return to pyruvate', 'A-aula', A_, 'rev27-17', 4, 'revisor: P2 turma 93 q3 (dietas) / IQUSP B.3 / P3 caderno', extra='Confirmar contra o Mapa II (imagem não lida).', itens=['F46-2', 'F60-1', 'F4-7'], lacuna=LAC_),
 au('rev27-18', 'Oil and water separate spontaneously because the water molecules ordered around the oil are released, so the {{c1::entropy of the water}} increases', 'A-aula', A_, 'rev27-18', 27, 'revisor: IQUSP Reações químicas Q3 (água e óleo)', extra='This is the hydrophobic effect.', itens=['L27'], lacuna=LAC_),
 au('rev27-19', "<b>Nutrients</b> are not only fuel: their breakdown products are the {{c1::precursors}} used to build the cell's own macromolecules", 'A-aula', A_, 'rev27-19', 3, 'revisor: IQUSP A.3d', extra='Catabolism gives ATP and reduced coenzymes and also the small molecules that anabolism assembles.', itens=['F4-4'], lacuna=LAC_),
 au('rev27-20', '<b>Hydrocarbons</b>, plastics and metals release energy when burned but are not food, because human cells have no {{c1::enzymes}} to oxidize them in controlled steps and capture the energy as ATP', 'A-aula', A_, 'rev27-20', 3, 'revisor: IQUSP A.4', extra='Being spontaneous is not enough: the energy must be captured by a pathway.', itens=['F4-4'], lacuna=LAC_),
 au('rev27-21', 'Processes that need <b>no ATP</b> because ΔG is already negative: {{c1::hydrolytic digestion}} of starch and protein, and transport {{c2::down}} a concentration gradient', 'A-aula', A_, 'rev27-21', 36, 'revisor: IQUSP A.7 (processos que só ocorrem com ATP)', extra='Synthesis of protein or glycogen, active transport and contraction do need ATP.', itens=['F4-6', 'F4-3'], lacuna=LAC_),
 au('rev27-22', ORG('<b>Oxidation of nutrients</b>, in order:<br><br>- carbons leave as CO2 while coenzymes are {{c1::reduced}}<br>- coenzymes pass the electrons to O2, forming {{c1::water}}<br>- the energy released makes {{c1::ATP}} from ADP + Pi'), 'A-aula', A_, 'rev27-22', 3, 'revisor: RESUMO_UC01_P2 Aula 11 (objetivos da oxidação) / IQUSP A.2', extra='Hydrolysis of ATP alone releases only heat: its role is to phosphorylate.', itens=['F44-1', 'F4-4'], organizador=True, lacuna=LAC_),
 au('rev27-23', '<b>Autotrophs</b> need only simple compounds such as CO2, H2O and mineral salts, while {{c1::heterotrophs}} need more complex organic compounds that they break down and reorganize', 'A-aula', A_, 'rev27-23', 5, 'revisor: RESUMO_UC01_P2 Aula 11 (autotróficos × heterotróficos)', extra='Humans are heterotrophs.', itens=['F44-2'], lacuna=LAC_),
 au('rev27-24', '<b>Compartmentalization</b> places different reactions in different cell compartments, which separates synthesis from breakdown and avoids {{c1::futile cycles}}', 'A-aula', A_, 'rev27-24', 4, 'revisor: RESUMO_UC01_P2_completo (estratégias do metabolismo)', extra='Each compartment is a microenvironment that concentrates its reagents.', itens=['F45-3'], lacuna=LAC_),
 au('rev27-25', ORG('Few <b>central metabolites</b> serve most pathways:<br><br>- energy: {{c1::ATP}} and GTP<br>- reducing power: NADH, NADPH and {{c1::FADH2}}<br>- carbon units: {{c1::acetyl-CoA}} and glutamate'), 'A-aula', A_, 'rev27-25', 4, 'revisor: RESUMO_UC01_P2_completo (estratégias do metabolismo)', extra='Fewer central metabolites make regulation simpler.', itens=['F45-3'], organizador=True, lacuna=LAC_),
 au('rev27-26', 'The brain has almost no energy reserve and burns {{c1::blood glucose}}, so its ATP supply follows the blood glucose level', 'A-aula', A_, 'rev27-26', 65, 'revisor: IQUSP B.4, C.1(d)(e), C.3 (glicemia, jejum, cérebro)', extra='Red blood cells also get ATP only from glucose.', itens=['F4-8'], lacuna=LAC_),
 ak('ak-1554159959654', 1554159959654, 'A-aula', A_, 'AnKing 1554159959654', 8, 'F-09 e revisor: AnKing em volume para L8', origin='AnKing-MCAT', itens=['L8']),
 ak('ak-1554159751749', 1554159751749, 'A-aula', A_, 'AnKing 1554159751749', 8, 'F-09 e revisor: AnKing em volume para L8', origin='AnKing-MCAT', itens=['L8']),
 ak('ak-1554170456263', 1554170456263, 'A-aula', A_, 'AnKing 1554170456263', 17, 'F-09 e revisor: AnKing em volume para L1', origin='AnKing-MCAT', itens=['L1', 'L17']),
 ak('ak-1560090925624', 1560090925624, 'A-aula', A_, 'AnKing 1560090925624', 17, 'F-09 e revisor: AnKing em volume para L17', origin='AnKing-MCAT', itens=['L17']),
 ak('ak-1747086441094', 1747086441094, 'A-aula', A_, 'AnKing 1747086441094', 26, 'F-09 e revisor: AnKing em volume para Q0338', origin='AnKing-MCAT', itens=['Q0338', 'L26']),
 ak('ak-1560030338601', 1560030338601, 'A-aula', A_, 'AnKing 1560030338601', 80, 'F-09 e revisor: AnKing em volume para L80', origin='AnKing-MCAT', itens=['L80']),
 ak('ak-1476583361519', 1476583361519, 'A-aula', A_, 'AnKing 1476583361519', 87, 'F-09 e revisor: AnKing em volume para L87', itens=['L87']),
 ak('ak-1554177174744', 1554177174744, 'A-aula', A_, 'AnKing 1554177174744', 33, 'F-09 e revisor: AnKing em volume para Q0154', origin='AnKing-MCAT', itens=['Q0154', 'L33']),
 ak('ak-1557001365056', 1557001365056, 'A-aula', A_, 'AnKing 1557001365056', 33, 'F-09 e revisor: AnKing em volume para Q0154', origin='AnKing-MCAT', itens=['Q0154', 'L33']),
 ak('ak-1554177120420', 1554177120420, 'A-aula', A_, 'AnKing 1554177120420', 33, 'F-09 e revisor: AnKing em volume para Q0154', origin='AnKing-MCAT', itens=['Q0154', 'L33']),
 sh(1794621315136, 'azul', A_, 'AnKing 1558228237658', 26, 'nota NEBLI viva de outra aula', itens=['Q0338']),
 sh(1794621314271, 'azul', A_, 'AnKing 1472426485090', 26, 'nota NEBLI viva de outra aula', itens=['Q0338']),
 ak('ak-1744822068270', 1744822068270, 'A-aula', A_, 'AnKing 1744822068270', 26, 'F-09 e revisor: AnKing em volume para Q0338', origin='AnKing-MCAT', itens=['Q0338']),
 ak('ak-1554161666305', 1554161666305, 'A-aula', A_, 'AnKing 1554161666305', 34, 'F-09 e revisor: AnKing em volume para L34', origin='AnKing-MCAT', itens=['L34']),
 ak('ak-1554079027568', 1554079027568, 'A-aula', A_, 'AnKing 1554079027568', 39, 'F-09 e revisor: AnKing em volume para L39', origin='AnKing-MCAT', itens=['L39']),
 sh(1794562115924, 'azul', A_, 'AnKing 1554076676784', 27, 'nota NEBLI viva de outra aula', itens=['L27']),
 ak('ak-1556587089549', 1556587089549, 'A-aula', A_, 'AnKing 1556587089549', 4, 'F-09 e revisor: AnKing em volume para F4-7', origin='AnKing-MCAT', itens=['F4-7']),
 ak('ak-1556589029697', 1556589029697, 'A-aula', A_, 'AnKing 1556589029697', 4, 'F-09 e revisor: AnKing em volume para F4-7', origin='AnKing-MCAT', itens=['F4-7']),
 sh(1791647350421, 'azul', A_, 'AnKing 1475982746310', 4, 'nota NEBLI viva de outra aula', itens=['F4-7']),
 sh(1791647354421, 'azul', A_, 'AnKing 1476502557231', 65, 'nota NEBLI viva de outra aula', itens=['F4-8']),
 sh(1791647354671, 'azul', A_, 'AnKing 1476502641042', 65, 'nota NEBLI viva de outra aula', itens=['F4-8']),
 sh(1791647353546, 'azul', A_, 'AnKing 1476502591395', 65, 'nota NEBLI viva de outra aula', itens=['F4-8']),
 sh(1794547286957, 'azul', A_, "elétrons fluem ao E0' mais positivo", 73, 'nota NEBLI viva (aulas 18/25): substitui autoral repetido', itens=['L73', 'L81', 'L72', 'L74']),
 sh(1794577993092, 'azul', A_, 'NADH → O2: 1,14 V, −220 kJ/mol', 90, 'nota NEBLI viva (aulas 18/25): substitui autoral repetido', itens=['L90', 'L72', 'L74', 'L83']),
 sh(1794591714208, 'azul', A_, 'K só muda com T', 33, 'nota NEBLI viva (aulas 18/25): substitui autoral repetido', itens=['F14-1', 'Q0142']),
 sh(1794591713709, 'azul', A_, 'sacarose K = 140 000', 33, 'nota NEBLI viva (aulas 18/25): substitui autoral repetido', itens=['Q0142', 'F12-1', 'F13-1', 'F48-1', 'F73-1']),
 sh(1794547288157, 'azul', A_, "ordem da cadeia por E0'", 91, 'nota NEBLI viva (aulas 18/25): substitui autoral repetido', itens=['L91', 'L89']),
 sh(1794577999438, 'azul', A_, 'gradiente de prótons', 91, 'nota NEBLI viva (aulas 18/25): substitui autoral repetido', itens=['L91', 'F44-1']),
]

finalizar(CARDS, HERE, BUSCA)

CORRECOES_REV = {"estrategias": ["Pathways begin with a highly {{c1::exergonic}}, irreversible step, which gives them direction and a key point of <b>regulation</b>", "Separate irreversible steps let synthesis and breakdown be controlled independently."], "tipos-reacao": ["<div data-nebli-organizacao=\"true\"><b>Metabolic reaction types</b>:<br><br>- moves a phosphoryl or glycosyl group: {{c1::group transfer}}<br>- electrons pass between two compounds: {{c1::oxidation-reduction}}<br>- forms a C=C bond by losing water or ammonia: {{c1::elimination}}<br>- moves a hydrogen or a group within one molecule: {{c2::isomerization}}<br>- breaks and remakes C-C bonds: {{c2::rearrangement}}</div>", "Group transfers are mostly phosphoryl and glycosyl transfers.<br>Rearrangement changes the carbon skeleton, isomerization only shifts a group inside the molecule."], "mapa-dieta": ["<b>Mammals</b> cannot make net glucose from fatty acids because the two carbons of acetyl-CoA leave as {{c1::2 CO2}} in the Krebs cycle, with no net oxaloacetate", "Only the glycerol of fat can give glucose.<br>Protein can give glucose and fatty acids, but glucose cannot give protein."], "fototrofo": ["<b>Chemotrophs</b> get energy by oxidizing compounds, while {{c1::phototrophs}} use light, and humans oxidize carbohydrates, lipids and proteins", "Animals oxidize organic compounds (chemoorganotrophs)."], "aberto-longe-equilibrio": ["A living organism is an <b>open system</b> kept in a steady state by a constant supply of energy, and reaching {{c1::equilibrium}} with its surroundings means death", "Its steady state is like a reservoir whose inflow equals its outflow."], "sistemas": ["<div data-nebli-organizacao=\"true\"><b>Thermodynamic systems</b>:<br><br>- exchange matter and energy, e.g. an uncapped tube: {{c1::open}}<br>- exchange only energy, e.g. a stoppered tube: {{c1::closed}}<br>- exchange nothing, e.g. a thermos: {{c1::isolated}}</div>", "The system is what we study.<br>The surroundings are everything else, where the exchanged energy is measured."], "energia-trabalho": ["<b>Energy</b> is the capacity to do {{c1::work}}, which is force × distance and is measured in {{c2::joules}}", "A process does work if, in principle, it could lift a weight, like an expanding gas or a battery driving a motor.<br>1 J = 1 kg·m²·s⁻²."], "calor": ["<b>Heat</b> is energy transferred because of a difference in {{c1::temperature}}", "A process that releases heat is exothermic and one that absorbs heat is endothermic.<br>A calorimeter measures it."], "primeira-lei": ["The <b>first law of thermodynamics</b>: in any change, energy is neither created nor destroyed, only {{c1::transformed}}, so the energy of the universe is constant", "It says nothing about whether a reaction will happen, only that energy balances if it does."], "entalpia-nao-define": ["The <b>enthalpy change</b> (ΔH), the heat exchanged at constant pressure, does not by itself decide whether a reaction is {{c1::spontaneous}}", "ΔH < 0 is exothermic and ΔH > 0 endothermic.<br>Some endothermic processes still happen on their own because entropy rises."], "espontaneo": ["A change that tends to happen without external influence is {{c1::spontaneous}}, even if it is very slow", "Spontaneous does not mean fast.<br>A hot metal block cooling is spontaneous."], "enzima-nao-muda-dg": ["An <b>enzyme</b> stabilizes the transition state, lowering the {{c1::activation energy}} and raising the rate constant, but it does not change ΔG, the free energy of substrate or product, the {{c2::equilibrium}} position or reversibility", "It speeds the forward and reverse reactions equally, so the same equilibrium is reached faster."], "exemplos-sinal": ["<div data-nebli-organizacao=\"true\">Sign of <b>ΔG°'</b>:<br><br>- protein + H2O → amino acids: {{c1::negative}}<br>- amino acids → protein + H2O: {{c1::positive}}<br>- amino acids + ATP → protein + ADP + Pi: {{c2::negative}}<br>- ATP + H2O → ADP + Pi: {{c2::negative}}</div>", "Protein hydrolysis in the gut is favorable.<br>Its synthesis needs coupling to ATP."], "k-calculo": ["For <b>fructose 6-phosphate</b> ⇌ glucose 6-phosphate with K = 0.97, ΔG°' = −RT ln K ≈ {{c1::+0.1 kJ/mol}} (gas constant R × absolute temperature T ≈ 2.6 kJ/mol at 37 °C), so under standard conditions the reaction runs slightly backward", "K close to 1 means ΔG°' close to 0.<br>The bank answer (+140 J/mol) is the same order of magnitude; exact value is about +80 J/mol."], "q-calculo": ["In a cell with 1.5 mM fructose 6-phosphate and 0.5 mM glucose 6-phosphate, Q = [G6P]/[F6P] = {{c1::0.33}} and ΔG = ΔG°' + RT ln Q ≈ 0.1 + 2.6 × ln Q ≈ {{c2::−2.8 kJ/mol}} (K = 0.97)", "Q is below K, so ΔG is negative and the reaction runs toward glucose 6-phosphate.<br>The bank answer inverts Q ([F6P]/[G6P]) and gets a positive ΔG."], "celula-nao-usa-calor": ["<b>Cells</b> cannot use heat as a source of work because they are at constant {{c1::temperature}}, and heat does work only when it flows to a colder region", "The energy the cell uses is the Gibbs free energy."], "acoplamento": ["<b>Coupling</b>: glucose + Pi → glucose 6-phosphate has ΔG°' > 0, but adding the {{c1::hydrolysis of ATP}} makes the sum of the two reactions negative, so glucose + ATP → glucose 6-phosphate + ADP proceeds", "ATP does not \"donate\" energy.<br>Its hydrolysis alone would only release heat."], "mg-atp": ["Kinases use <b>Mg-ATP</b>: the Mg2+ shields the {{c1::negative charges}} of the phosphates, leaving the terminal phosphate open to attack by the C6 hydroxyl of glucose", "The true substrate of kinases is MgATP2−."], "atp-estrutura": ["<b>ATP</b> is adenosine with three phosphates: the α phosphate is linked by an {{c1::ester}} bond, and the β and γ phosphates by phosphoanhydride bonds", "An anhydride forms from two acids with loss of water.<br>ADP lacks γ and AMP has only α."], "anidrido-alta": ["Hydrolysis of the two <b>phosphoanhydride</b> bonds of ATP releases much more free energy than hydrolysis of the {{c1::phosphate ester}} bond", "ATP → ADP + Pi and ADP → AMP + Pi release about −30 kJ/mol each.<br>AMP → adenosine + Pi releases only −14 kJ/mol."], "atp-estavel": ["ATP does not hydrolyze spontaneously in the cell despite a very negative ΔG, because its hydrolysis has a high {{c1::activation energy}} and needs an enzyme", "That is why only controlled ATPases spend it."], "bpg": ["<b>1,3-Bisphosphoglycerate</b> carries an acyl phosphate, an {{c1::anhydride}} bond, whose hydrolysis gives a carboxylate stabilized by ionization and resonance", "ΔG°' = −49.3 kJ/mol.<br>Glycolysis uses it to make ATP."], "fosfocreatina": ["<b>Phosphocreatine</b> is the energy reserve of skeletal muscle: at rest ATP phosphorylates creatine, and in effort the phosphate returns to {{c1::ADP}}", "ΔG°' of hydrolysis is −43 kJ/mol.<br>Creatine is stabilized by resonance."], "atp-meio": ["<b>ATP</b> receives phosphate from high-energy compounds such as PEP and gives it to low-energy ones such as glucose because it sits in the {{c1::middle}} of the phosphate-transfer scale", "This makes ATP a carrier between energy-yielding and energy-using reactions."], "musculo-fontes": ["<div data-nebli-organizacao=\"true\"><b>Muscle ATP source</b> by length of maximal effort:<br><br>- seconds (jump, 100 m): ATP and {{c1::phosphocreatine}}<br>- 1-2 minutes (200-400 m): glycogen to {{c1::lactate}}<br>- beyond ~3 minutes (marathon): {{c1::aerobic oxidation}}</div>", "Glycogen breakdown starts anaerobic because O2 supply rises slowly.<br>Later, fatty acids gain weight."], "nernst": ["The standard reduction potential <b>E°'</b> is measured with oxidized and reduced forms at 1 M and pH 7, and at other concentrations the actual potential depends on their {{c1::ratio}} (Nernst equation)", "E = E°' + (2.3RT/nF) log [oxidized]/[reduced]."], "celula-eletroquimica": ["An <b>electrochemical cell</b>, like a battery, produces a flow of electrons from a {{c1::spontaneous}} redox reaction, and that flow can do biological work", "Fe2+ + Cu2+ → Fe3+ + Cu+ is the slide's simple example."], "formas-eletrons": ["<div data-nebli-organizacao=\"true\"><b>Redox transfers</b> by form:<br><br>- Fe2+ → Cu2+: as single {{c1::electrons}}<br>- AH2 → A: as hydrogen {{c1::atoms}}<br>- NAD+ → NADH: as a {{c1::hydride ion}}<br>- hydrocarbon R-CH3 → R-CH2-OH: by {{c1::direct combination}} with O2</div>", "In each, the donor is oxidized and the acceptor reduced."]}
for _k, (_t, _e) in CORRECOES_REV.items():
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"] = _t; _c["extra"] = _e
    _f = next(iter(_c["flags"].values()))
    _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _t))}

_FIX = {'ak-entalpia': '<b>Enthalpy</b> (H) measures the {{c2::potential energy}} of a system, stored in {{c1::intermolecular attractions}} and {{c1::chemical bonds}}', 'ak-estado': "<b>State functions</b> depend only on a system's {{c1::current state}}, not on the path taken to reach it", 'ak-gibbs-combina': "{{c1::Gibbs free energy}} combines {{c2::enthalpy}} and {{c2::entropy}} into one <b>value</b> that predicts a reaction's {{c3::spontaneity}}", 'ak-gibbs-eq': 'The <b>Gibbs free energy</b> change as a function of enthalpy, entropy and temperature: ΔG = {{c1::ΔH − TΔS}}', 'ak-hs-1': 'If a reaction has {{c2::negative}} ΔH and {{c2::positive}} ΔS, it is {{c1::spontaneous}} at {{c1::all}} <b>temperatures</b>', 'ak-hs-2': 'If a reaction has {{c2::positive}} ΔH and {{c2::negative}} ΔS, it is {{c1::non-spontaneous}} at {{c1::all}} <b>temperatures</b>', 'ak-hs-3': 'If a reaction has {{c2::negative}} ΔH and {{c2::negative}} ΔS, it is {{c1::spontaneous}} at {{c1::low}} <b>temperatures</b>', 'ak-hs-4': 'If a reaction has {{c2::positive}} ΔH and {{c2::positive}} ΔS, it is {{c1::spontaneous}} at {{c1::high}} <b>temperatures</b>', 'ak-dg-q': '<b>Free energy</b> with the reaction quotient (Q): ΔG = ΔG° + {{c1::RT ln Q}}', 'ak-dg-k': '<b>Standard free energy</b> from the equilibrium constant (K): ΔG° = {{c1::−RT ln K}}', 'ak-motor': '{{c1::Motor proteins}} convert {{c2::chemical energy}} into {{c2::mechanical work}} through <b>ATP</b> {{c3::hydrolysis}}', 'ak-creatina-mcat': 'In {{c3::muscles}}, {{c1::creatine phosphate}} is the <b>phosphate source</b> added to {{c2::ADP}}, forming {{c2::ATP}}', 'ak-anaerobico': 'What is the dominant <b>metabolic pathway</b> during the first minute of strenuous exercise?<br><br>{{c1::Anaerobic metabolism}}', 'ak-aerobico': 'What is the major source of energy after a few <b>minutes of exercise</b>?<br><br>{{c1::Aerobic metabolism}}', 'ak-redox': 'A {{c1::redox}} reaction <b>transfers</b> {{c3::electrons}} from the substance being {{c2::oxidized}} to the substance being {{c2::reduced}}', 'ak-oxidado': 'In <b>redox</b> reactions, the {{c1::oxidized}} molecule {{c2::loses}} electrons and its oxidation number {{c2::increases}}', 'ak-reduzido': 'In <b>redox</b> reactions, the {{c1::reduced}} molecule {{c2::gains}} electrons and its oxidation number {{c2::decreases}}', 'ak-oxidante': 'An {{c2::oxidizing}} <b>agent</b> {{c1::accepts}} electrons and is {{c1::reduced}} in the process', 'ak-redutor': 'A {{c2::reducing}} <b>agent</b> {{c1::donates}} electrons and is {{c1::oxidized}} in the process', 'ak-pot-reducao': "{{c1::Reduction potential}} measures a species' tendency to {{c2::gain electrons}} and be <b>reduced</b>", 'ak-pot-padrao': "The {{c1::standard reduction potential}} is a species' <b>tendency</b> to be {{c2::reduced}}, measured in {{c3::volts}} at standard conditions", 'ak-nad-catab': '<b>NAD+</b> is generally used as an electron carrier in {{c1::catabolic}} processes', 'ak-nadph-anab': '<b>NADPH</b> is generally used as an electron carrier in {{c1::anabolic}} processes'}
for _k, _v in _FIX.items():
    next(c for c in CARDS if c["key"] == _k)["text"] = _v
    REESCRITA_MOTIVOS.setdefault(_k, {})["Text"] = "formatação tirada de dentro das lacunas, lacuna encurtada para até 3 palavras e fórmula em texto (MODELOS B3 e C1); sentido igual"
IMG_FLUIDO = True
for _k in ('ak-1556589029697','ak-1554159959654','ak-1554159751749','ak-1554170456263','ak-1744822068270','ak-1557001365056','ak-1554161666305','ak-1554079027568'):
    REESCRITA_MOTIVOS.setdefault(_k, {})['Text'] = 'formatação tirada de dentro das lacunas, dica retirada e lacuna encurtada para até 3 palavras (MODELOS B3 e C1); sentido igual'
for _c in CARDS:  # negrito de contexto no primeiro termo, fora da lacuna, quando faltar
    if _c["kind"] == "autoral" and "<b>" not in _re.sub(r"\{\{c\d+::.*?\}\}", "", _c["text"]):
        _t = _c["text"]; _pos = _t.find("{{")
        _m = next((m for m in _re.finditer(r"(?<![<\w/])([A-Za-z][A-Za-z+-]{3,}(?: [a-z][a-z+-]{3,})?)", _t) if m.start() < (_pos if _pos >= 0 else len(_t)) and not _t[:m.start()].endswith("<") and m.group(1).lower() not in ("with", "when", "from", "that", "this", "while", "into", "because")), None)
        if _m: _c["text"] = _t[:_m.start()] + "<b>" + _m.group(1) + "</b>" + _t[_m.end():]
next(c for c in CARDS if c["key"] == "ak-1747086441094")["extra"] = "During a chemical reaction, existing bonds are broken while new bonds are formed. Consequently, temporary, high energy <b>transition state(s)</b> can be seen graphically as energy maxima.<br><br>There can be more than one transition state in a reaction.<br><br>Catalysts <i>lower</i> the required energy to reach the transition state."
REESCRITA_MOTIVOS.setdefault("ak-1747086441094", {})["Extra"] = "link de crédito da figura retirado; texto igual"
REESCRITA_MOTIVOS.setdefault('ak-anaerobico', {})['Extra'] = 'quebra de linha final removida na limpeza do Extra; tabela igual'

_FINAL = {'k-calculo': 'For <b>fructose 6-phosphate</b> ⇌ glucose 6-phosphate with equilibrium constant (K) = 0.97, the standard free energy change (−RT ln K) is about {{c1::+0.1 kJ/mol}}, with gas constant (R) × absolute temperature (T) ≈ 2.6 kJ/mol', 'q-calculo': 'In a <b>cell</b> with 1.5 mM fructose 6-phosphate and 0.5 mM glucose 6-phosphate, the reaction quotient (Q) = [G6P]/[F6P] is {{c1::below}} the equilibrium constant (K, 0.97), so the free energy change is about {{c2::−2.8 kJ/mol}}', 'rev27-05': 'The <b>reaction quotient</b> (Q) is the ratio of {{c1::products}} to {{c1::reactants}} at any moment, not only at equilibrium', 'rev27-06': 'In the free energy equation, the gas constant (R) is 8.31 J per mol per kelvin and body <b>temperature</b> (T) is 310 K, so R × T ≈ {{c1::2.6 kJ/mol}}', 'rev27-12': 'The standard free energy change equals minus n × F × the reduction potential difference, where n is the <b>number</b> of {{c1::electrons}} transferred and the Faraday constant (F) is about {{c2::96.5}} kJ per volt per mole', 'rev27-16': 'From <b>amino acids</b>, mammals can make both {{c1::glucose}} and {{c1::fatty acids}}, the latter through acetyl-CoA', 'espontaneo': 'A <b>change</b> that tends to happen without external influence is {{c1::spontaneous}}, even if it is very slow', 'rev27-18': '<b>Oil and water</b> separate spontaneously because water molecules ordered around the oil are released, raising the {{c1::entropy}} of the water', 'rev27-14': '<div data-nebli-organizacao="true"><b>Standard reduction potential</b> of each pair:<br><br>- NAD+ / NADH: {{c1::−0.32 V}}<br>- pyruvate / lactate: {{c1::−0.19 V}}<br>- O2 / H2O: {{c1::+0.82 V}}</div>', 'rev27-13': "The <b>reduction potential difference</b> when pyruvate (−0.19 V) accepts electrons from NADH (−0.32 V) is {{c1::+0.13 V}}, the acceptor's value minus the donor's", 'ak-1556589029697': 'The process that converts {{c2::fatty acid}} to {{c2::acetyl-CoA}} is {{c1::β-oxidation}}', 'ak-1554159959654': '{{c1::Closed}} <b>systems</b> exchange {{c2::energy only}}, not matter, with their surroundings', 'ak-1554159751749': '{{c1::Isolated}} <b>systems</b> exchange {{c2::neither}} matter nor energy with their surroundings', 'ak-1554170456263': '{{c1::Combustion reactions}} are {{c2::exothermic}} <b>reactions</b> in which something reacts with {{c2::oxygen}}', 'ak-1744822068270': '<b>Catalysts</b> {{c1::decrease}} the energy of activation of a reaction, thereby {{c2::increasing}} the reaction rate', 'ak-1557001365056': 'The <b>equilibrium constant</b> (K) is the value of the {{c1::reaction quotient}} when a chemical reaction has reached equilibrium', 'ak-1554161666305': '{{c2::Isothermal}} <b>processes</b> have constant {{c1::temperature}}', 'ak-1554079027568': 'A {{c1::kinase}} is an <b>enzyme</b> that {{c2::transfers a phosphate}} from ATP to a substrate', 'rev27-26': 'The <b>brain</b> has almost no energy reserve and burns {{c1::glucose}} from the blood, so its ATP supply follows glycemia', 'rev27-11': 'In a 400 m <b>sprint</b>, ATP comes mainly from {{c1::glycolysis to lactate}}, which is faster per second than aerobic oxidation but yields much less ATP per glucose', 'nernst': 'The standard <b>reduction potential</b> is measured with oxidized and reduced forms at 1 M and pH 7, and at other concentrations the actual potential depends on their {{c1::ratio}} (Nernst equation)', 'tipos-reacao': '<div data-nebli-organizacao="true"><b>Metabolic reaction types</b>:<br><br>- moves a phosphoryl or glycosyl group: {{c1::group transfer}}<br>- electrons pass between two compounds: {{c1::oxidation-reduction}}<br>- forms a C=C bond by losing water or ammonia: {{c1::elimination}}<br>- moves a hydrogen or a group within one molecule: {{c1::isomerization}}<br>- breaks and remakes C-C bonds: {{c1::rearrangement}}</div>', 'exemplos-sinal': '<div data-nebli-organizacao="true">Sign of the <b>standard free energy change</b> (ΔG°\'):<br><br>- protein + H2O → amino acids: {{c1::negative}}<br>- amino acids → protein + H2O: {{c1::positive}}<br>- amino acids + ATP → protein + ADP + Pi: {{c1::negative}}<br>- ATP + H2O → ADP + Pi: {{c1::negative}}</div>', 'energia-trabalho': '<b>Energy</b> is the capacity to do {{c1::work}}, and it is measured in {{c2::joules}}', 'celula-nao-usa-calor': '<b>Cells</b> are at constant temperature and cannot use heat to do work, so the energy they use is the {{c1::Gibbs free energy}}', 'acoplamento': '<b>Coupling</b>: glucose + Pi → glucose 6-phosphate has a positive standard free energy change, but adding the {{c1::hydrolysis of ATP}} makes the sum of the two reactions negative, so glucose + ATP → glucose 6-phosphate + ADP proceeds', 'atp-estavel': '<b>ATP</b> does not hydrolyze spontaneously in the cell despite a very negative free energy change, because its hydrolysis has a high {{c1::activation energy}} and needs an enzyme', 'rev27-01': '<b>Pathway shapes</b>: catabolic pathways converge, anabolic pathways diverge, and a pathway that regenerates its own first reactant, like the one that oxidizes acetyl-CoA to CO2, has a {{c1::cyclic}} shape', 'rev27-17': '<b>Acetyl-CoA</b> is made from pyruvate by {{c1::pyruvate dehydrogenase}} in an irreversible step, so acetyl-CoA from fatty acids cannot return to pyruvate', 'rev27-04': '<div data-nebli-organizacao="true"><b>Heat exchange</b> in a process:<br><br>- releases heat, enthalpy change (ΔH) below zero: {{c1::exothermic}}<br>- absorbs heat, enthalpy change (ΔH) above zero: {{c1::endothermic}}</div>'}
_FINAL_EX = {'tipos-reacao': 'Group transfers are mostly phosphoryl and glycosyl transfers.<br>Rearrangement changes the carbon skeleton, isomerization only shifts a group inside the molecule.', 'energia-trabalho': 'Work is force × distance.<br>A process does work if, in principle, it could lift a weight, like an expanding gas or a battery driving a motor.<br>1 J = 1 kg·m²·s⁻².', 'exemplos-sinal': 'Protein hydrolysis in the gut is favorable.<br>Its synthesis needs coupling to ATP.', 'k-calculo': 'K close to 1 means a standard free energy change close to 0, so the reaction runs very slightly backward under standard conditions.<br>The bank answer (+140 J/mol) is the same order of magnitude; the exact value is about +80 J/mol.', 'q-calculo': 'Q is below K, so the free energy change is negative and the reaction runs toward glucose 6-phosphate.<br>The bank answer inverts Q ([F6P]/[G6P]) and gets a positive value.', 'celula-nao-usa-calor': 'Heat does work only when it flows from a hotter to a colder region.', 'acoplamento': 'ATP does not "donate" energy.<br>Its hydrolysis alone would only release heat.', 'atp-estavel': 'That is why only controlled ATPases spend it.', 'rev27-01': 'That pathway is the Krebs cycle.<br>Slide 4 shows the three shapes: converging, diverging and cyclic.', 'rev27-17': 'Fatty acids give acetyl-CoA, which cannot be turned back into pyruvate, so they give no net glucose.', 'rev27-04': 'Enthalpy change is the heat exchanged at constant pressure.<br>A calorimeter measures it from the temperature change.', 'rev27-06': 'The same R × T is used to link the standard free energy change to the equilibrium constant.', 'rev27-11': 'Aerobic oxidation is slower but yields much more ATP and lasts for hours.', 'rev27-12': 'A positive reduction potential difference gives a negative free energy change (favorable reaction).', 'rev27-13': 'A positive difference means a negative standard free energy change (about −25 kJ/mol for 2 electrons), so pyruvate + NADH → lactate + NAD+ is favorable.'}
for _k, _v in _FINAL_EX.items():
    next(c for c in CARDS if c['key'] == _k)['extra'] = _v
for _k, _v in _FINAL.items():
    _c = next(c for c in CARDS if c["key"] == _k); _c["text"] = _v
    _f = next(iter(_c["flags"].values()))
    _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _v))}

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"rev27-18": "ganho: efeito hidrofóbico (água e óleo); segunda-lei é a lei geral", "espontaneo": "ganho: define espontâneo e separa de rápido; entalpia-nao-define é sobre ΔH", "celula-eletroquimica": "ganho: corrente de elétrons faz trabalho; entalpia-nao-define é sobre ΔH", "acoplamento": "ganho: o ATP torna negativa a fosforilação da glicose; q-calculo é o sinal de ΔG pela razão Q/K", "ak-carregadores": "ganho: NADH, NADPH e FADH2 carregam elétrons; celula-eletroquimica é corrente de elétrons", "ak-entropia": "ganho: definição de entropia; segunda-lei é o aumento no universo", "entropia-glicose": "ganho: ΔS > 0 contado na oxidação da glicose", "energia-util": "ganho: ΔG como trabalho útil; energia-trabalho define energia", "primeira-lei": "ganho: 1ª lei; outros cards com resposta isolada são de outro conceito"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq27-s3.png": "lâmina 3: catabolismo × anabolismo ligados por ATP, NADH, NADPH, FADH2", "bq27-s4.png": "lâmina 4: catabolismo convergente para acetil-CoA, anabolismo divergente e via cíclica", "bq27-s28.png": "lâmina 28: 7 moléculas → 12 na oxidação da glicose, ΔS > 0", "bq27-s36.png": "lâmina 36: reação endergônica acoplada à hidrólise do ATP (glicose → G6P)", "bq27-s39.png": "lâmina 39 recortada: hexoquinase com Mg2+ fosforilando o C6 da glicose", "bq27-s44.png": "lâmina 44 recortada sem número de página: ATP com ligações fosfoanidrido e fosfoéster, ADP, AMP e adenosina", "bq27-s51.png": "lâmina 51: ATP com ligações anidrido (alta energia) e éster (baixa)", "bq27-s57.png": "lâmina 57: alta energia de ativação mantém o ATP estável", "bq27-s59.png": "lâmina 59: hidrólise do PEP e tautomerização enol → ceto do piruvato", "bq27-s61.png": "lâmina 61: hidrólise da fosfocreatina e ressonância da creatina", "bq27-s64.png": "lâmina 64: escala de energia de hidrólise, ATP no meio", "bq27-s75.png": "lâmina 75: NAD+ recebe hidreto no anel de nicotinamida", "bq27-s76.png": "lâmina 76: FAD/FMN recebem dois H no anel isoaloxazina, via semiquinona"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "introdução ao metabolismo: catabolismo × anabolismo, termodinâmica (ΔG = ΔH − TΔS, ΔG°' × ΔG, K), acoplamento, ATP e compostos ricos em energia, fontes de energia do músculo, redox e coenzimas", "centrais": [["metabolismo", "catab-anab", "convergencia", "aberto-longe-equilibrio"], ["leis", "primeira-lei", "segunda-lei", "vida-segunda-lei", "espontaneo", "glicose-lenta"], ["gibbs", "ak-gibbs-eq", "ak-dg-menor", "dg-padrao-real", "ak-dg-q", "ak-dg-k", "enzima-nao-muda-dg", "sinais-dh-ds", "k-calculo", "q-calculo"], ["acoplamento", "acoplamento", "aditivo"], ["atp", "ciclo-atp", "atp-estrutura", "atp-por-que", "atp-estavel", "atp-meio", "fosfocreatina"], ["redox", "ak-redox", "ak-dg-nfe", "aceptores", "nad-hidreto"]], "exemplos": ["musculo-fontes", "tipos-reacao"], "outras_aulas": ["glicólise, Krebs e cadeia respiratória em detalhe: próximas aulas", "interconversão completa de nutrientes: gliconeogênese/integração"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# ── Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01; revisao-bioquimica-uc01-2026-11-14/APLICAR.md e aplicado-bq27.json).
# Um card por fato: os MCAT soltos que o quadro já cobre (sistemas, ΔH/ΔS) saem; o assunto de outra aula fica na dona e entra
# associado: enzima e estado de transição na BQ20, alta energia do PEP e sistemas energéticos do músculo na BQ28, cadeia na BQ18,
# "sem ganho líquido de oxaloacetato" e "PDH irreversível" na BQ17 (decidido uma vez com a BQ17). Quadros novos: interconversão
# dos nutrientes (P2 turma 93 q3 e Mapa II q3) e Q × K (P2 turma 93 q1). K da prova = 1,97 (imagem conferida): refeitos k e q.
BQR_ = "revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
BQR_RETIRAR = {
 "mapa-dieta": ("repeticao-bq-uc01", "mesmo fato da BQ17 sem-oaa-liquido (dona, associada aqui); o resto vai ao quadro bqr-interconversao"),
 "rev27-17": ("repeticao-bq-uc01", "mesmo fato da BQ17 pdh-irreversivel (dona, associada aqui)"),
 "rev27-15": ("organizador-uc01", "glicose → ácido graxo e glicose → proteína estão no quadro bqr-interconversao"),
 "ak-1554177174744": ("organizador-uc01", "Q = K no equilíbrio: linha do quadro bqr-q-k"),
 "ak-1557001365056": ("organizador-uc01", "K é o Q no equilíbrio: linha do quadro bqr-q-k"),
 "ak-1554177120420": ("organizador-uc01", "Q < K anda para a direita: linha do quadro bqr-q-k, que traz também Q > K"),
 "glicose-lenta": ("repeticao-bq-uc01", "repete quase palavra por palavra a BQ20 1794621312967, associada aqui"),
 "enzima-nao-muda-dg": ("repeticao-bq-uc01", "o que a enzima muda e não muda mora na BQ20 (1794621314271 e 1794621315136, associadas)"),
 "ak-1747086441094": ("repeticao-bq-uc01", "estado de transição no diagrama: BQ20 1794621314545, associada aqui"),
 "ak-1744822068270": ("repeticao-bq-uc01", "catalisador baixa a energia de ativação: BQ20 1794621314271, já associada"),
 "rev27-18": ("repeticao-bq-uc01", "efeito hidrofóbico e entropia da água: BQ06 1794562115924, já associada"),
 "ak-1554159959654": ("organizador-uc01", "sistema fechado: linha do quadro sistemas"),
 "ak-1554159751749": ("organizador-uc01", "sistema isolado: linha do quadro sistemas"),
 "ak-gibbs-combina": ("repeticao-bq-uc01", "repete ak-gibbs-eq (ΔG = ΔH − TΔS)"),
 "ak-hs-1": ("organizador-uc01", "linha do quadro sinais-dh-ds (P2 2024 q4)"),
 "ak-hs-2": ("organizador-uc01", "linha do quadro sinais-dh-ds"),
 "ak-hs-3": ("organizador-uc01", "linha do quadro sinais-dh-ds"),
 "ak-hs-4": ("organizador-uc01", "linha do quadro sinais-dh-ds"),
 "ak-1554161666305": ("repeticao-bq-uc01", "termo de química geral; celula-nao-usa-calor ensina o que importa (célula isotérmica usa G)"),
 "ak-motor": ("repeticao-bq-uc01", "biologia celular; o uso de ATP no trabalho está em ciclo-atp"),
 "rev27-07": ("repeticao-bq-uc01", "exemplos de compostos de alta energia: o quadro ricos-energia dá a escala"),
 "pep": ("repeticao-bq-uc01", "tautomeria do PEP mora na BQ28 (pk-tautomero, associada aqui)"),
 "bpg": ("repeticao-bq-uc01", "fosfato acila do 1,3-BPG mora na BQ28 (ligacoes e gapdh); a escala está em ricos-energia"),
 "fosfocreatina": ("substituido-anking-uc01", "ak-creatina-mcat (creatina fosfato doa fosfato ao ADP) cobra o mesmo"),
 "musculo-fontes": ("repeticao-bq-uc01", "sistemas energéticos do músculo moram na BQ28 (velocidade, associada aqui); as AnKing de tempo de exercício ficam"),
 "rev27-08": ("repeticao-bq-uc01", "os números (2 s de ATP, 2-7 s de creatina fosfato) estão nas AnKing de tempo associadas"),
 "carboidrato-anaerobio": ("repeticao-bq-uc01", "repete ak-glicolise-anaerobica (única via anaeróbia de ATP)"),
 "ak-redox": ("repeticao-bq-uc01", "ak-oxidado e o par do reduzido cobram oxidado perde e reduzido ganha elétrons"),
 "rev27-12": ("substituido-anking-uc01", "ak-dg-nfe (ΔG°' = −nFΔE°') cobra a mesma equação"),
 "ak-pot-padrao": ("repeticao-bq-uc01", "repete ak-pot-reducao (tendência a ganhar elétrons)"),
 "ak-1560030338601": ("repeticao-bq-uc01", "Nernst de química geral; a forma da aula está em nernst"),
 "complexos": ("repeticao-bq-uc01", "complexos da cadeia moram na BQ18 (1794547288157, associada)"),
 "sh-1794577993092": (None, "rpe-delta-e sai da BQ18 (mesma resposta de delta-g-220, que recebe a conta no verso); associa-se delta-g-220"),
}
BQR_SUCESSOR = {"mapa-dieta": "bqr-interconversao", "rev27-17": "sh-1794625900566", "rev27-15": "bqr-interconversao",
                "ak-1554177174744": "bqr-q-k", "ak-1557001365056": "bqr-q-k", "ak-1554177120420": "bqr-q-k",
                "glicose-lenta": "sh-1794621312967", "enzima-nao-muda-dg": "sh-1794621315136", "ak-1747086441094": "sh-1794621314545",
                "ak-1744822068270": "sh-1794621314271", "rev27-18": "sh-1794562115924", "ak-1554159959654": "sistemas", "ak-1554159751749": "sistemas",
                "ak-gibbs-combina": "ak-gibbs-eq", "ak-hs-1": "sinais-dh-ds", "ak-hs-2": "sinais-dh-ds", "ak-hs-3": "sinais-dh-ds", "ak-hs-4": "sinais-dh-ds",
                "ak-1554161666305": "celula-nao-usa-calor", "ak-motor": "ciclo-atp", "rev27-07": "ricos-energia", "pep": "sh-1794624639802",
                "bpg": "ricos-energia", "fosfocreatina": "ak-creatina-mcat", "musculo-fontes": "sh-1794624644402", "rev27-08": "sh-1791647351446",
                "carboidrato-anaerobio": "ak-glicolise-anaerobica", "ak-redox": "ak-oxidado", "rev27-12": "ak-dg-nfe", "ak-pot-padrao": "ak-pot-reducao",
                "ak-1560030338601": "nernst", "complexos": "sh-1794547288157", "sh-1794577993092": "sh-1794547287457"}
def _bqr_antes_da_figura(extra, linha):
    i = extra.find("<br><br><img")
    return (extra[:i] + "<br>" + linha + extra[i:]) if i >= 0 else (extra + ("<br>" if extra else "") + linha)
BQR_TEXTO = {
 "k-calculo": ['For <b>fructose 6-phosphate</b> ⇌ glucose 6-phosphate with equilibrium constant (K) = 1.97, the standard free energy change (−RT ln K) is about {{c1::−1.7 kJ/mol}}, with gas constant (R) × absolute temperature (T) ≈ 2.58 kJ/mol at body temperature (310 K)',
               'K above 1 gives a negative standard free energy change, so under standard conditions the reaction runs toward glucose 6-phosphate.<br>−2.58 × ln 1.97 = −2.58 × 0.68 ≈ −1.75 kJ/mol.'],
 "q-calculo": ['In a <b>cell</b> with 1.5 mM fructose 6-phosphate and 0.5 mM glucose 6-phosphate, the reaction quotient (Q) = [G6P]/[F6P] is {{c1::below}} the equilibrium constant (K, 1.97), so the free energy change is about {{c2::−4.6 kJ/mol}}',
               "ΔG = ΔG°' + RT ln Q = −1.75 + 2.58 × ln 0.33 = −1.75 − 2.83 ≈ −4.6 kJ/mol.<br>Q below K, so the reaction runs toward glucose 6-phosphate, more strongly than under standard conditions."],
 "rev27-01": [None, 'That pathway is the Krebs cycle.'],
 "celula-eletroquimica": [None, 'Example: Fe2+ + Cu2+ → Fe3+ + Cu+.'],
}
BQR_VERSO_MAIS = {
 "convergencia": 'Acetyl-CoA is the first compound common to the breakdown of carbohydrates, fats and proteins.',
 "combustao-lenta": 'The carbons leave as CO2 in the Krebs cycle and are exhaled; the hydrogens end in water.',
 "sinais-dh-ds": 'When ΔH and ΔS have the same sign, temperature decides, because TΔS grows with T.',
}
BQR_NOVOS = [
 au('bqr-interconversao', ORG('<b>Net conversion between fuels</b> in mammals:<br><br>- glucose → fatty acids: yes, through {{c1::acetyl-CoA}}<br>- fatty acids → glucose: no, only the {{c1::glycerol}} of fat gives glucose<br>- glucose → protein: only the {{c1::nonessential}} amino acids<br>- amino acids → glucose and fatty acids: yes, from their {{c1::carbon skeletons}}'),
    'V-pilar', A_, 'interconversão dos nutrientes (o que vira o quê)', 4, "Exercícios III Mapa II q3; P2 turma 93 3ª questão (a-f); Marzzoco",
    extra='Fatty acids give only acetyl-CoA, which cannot become pyruvate and brings no net oxaloacetate.<br>Essential amino acids and nitrogen must come from the diet.',
    itens=[], organizador=True,
    lacuna="quadro de comparação pedido pela revisão (F-20261114-CLAUDE-01): a prova pede as seis conversões com a via ou o motivo; AnKing só tem cards soltos de ácido graxo → glicose; " + LAC_,
    duplicacao_ok='ganho: quadro das conversões entre nutrientes da questão da P2; os associados da BQ17 dão o porquê de cada impossibilidade'),
 au('bqr-q-k', ORG('<b>Direction</b> of a reaction in the cell, comparing the reaction quotient (Q) with the equilibrium constant (K):<br><br>- Q < K: ΔG {{c1::negative}}, the reaction runs forward<br>- Q = K: ΔG zero, equilibrium<br>- Q > K: ΔG {{c1::positive}}, the reaction runs backward'),
    'V-pilar', A_, 'Q × K decide o sentido', 31, "P2 turma 93 1ª questão (b, c); lâminas de ΔG × ΔG°'",
    extra="ΔG = ΔG°' + RT ln Q and ΔG°' = −RT ln K, so ΔG = RT ln (Q/K).<br>Actual concentrations, not ΔG°', decide the direction in the cell.",
    itens=[], organizador=True,
    lacuna="quadro pedido pela revisão (F-20261114-CLAUDE-01): os MCAT dão só Q = K e Q < K, sem Q > K ('lista tem que ter tudo'); " + LAC_,
    duplicacao_ok='ganho: os três casos de Q × K com o sinal de ΔG; k-calculo e q-calculo aplicam à questão da prova'),
 sh(1794625914087, 'verde', A_, 'acetil-CoA sem oxaloacetato líquido (BQ17)', 4, "Mapa II q3; P2 turma 93 q3 (NEBLI UC01 BQ17, dona)", itens=['BL3', 'F4-7']),
 sh(1794625900566, 'azul', A_, 'PDH irreversível (BQ17)', 4, "P2 turma 93 q3 (NEBLI UC01 BQ17, dona)", itens=[]),
 sh(1791647352896, 'azul', A_, 'jejum prolongado: corpos cetônicos no cérebro', 66, "Exercícios III parte C q1e (NEBLI UC03 Integração I)", itens=[]),
 sh(1794621312967, 'azul', A_, 'oxidação da glicose espontânea mas lenta (BQ20)', 26, "lâmina 26; q-0338 (NEBLI UC01 BQ20, dona)", itens=[]),
 sh(1794621314545, 'azul', A_, 'estado de transição (BQ20)', 26, "NEBLI UC01 BQ20, dona", itens=[]),
 sh(1794624639802, 'azul', A_, 'PEP: tautomeria enol → ceto (BQ28)', 59, "lâmina 59 (NEBLI UC01 BQ28, dona)", itens=[]),
 sh(1794624644402, 'azul', A_, 'sistemas energéticos do músculo (BQ28)', 65, "Exercícios III C q1 (NEBLI UC01 BQ28, dona)", itens=[]),
 sh(1794547287457, 'azul', A_, 'NADH → O2: −220 kJ/mol (BQ18)', 90, "nota NEBLI viva (BQ18, dona)", itens=[]),
]
for _c in BQR_NOVOS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"})
_bqr_todos = {c["key"]: c for c in CARDS + BQR_NOVOS}
for _k, _suc in BQR_SUCESSOR.items():
    _alvo = _bqr_todos[_suc]
    _alvo["itens"] = list(dict.fromkeys(list(_alvo.get("itens", [])) + list(_bqr_todos[_k].get("itens", []))))
_bqr_todos["sh-1791647352896"]["itens"] = ["F4-8"]  # mesmo item da lista (Exercícios III, parte C q1) das associadas de jejum 1791647354421 e 1791647354671
for _c in CARDS:
    if _c["key"] in BQR_TEXTO:
        _t, _e = BQR_TEXTO[_c["key"]]
        if _t:
            _c["text"] = _t
            _f = next(iter(_c["flags"].values()))
            _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _t))}
        if _e: _c["extra"] = _e
    if _c["key"] in BQR_VERSO_MAIS:
        _c["extra"] = _bqr_antes_da_figura(_c.get("extra", ""), BQR_VERSO_MAIS[_c["key"]])
CARDS[:] = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
CARDS += finalizar(BQR_NOVOS, HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in BQR_RETIRAR]
ESCOPO["centrais"].append(["revisão Bioquímica UC01", "bqr-interconversao", "bqr-q-k"])
for _c in CARDS:
    if _c["key"] == "exemplos-sinal":
        _c["duplicacao_ok"] = "ganho: sinal de ΔG°' de reações concretas (hidrólise, síntese acoplada ao ATP); bqr-q-k é o sinal de ΔG pela relação Q × K"

# Formatação final independente (gate 12, F-20261114-CLAUDE-01): correções de forma, uma por chave.
FORMATACAO_FINAL_15 = {
 "combustao-lenta": [
  None,
  "Unlike a flame, the cell releases it in many small enzymatic steps and captures part of it as ATP.<br>The carbons leave as CO2 in the Krebs cycle and are exhaled, and the hydrogens end in water."
 ],
 "catab-anab": [
  "<div data-nebli-organizacao=\"true\"><b>Metabolism</b> has two faces:<br><br>- breaks nutrients down to CO2, H2O and NH3, making ATP and NADH: {{c1::catabolism}}<br>- builds macromolecules from precursors, spending ATP and NADPH: {{c1::anabolism}}</div>",
  "ATP, NADH, NADPH and FADH2 are the shared currency that links the two.<br><br><img src=\"bq27-s3.png\" style=\"width:100%;max-width:700px;height:auto\">"
 ],
 "entropia-glicose": [
  "<b>Glucose oxidation</b> (glucose + 6 O2 → 6 CO2 + 6 H2O) turns 7 molecules, one of them a solid, into 12 molecules of gas and liquid, so {{c1::entropy}} increases",
  "More molecules and freer states mean more disorder, so the entropy change (ΔS) is positive.<br><br><img src=\"bq27-s28.png\" style=\"width:100%;max-width:700px;height:auto\">"
 ],
 "temperatura-kelvin": [
  "In the <b>Gibbs equation</b> (ΔG = ΔH − TΔS), temperature must be in {{c1::kelvin}}, an absolute scale, because it measures the thermal energy that drives disorder",
  "T = °C + 273, so 37 °C is 310 K."
 ],
 "atp-meio": [
  "<b>ATP</b> receives phosphate from high-energy compounds such as phosphoenolpyruvate (PEP) and gives it to low-energy ones such as glucose because it sits in the {{c1::middle}} of the phosphate-transfer scale",
  None
 ],
 "fad": [
  None,
  "FAD is flavin adenine dinucleotide and FMN is flavin mononucleotide, which is FAD without the AMP part.<br><br><img src=\"bq27-s76.png\" style=\"width:100%;max-width:700px;height:auto\">"
 ],
 "aceptores": [
  None,
  "Reduced, they carry the electrons to the respiratory chain or to biosynthesis.<br>NAD+ is nicotinamide adenine dinucleotide, and FAD and FMN are flavin adenine dinucleotide and flavin mononucleotide."
 ]
}
for _c in CARDS:
    if _c["key"] in FORMATACAO_FINAL_15:
        _t, _e = FORMATACAO_FINAL_15[_c["key"]]
        if _t:
            _c["text"] = _t
            _f = next(iter(_c["flags"].values()))
            _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _t))}
        if _e: _c["extra"] = _e
