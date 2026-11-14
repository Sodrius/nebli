# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"sh-1791647351446": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647351321": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794547286257": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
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
EXCLUIDOS = []  # (nid, motivo) de candidatos lidos e recusados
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
 ak('ak-deltaU', 1554147575293, 'A-aula', A_, 'ΔU = q − w', 13, "lâmina 13", origin='AnKing-MCAT', itens=['L13']),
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
 ak('ak-dg-energia', 1472426481431, 'A-aula', A_, 'ΔG > 0 precisa de energia', 30, "lâmina 30", itens=['L30']),
 ak('ak-exergonica', 1554078518047, 'A-aula', A_, 'exergônica libera', 32, "lâmina 32", origin='AnKing-MCAT', itens=['L32']),
 ak('ak-endergonica', 1554078642642, 'A-aula', A_, 'endergônica requer', 32, "lâmina 32", origin='AnKing-MCAT', itens=['L32']),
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
 au('k-grande', 'An equilibrium constant (K) of 140 000 for <b>sucrose hydrolysis</b> means ΔG°\' is strongly negative, so the reaction is {{c1::spontaneous}} if started with sucrose and ends almost all as glucose + fructose', 'V-prova', A_, 'K grande', 33, "q-0142 (P1 2020 e caderno)",
    extra='It does reach equilibrium; it is just far toward the products.', itens=['Q0142', 'F12-1', 'F13-1', 'F48-1', 'F73-1'], lacuna=LAC_),
 au('k-temperatura', 'The <b>equilibrium constant</b> (K) changes only with {{c1::temperature}}: adding sucrose shifts the amounts, not K', 'A-aula', A_, 'K só muda com T', 33, "q-0142 (D); P1 2021 resolvida",
    extra='Concentrations change ΔG, not ΔG°\' or K.', itens=['F14-1', 'Q0142'], lacuna=LAC_),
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
 au('e-afinidade', 'The more positive a pair\'s standard <b>reduction potential</b>, the greater its {{c1::affinity}} for electrons, so electrons flow spontaneously toward the pair with the higher value', 'V-pilar', A_, 'E°\' = afinidade por elétrons', 73, "lâminas 73, 81 e 91",
    extra='ΔE°\' = E°\' of the oxidant − E°\' of the reductant: pyruvate + NADH has ΔE°\' = −0.19 − (−0.32) = +0.13 V.', itens=['L73', 'L81', 'L72', 'L74'], lacuna=LAC_),
 ak('ak-dg-nfe', 1560029331994, 'V-pilar', A_, 'ΔG° = −nFE°', 71, "lâminas 71 e 83", origin='AnKing-MCAT', itens=['L71', 'L83']),
 au('nernst', 'The standard <b>reduction potential</b> is measured with oxidized and reduced forms at 1 M and pH 7; at other concentrations the actual potential depends on their {{c1::ratio}} (Nernst equation)', 'R-detalhe', A_, 'Nernst', 80, "lâmina 80",
    extra='E = E°\' + (2.3RT/nF) log [oxidized]/[reduced].', itens=['L80'], lacuna=LAC_),
 au('nadh-o2', 'Passing two electrons from <b>NADH</b> (−0.32 V) to O2 (+0.82 V), a 1.14 V difference, gives ΔG°\' = −2 × Faraday × 1.14 V ≈ {{c1::−220}} kJ/mol, several times the ~31 kJ/mol needed for one ATP', 'V-prova', A_, 'NADH → O2: −220 kJ/mol', 90, "lâminas 90, 72 e 74",
    extra='The cell captures this in steps instead of releasing it at once.', itens=['L90', 'L72', 'L74', 'L83'], lacuna=LAC_),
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
 ak('ak-niacina', 1476583449997, 'R-detalhe', A_, 'niacina no NAD', 82, "lâmina 82", itens=['L82']),
 au('formas-eletrons', ORG('<b>Redox transfers</b> by form:<br><br>- Fe2+ to Cu2+: as single {{c1::electrons}}<br>- AH2 → A: as hydrogen {{c1::atoms}}<br>- NAD+ → NADH: as a {{c1::hydride ion}}<br>- R-CH3 + ½ O2: directly to oxygen'), 'A-aula', A_, 'formas de transferir elétrons', 88, "lâmina 88",
    extra='In each, the donor is oxidized and the acceptor reduced.', itens=['L88'], organizador=True, lacuna=LAC_),
 au('cadeia', 'In <b>aerobes</b>, reduced coenzymes are reoxidized by passing electrons through carriers in order of increasing {{c1::reduction potential}} until O2, which becomes water', 'V-pilar', A_, 'cadeia de transporte', 91, "lâminas 89 e 91; resumo P2",
    extra='The energy released is stored as a proton gradient, later used to make ATP.', itens=['L89', 'L91', 'F44-1'], lacuna=LAC_),
 sh(1794547286257, 'azul', A_, 'O2 aceptor final', 89, "nota NEBLI viva: lâmina 89", itens=['L89']),
 au('complexos', 'The electron carriers of the inner <b>mitochondrial membrane</b> form four complexes, plus two mobile carriers outside them: coenzyme Q and {{c1::cytochrome c}}', 'R-detalhe', A_, 'quatro complexos', 92, "lâmina 92",
    extra='Their organization in the membrane makes electron transfer efficient.', itens=['L92'], lacuna=LAC_),
 au('mapa-dieta', '<b>Mammals</b> cannot make glucose from fatty acids because the two carbons of acetyl-CoA leave as {{c1::2 CO2}} in the Krebs cycle, with no net oxaloacetate', 'A-aula', A_, 'ácido graxo não vira glicose', 4, "lista IQUSP (Mapa II); Marzzoco cap. 8; P2 turma 93 e P3 (dietas)",
    extra='Protein can give glucose and fatty acids; glucose cannot give protein, since it lacks routes to several amino acids.', itens=['BL3', 'F4-7', 'F44-3', 'F46-2', 'F60-1'], lacuna=LAC_),
 au('dieta-proteina', 'Fed a single macronutrient, an <b>animal</b> survives only on {{c1::protein}}, the one that can give rise to the other two', 'A-aula', A_, 'só proteína basta', 4, "P2 turma 93 e P3 (dietas); Marzzoco cap. 8",
    extra='Organisms store carbohydrate and fat, but not protein.', itens=['F46-2', 'F60-1', 'F44-3'], lacuna=LAC_),
]

finalizar(CARDS, HERE, BUSCA)

_FIX = {'ak-entalpia': '<b>Enthalpy</b> (H) measures the {{c2::potential energy}} of a system, stored in {{c1::intermolecular attractions}} and {{c1::chemical bonds}}', 'ak-estado': "<b>State functions</b> depend only on a system's {{c1::current state}}, not on the path taken to reach it", 'ak-gibbs-combina': "{{c1::Gibbs free energy}} combines {{c2::enthalpy}} and {{c2::entropy}} into one <b>value</b> that predicts a reaction's {{c3::spontaneity}}", 'ak-gibbs-eq': 'The <b>Gibbs free energy</b> change as a function of enthalpy, entropy and temperature: ΔG = {{c1::ΔH − TΔS}}', 'ak-dg-energia': 'If <b>ΔG</b> for a reaction is {{c1::greater}} than zero, energy must be added for the reaction to occur', 'ak-hs-1': 'If a reaction has {{c2::negative}} ΔH and {{c2::positive}} ΔS, it is {{c1::spontaneous}} at {{c1::all}} <b>temperatures</b>', 'ak-hs-2': 'If a reaction has {{c2::positive}} ΔH and {{c2::negative}} ΔS, it is {{c1::non-spontaneous}} at {{c1::all}} <b>temperatures</b>', 'ak-hs-3': 'If a reaction has {{c2::negative}} ΔH and {{c2::negative}} ΔS, it is {{c1::spontaneous}} at {{c1::low}} <b>temperatures</b>', 'ak-hs-4': 'If a reaction has {{c2::positive}} ΔH and {{c2::positive}} ΔS, it is {{c1::spontaneous}} at {{c1::high}} <b>temperatures</b>', 'ak-dg-q': '<b>Free energy</b> with the reaction quotient (Q): ΔG = ΔG° + {{c1::RT ln Q}}', 'ak-dg-k': '<b>Standard free energy</b> from the equilibrium constant (K): ΔG° = {{c1::−RT ln K}}', 'ak-motor': '{{c1::Motor proteins}} convert {{c2::chemical energy}} into {{c2::mechanical work}} through <b>ATP</b> {{c3::hydrolysis}}', 'ak-creatina-mcat': 'In {{c3::muscles}}, {{c1::creatine phosphate}} is the <b>phosphate source</b> added to {{c2::ADP}}, forming {{c2::ATP}}', 'ak-anaerobico': 'What is the dominant <b>metabolic pathway</b> during the first minute of strenuous exercise?<br><br>{{c1::Anaerobic metabolism}}', 'ak-aerobico': 'What is the major source of energy after a few <b>minutes of exercise</b>?<br><br>{{c1::Aerobic metabolism}}', 'ak-redox': 'A {{c1::redox}} reaction <b>transfers</b> {{c3::electrons}} from the substance being {{c2::oxidized}} to the substance being {{c2::reduced}}', 'ak-oxidado': 'In <b>redox</b> reactions, the {{c1::oxidized}} molecule {{c2::loses}} electrons and its oxidation number {{c2::increases}}', 'ak-reduzido': 'In <b>redox</b> reactions, the {{c1::reduced}} molecule {{c2::gains}} electrons and its oxidation number {{c2::decreases}}', 'ak-oxidante': 'An {{c2::oxidizing}} <b>agent</b> {{c1::accepts}} electrons and is {{c1::reduced}} in the process', 'ak-redutor': 'A {{c2::reducing}} <b>agent</b> {{c1::donates}} electrons and is {{c1::oxidized}} in the process', 'ak-pot-reducao': "{{c1::Reduction potential}} measures a species' tendency to {{c2::gain electrons}} and be <b>reduced</b>", 'ak-pot-padrao': "The {{c1::standard reduction potential}} is a species' <b>tendency</b> to be {{c2::reduced}}, measured in {{c3::volts}} at standard conditions", 'ak-niacina': '<b>Vitamin B3</b> (niacin) is a constituent of {{c2::NAD+}} and {{c2::NADP+}}', 'ak-nad-catab': '<b>NAD+</b> is generally used as an electron carrier in {{c1::catabolic}} processes', 'ak-nadph-anab': '<b>NADPH</b> is generally used as an electron carrier in {{c1::anabolic}} processes'}
for _k, _v in _FIX.items():
    next(c for c in CARDS if c["key"] == _k)["text"] = _v
    REESCRITA_MOTIVOS.setdefault(_k, {})["Text"] = "formatação tirada de dentro das lacunas, lacuna encurtada para até 3 palavras e fórmula em texto (MODELOS B3 e C1); sentido igual"
IMG_FLUIDO = True
REESCRITA_MOTIVOS.setdefault('ak-anaerobico', {})['Extra'] = 'quebra de linha final removida na limpeza do Extra; tabela igual'

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"acoplamento": "ganho: o ATP torna negativa a fosforilação da glicose; q-calculo é o sinal de ΔG pela razão Q/K", "ak-carregadores": "ganho: NADH, NADPH e FADH2 carregam elétrons; celula-eletroquimica é corrente de elétrons", "ak-entropia": "ganho: definição de entropia; segunda-lei é o aumento no universo", "entropia-glicose": "ganho: ΔS > 0 contado na oxidação da glicose", "energia-util": "ganho: ΔG como trabalho útil; energia-trabalho define energia", "k-grande": "ganho: K = 140 000 → espontânea; entalpia-nao-define é sobre ΔH", "k-temperatura": "ganho: K só muda com a temperatura; no celula-nao-usa-calor é a célula isotérmica", "celula-nao-usa-calor": "ganho: célula não usa calor; k-temperatura é a dependência de K", "primeira-lei": "ganho: 1ª lei; outros cards com resposta isolada são de outro conceito"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq27-s3.png": "lâmina 3: catabolismo × anabolismo ligados por ATP, NADH, NADPH, FADH2", "bq27-s4.png": "lâmina 4: catabolismo convergente para acetil-CoA, anabolismo divergente e via cíclica", "bq27-s28.png": "lâmina 28: 7 moléculas → 12 na oxidação da glicose, ΔS > 0", "bq27-s36.png": "lâmina 36: reação endergônica acoplada à hidrólise do ATP (glicose → G6P)", "bq27-s39.png": "lâmina 39 recortada: hexoquinase com Mg2+ fosforilando o C6 da glicose", "bq27-s44.png": "lâmina 44 recortada sem número de página: ATP com ligações fosfoanidrido e fosfoéster, ADP, AMP e adenosina", "bq27-s51.png": "lâmina 51: ATP com ligações anidrido (alta energia) e éster (baixa)", "bq27-s57.png": "lâmina 57: alta energia de ativação mantém o ATP estável", "bq27-s59.png": "lâmina 59: hidrólise do PEP e tautomerização enol → ceto do piruvato", "bq27-s61.png": "lâmina 61: hidrólise da fosfocreatina e ressonância da creatina", "bq27-s64.png": "lâmina 64: escala de energia de hidrólise, ATP no meio", "bq27-s75.png": "lâmina 75: NAD+ recebe hidreto no anel de nicotinamida", "bq27-s76.png": "lâmina 76: FAD/FMN recebem dois H no anel isoaloxazina, via semiquinona"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "introdução ao metabolismo: catabolismo × anabolismo, termodinâmica (ΔG = ΔH − TΔS, ΔG°' × ΔG, K), acoplamento, ATP e compostos ricos em energia, fontes de energia do músculo, redox e coenzimas", "centrais": [["metabolismo", "catab-anab", "convergencia", "aberto-longe-equilibrio"], ["leis", "primeira-lei", "segunda-lei", "vida-segunda-lei", "espontaneo", "glicose-lenta"], ["gibbs", "ak-gibbs-eq", "ak-dg-menor", "dg-padrao-real", "ak-dg-q", "ak-dg-k", "enzima-nao-muda-dg", "sinais-dh-ds", "k-grande", "k-calculo", "q-calculo"], ["acoplamento", "acoplamento", "aditivo"], ["atp", "ciclo-atp", "atp-estrutura", "atp-por-que", "atp-estavel", "atp-meio", "fosfocreatina"], ["redox", "ak-redox", "e-afinidade", "ak-dg-nfe", "aceptores", "nad-hidreto", "cadeia", "nadh-o2"]], "exemplos": ["musculo-fontes", "tipos-reacao"], "outras_aulas": ["glicólise, Krebs e cadeia respiratória em detalhe: próximas aulas", "interconversão completa de nutrientes: gliconeogênese/integração"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
