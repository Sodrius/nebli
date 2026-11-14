# Especificação — Hemoglobina I (UC01 P1, Bioquímica; lâminas em folhetos, Hb I = páginas 1 a 5). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
STRIP_IMG = {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq12-20261114a"
SHORT = "bq12"
LESSON = "2026-uc01-bioquimica-12-hemoglobina-i"
DECK = "NEBLI::UC01::P1::Bioquímica::12 Hemoglobina I"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 14/11/2026"
_FIG = ("1b", "2c", "2d", "3a", "3c", "3d", "4a", "4c", "5a", "5b")
MEDIA = {f"bq12-s{n}.png": f"img/bq12-s{n}.png" for n in _FIG}
IMG = lambda n: f'<img src="bq12-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (14/11/2026): palavra-chave em AnKing, AnKing-MCAT e Referências Externas (busca/anking.txt, 16 termos); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1473375535170, "Fe3+ liga muito menos O2 (AnKing): repete fe-ferroso e metemoglobina, e o Extra traz saturação de 85% (clínica); retirado pelo revisor"),
 (1558581904517, "Hb com 4 cadeias e heme (MCAT): repete quatro-subunidades e heme-porfirina"),
 (1473385257949, "CO desloca a curva à esquerda (AnKing): excesso de negrito; a relação entra por co-subunidades e co-paradoxo"),
 (1746200811301, "O2 induz T para R (MCAT): lacunas são letras soltas (T, R); a relação entra pelo AnKing taut/relaxed e pelo autoral o2-modulador"),
 (1554089858860, "cooperative binding (MCAT): lacuna longa; entra pelo autoral quarta-ligacao"),
 (1554094176747, "homotropic effector (MCAT): lacuna longa e fala de enzima; entra pelo autoral homotropica"),
 (1554093877892, "allosteric effector (MCAT): lacuna longa, enzima"),
 (1472426633744, "cinética alostérica sigmoide × Michaelis-Menten (AnKing): é das Enzimas"),
 (1555818537486, "Mb hiperbólica com um heme (MCAT): o porquê entra pelo autoral comunicacao"),
 (1555817822853, "P50 (MCAT): lacuna longa; entra pelo autoral p50"),
 (1473384994044, "Mb não é sigmoide (AnKing): resposta longa; entra pelo autoral comunicacao"),
 (1473385257949, "CO desloca a curva à esquerda (AnKing): excesso de negrito; a relação entra pelos cards co-subunidades e co-paradoxo"),
 (1478834033818, "heme = ferro + protoporfirina (AnKing 5-LowYield): repete o AnKing 1473375500147"),
 (1473375621493, "parâmetros da metemoglobinemia (AnKing): clínica (F-09)"),
 (1473385287565, "parâmetros da carboxiemoglobinemia (AnKing): clínica (F-09)"),
 (1487292580228, "pele vermelho-cereja na intoxicação por CO: clínica (F-09)"),
 (1473385014843, "efeito Bohr (AnKing): da Hemoglobina II (13)"),
 (1473385120151, "BPG liga as cadeias β (AnKing): da Hemoglobina II (13)"),
 (1473375653665, "HbF afinidade maior (AnKing): da Hemoglobina II (13)"),
 (1476665733378, "síntese do heme (AnKing): metabolismo de porfirinas, outra aula"),
]
FORA_DO_RECORTE = []
A_ = "A-bq12"
LAC_ = ("busquei em AnKing, AnKing-MCAT e Referências Externas por palavra (hemoglobin, myoglobin, heme, ferrous, methemoglobin, proximal histidine, cooperative binding, allosteric, taut, relaxed state, "
        "sigmoidal, dissociation constant, carbon monoxide, oxygen dissociation curve, Hill coefficient, P50; busca/anking.txt) e por significado (busca/semantica.jsonl); "
        "o que existe entrou como AnKing; nenhum card cobra esta relação do item")

CARDS = [
 # B1 Estrutura da Hb e do heme (folhetos 1 a 3)
 ak('quatro-subunidades', 1473375478702, 'A-aula', A_, 'Hb tem 4 subunidades', 1, "lâmina 1", itens=['L1b', 'L1a']),
 sh(1794628718842, 'azul', A_, 'subunidades unidas por ligações não covalentes', 1, "nota NEBLI viva (Bioquímica 08): a quaternária da Hb da lâmina 1", itens=['L1b']),
 ak('hba-a2b2', 1473375631091, 'A-aula', A_, 'HbA = 2 α + 2 β', 1, "lâmina 1", itens=['L1b']),
 au('dimeros', 'The <b>hemoglobin</b> tetramer is a pair of αβ dimers: the α1β1 contact is strong and barely changes, while the {{c1::α1β2}} contact is where the dimers shift when O2 binds', 'A-aula', A_, 'dímeros e interfaces', 2, "lâmina 2; Lehninger 5.1; resumo da turma",
    extra='Contacts between different chains are far more numerous than α-α or β-β contacts.<br>Mild urea splits the tetramer into αβ dimers, which stay intact.', itens=['L2a', 'F70-5'], lacuna=LAC_),
 ak('mb-um-heme', 1558621775129, 'A-aula', A_, 'Mb tem um heme', 2, "lâmina 2", itens=['L2b']),
 ak('mb-um-o2', 1473384972708, 'A-aula', A_, 'Mb liga um O2', 2, "lâmina 2", itens=['L2b', 'L2d']),
 au('prostetico', '<b>Heme</b> is a prosthetic group: the protein without it is the apoprotein, and the protein with it is the {{c1::holoprotein}}', 'A-aula', A_, 'apo × holoproteína', 2, "lâmina 2",
    extra='A prosthetic group is a non-protein part bound permanently to the protein and needed for its function.<br>Myoglobin and each hemoglobin subunit fold almost the same way around it.<br><br>' + IMG('1b'), itens=['L2b'], lacuna=LAC_),
 ak('heme-porfirina', 1473375500147, 'A-aula', A_, 'heme = porfirina com ferro', 2, "lâmina 2", itens=['L2c']),
 ak('fe-ferroso', 1473375503319, 'V-pilar', A_, 'Fe2+ na Hb', 2, "lâmina 2", itens=['L2c']),
 ak('metemoglobina', 1473375506777, 'A-aula', A_, 'Fe3+ = metemoglobina', 2, "lâmina 2; apostila", itens=['L2c', 'F1-3']),
 ak('rpe-98', 1473369344215, 'R-detalhe', A_, '98% do O2 vai ligado à Hb', 2, "lâmina 2; Lehninger 5.1 (seção First Aid Hemoglobin)", itens=['F70-1']),
 au('heme-porque', 'Oxygen is carried by <b>iron</b> held in heme because no amino acid side chain binds O2 reversibly, and free iron would form {{c1::reactive radicals}}', 'A-aula', A_, 'por que ferro preso no heme', 2, "lâmina 2; Lehninger 5.1",
    extra='O2 is poorly soluble in plasma, so a carrier is needed.<br>Inside the heme pocket the iron is shielded from damaging reactions.', itens=['F70-1'], lacuna=LAC_),
 au('cavidade-apolar', 'The <b>heme</b> sits in a pocket lined by {{c1::nonpolar}} residues, which lets its Fe2+ bind O2 without being oxidized to Fe3+', 'A-aula', A_, 'cavidade hidrofóbica protege o Fe2+', 2, "lâmina 2; resumo da turma; Marzzoco",
    extra='Water and other oxidants are kept away from the iron.<br>Without this protection, heme would turn into the ferric form, which cannot carry O2.<br><br>' + IMG('2c'), itens=['F63-1'], lacuna=LAC_),
 ak('o2-no-ferro', 1555813508444, 'A-aula', A_, 'O2 liga o ferro', 2, "lâmina 2", itens=['L2d']),
 au('histidinas', ORG('<b>Heme iron</b> and the two histidines around it:<br><br>- bonds the iron directly, below the ring: {{c1::proximal histidine}} (F8)<br>- hydrogen-bonds the bound O2, above the ring: {{c1::distal histidine}} (E7)'), 'V-pilar', A_, 'His proximal × distal', 2, "lâmina 2; P1 2020/2021 Q20; Liao",
    extra='Fe2+ makes six bonds: four to the porphyrin nitrogens, one to the proximal His and one to O2.<br>Each heme binds one O2, so hemoglobin binds four.<br><br>' + IMG('2d'), itens=['L2d', 'Q0329', 'F15-1', 'F14-1', 'F64-1'], lacuna=LAC_, organizador=True),
 au('fe-ligacoes', 'In bound <b>heme</b>, the two free positions of the Fe2+ above and below the ring are taken by the proximal histidine and by one {{c1::O2 molecule}}', 'V-prova', A_, 'as duas posições livres do Fe', 2, "lâmina 2; P1 2020/2021 Q20 (gabarito B); banco q-0329",
    extra='The other four positions are the porphyrin nitrogens in the plane of the ring.<br>The distal histidine does not bond the iron.', itens=['Q0329', 'F15-1', 'F14-1'], lacuna=LAC_),
 au('cor', '<b>Oxyhemoglobin</b> is bright red, as in arterial blood, while deoxyhemoglobin is {{c1::dark purple}}, as in venous blood', 'R-detalhe', A_, 'cor da oxi e da desoxi-Hb', 2, "lâmina 2; Aoyama; Lehninger 5.1",
    extra='Binding O2 changes the electronic state of the iron, and with it the color of heme.', itens=['F11-1'], lacuna=LAC_),
 sh(1791147086686, 'azul', A_, 'CO 200 a 250 vezes', 3, "nota NEBLI viva (UC03 Patologia 24): afinidade do CO da lâmina 3", itens=['L3a', 'F6-3']),
 au('co-distal', '<b>Free heme</b> binds CO about 20,000 times better than O2, but in a globin only about 200 times better, because the {{c1::distal histidine}} blocks the straight Fe-C-O line that CO prefers', 'A-aula', A_, 'His distal reduz a afinidade pelo CO', 3, "lâmina 3; Lehninger 5.1",
    extra='O2 binds the iron at an angle, which fits beside the distal histidine.<br>CO is forced off its straight line, so its binding weakens.<br><br>' + IMG('3a'), itens=['L3a', 'F70-2'], lacuna=LAC_),
 # B2 Ligação proteína-ligante (folheto 3)
 au('kd', 'For a protein binding a ligand, the <b>dissociation constant</b> (Kd) is free protein times free ligand divided by the concentration of the {{c1::complex}}', 'A-aula', A_, 'Kd do equilíbrio', 3, "lâmina 3; Lehninger 5.1",
    extra='P + L ⇌ PL, so Kd = [P][L]/[PL].<br>Binding is reversible, so free protein, free ligand and complex reach an equilibrium.<br>Ka, the association constant, is 1/Kd.', itens=['L3b'], lacuna=LAC_),
 au('theta', 'The <b>fraction of binding sites</b> occupied is one half when the free ligand concentration equals the {{c1::Kd}}', 'V-pilar', A_, 'θ e meia saturação', 3, "lâmina 3; Lehninger 5.1",
    extra='θ = [L] / ([L] + Kd), and the curve of θ against [L] is a hyperbola that approaches 1.<br>For 90% of the sites to be full, [L] must be nine times the Kd.<br><br>' + IMG('3c'), itens=['L3c', 'F70-3'], lacuna=LAC_),
 au('kd-afinidade', 'The {{c1::lower}} the <b>Kd</b> of a protein for a ligand, the higher its affinity, since less ligand is needed to fill half the sites', 'V-pilar', A_, 'Kd baixo = afinidade alta', 3, "lâmina 3; Lehninger 5.1; apostila",
    extra='A protein with Kd 10⁻⁹ M binds its ligand far more tightly than one with Kd 10⁻⁶ M.', itens=['F70-3'], lacuna=LAC_),
 au('p50', 'For O2, the <b>P50</b> is the partial pressure at which half of the {{c1::binding sites}} are occupied', 'A-aula', A_, 'P50', 3, "lâmina 3; Lehninger 5.1",
    extra='It plays the role of Kd for a gas, so θ = pO2 / (pO2 + P50).<br>A lower P50 means higher affinity, and myoglobin has a P50 of only about 0.26 kPa.', itens=['F70-4'], lacuna=LAC_),
 ak('mb-musculo', 1555818181001, 'A-aula', A_, 'Mb armazena O2 no músculo', 3, "lâmina 3; banco q-0347", itens=['Q0347', 'L3d']),
 ak('mb-afinidade', 1555818473087, 'A-aula', A_, 'Mb mais afim que Hb', 3, "lâmina 3; Marzzoco", itens=['F71-2', 'F6-2']),
 au('mb-transportador', '<b>Myoglobin</b> would be a poor O2 carrier because its affinity is so high that it stays nearly {{c1::saturated}} at tissue pO2 and releases little', 'V-pilar', A_, 'por que a Mb não transporta', 3, "lâmina 3; lista P1 q1; resumo da turma",
    extra='Between lung and tissue, hemoglobin delivers about 66% of the O2 it can carry and myoglobin would deliver only about 7%.<br>So myoglobin stores O2 in muscle instead.<br><br>' + IMG('3d'), itens=['L3d', 'F6-1', 'F63-3', 'F5-1'], lacuna=LAC_),
 au('mb-recebe', 'In a solution with both proteins at low pO2, O2 moves from hemoglobin to <b>myoglobin</b>, because myoglobin has the {{c1::higher affinity}} at every pO2', 'V-prova', A_, 'Mb recebe O2 da Hb', 3, "lâmina 3; lista P1 q2",
    extra='This is what happens between blood and working muscle.<br>Going from 10 to 4 kPa, hemoglobin gives up much of its O2 while myoglobin stays almost full.', itens=['F6-2', 'F6-1'], lacuna=LAC_),
 # B3 Transportador, T e R, alosteria e cooperatividade (folhetos 4 e 5)
 au('ideal', 'An ideal <b>O2 carrier</b> must bind O2 strongly in the lungs and weakly in the tissues, so its binding curve cannot be a single {{c1::hyperbola}}', 'V-pilar', A_, 'o transportador ideal', 4, "lâmina 4; Lehninger 5.1; apostila",
    extra='It needs high affinity at high pO2 and low affinity at low pO2.<br>A protein with a single fixed affinity cannot do both.<br>Hemoglobin solves it by changing shape, since affinity depends on shape.<br><br>' + IMG('4a'), itens=['L4a'], lacuna=LAC_),
 ak('taut-relaxed', 1473375666330, 'A-aula', A_, 'duas formas: tensa e relaxada', 4, "lâmina 4", itens=['L4b']),
 ak('taut-baixa', 1473375670335, 'A-aula', A_, 'tensa: baixa afinidade', 4, "lâmina 4", itens=['L4b']),
 ak('relaxed-alta', 1473375678641, 'A-aula', A_, 'relaxada: alta afinidade', 4, "lâmina 4", itens=['L4b']),
 ak('taut-tecidos', 1473375704144, 'A-aula', A_, 'tensa nos tecidos', 4, "lâmina 4", itens=['L4a']),
 ak('relaxed-pulmao', 1473375731135, 'A-aula', A_, 'relaxada no pulmão', 4, "lâmina 4", itens=['L4a']),
 au('t-pares-ionicos', 'The deoxygenated <b>tense state</b> of hemoglobin is held together by more {{c1::ion pairs}} (salt bridges), many at the α1β2 contact', 'A-aula', A_, 'o que estabiliza T', 4, "lâmina 4; Lehninger 5.1; compilado 2023 Q6",
    extra='Binding O2 breaks some of these ion pairs, and the structure relaxes into the relaxed state.<br>Without O2, T is the more stable form.', itens=['F70-6', 'F39-1'], lacuna=LAC_),
 ak('sigmoide-hiperbole', 1558623792338, 'A-aula', A_, 'Hb sigmoide, Mb hiperbólica', 4, "lâmina 4", itens=['L4c']),
 au('curva-entre', 'The <b>hemoglobin</b> O2 curve starts close to the curve of the tense state and ends close to the curve of the {{c1::relaxed state}}, which gives it its sigmoid shape', 'A-aula', A_, 'sigmoide entre as curvas de T e R', 4, "lâmina 4; Lehninger 5.1",
    extra='Each pure state alone would give a hyperbola.<br>As O2 binds, more molecules switch to the high-affinity form.<br><br>' + IMG('4c'), itens=['L4c'], lacuna=LAC_),
 au('o2-modulador', 'O2 is itself an <b>allosteric modulator</b> of hemoglobin, because its binding shifts the protein from the tense state to the relaxed state, a {{c1::homotropic}} effect', 'A-aula', A_, 'O2 modulador homotrópico', 4, "lâmina 4; Lehninger 5.1; lista P1 q4",
    extra='Homotropic means the modulator is the ligand itself.<br>In a heterotropic effect, such as H+ or BPG, the modulator is another molecule.', itens=['L4d', 'F70-10', 'F6-4'], lacuna=LAC_),
 au('alosteria', 'A protein is <b>allosteric</b> when a ligand binding at one site changes the binding at {{c1::another site}} by changing the protein’s shape', 'V-pilar', A_, 'definição de alosteria', 4, "lâmina 4; P1 2021; caderno P2",
    extra='Allosteric means other shapes.<br>H+ binds hemoglobin away from the heme and still lowers its affinity for O2.<br>Cooperativity is the case where the ligand affects its own other sites.', itens=['F12-1', 'F49-1', 'F6-4', 'L1a'], lacuna=LAC_),
 au('fe-plano', 'When O2 binds, the <b>iron</b> moves into the plane of the heme and pulls the proximal histidine with its helix, which shifts the {{c1::contacts between subunits}}', 'V-pilar', A_, 'o Fe entra no plano e puxa a hélice F', 5, "lâmina 5; resumo da turma; Lehninger 5.1; compilado 2023 Q6",
    extra='The helix pulled is helix F, which carries His F8.<br>In deoxyhemoglobin the iron sits slightly out of the plane and the ring is puckered.<br>With O2 the ring flattens, and the movement is passed to the α1β2 contact.<br><br>' + IMG('5a'), itens=['L5a', 'F63-2', 'F39-1'], lacuna=LAC_),
 au('dimeros-giram', 'In the change from tense to relaxed <b>hemoglobin</b>, each αβ dimer stays almost the same, but the two dimers {{c1::rotate}} about 15 degrees relative to each other', 'R-detalhe', A_, 'os dímeros giram', 5, "lâmina 5; resumo da turma; Lehninger 5.1",
    extra='The pocket between the two β chains narrows in the relaxed state.<br>Ion pairs at the α1β2 contact break and new ones form.', itens=['F63-4'], lacuna=LAC_),
 ak('cooperatividade', 1473382505498, 'V-pilar', A_, 'sigmoide = cooperatividade positiva', 5, "lâmina 5", itens=['L5b', 'L5c']),
 au('quarta-ligacao', 'In <b>hemoglobin</b>, the fourth O2 binds with much {{c1::higher}} affinity than the first, because each bound O2 pushes the other subunits toward the relaxed state', 'V-prova', A_, 'cada O2 facilita o seguinte', 5, "lâmina 5; compilado 2023 Q4; Marzzoco",
    extra='The first O2 binds weakly, to a subunit in the tense state.<br>By the last one, the molecule is already in the relaxed state.<br><br>' + IMG('5b'), itens=['L5b', 'L5c', 'F7-1', 'F71-1'], lacuna=LAC_),
 au('comunicacao', 'A <b>single-chain protein</b> with one binding site gives a hyperbolic curve even if it changes shape, because cooperativity needs {{c1::subunits}} that pass the change to each other', 'V-prova', A_, 'cooperatividade exige subunidades', 5, "lâmina 5; Lehninger 5.1; compostas q2; apostila",
    extra='Four independent monomers would also give a hyperbola.<br>This is why transport needs a tetramer and storage works with a monomer.', itens=['F70-7', 'F1-1', 'F17-1'], lacuna=LAC_),
 ak('mb-bpg', 1555818597563, 'A-aula', A_, 'BPG não afeta a Mb', 5, "lâmina 5; compostas respostas", itens=['F18-1']),
 au('preso-em-t', 'A hemoglobin locked in the <b>tense state</b> would give a hyperbolic curve of {{c1::low}} affinity and could not fill up in the lungs', 'A-aula', A_, 'Hb presa em T', 5, "lâmina 5; apostila",
    extra='Without the switch to R there is no cooperativity.<br>A hemoglobin locked in R would load well but release little in the tissues.', itens=['F1-2'], lacuna=LAC_),
 au('hill', 'The <b>Hill coefficient</b> measures cooperativity: 1 means none, above 1 means positive, and for hemoglobin it is about {{c1::3}}', 'R-detalhe', A_, 'coeficiente de Hill', 5, "lâmina 5; Lehninger 5.1",
    extra='It is always smaller than the number of sites, four in hemoglobin.<br>A value below 1 means negative cooperativity.', itens=['F70-8'], lacuna=LAC_),
 au('modelos', ORG('<b>Models of cooperativity</b>:<br><br>- the whole molecule switches between tense and relaxed at once: {{c1::concerted}}<br>- each subunit changes in turn and induces its neighbor: {{c1::sequential}}'), 'R-detalhe', A_, 'concertado × sequencial', 5, "lâmina 5; Lehninger 5.1; resumo da turma",
    extra='The concerted model is also called the MWC model.<br>The two are not exclusive, and the concerted one is the all-or-none limit of the sequential one.', itens=['F70-9'], lacuna=LAC_, organizador=True),
 ak('rpe-co-entrega', 1473385273967, 'A-aula', A_, 'CO diminui a entrega', 5, "lâmina 5; lista P1 q3 (seção B&B Hemoglobin)", itens=['F6-3']),
 ak('rpe-co-capacidade', 1473385280374, 'A-aula', A_, 'CO diminui a capacidade de ligar O2', 5, "lâmina 5; lista P1 q3 (seção First Aid Hemoglobin)", itens=['F6-3']),
 ak('co-subunidades', 1473385267297, 'A-aula', A_, 'CO aumenta a afinidade das outras', 5, "lâmina 5; lista P1 q3", itens=['F6-3', 'F2-1']),
 au('co-paradoxo', '<b>CO</b> bound to one or two hemes is worse than losing half the hemoglobin, because it locks the remaining subunits in the {{c1::relaxed state}}, so they load O2 in the lungs and barely release it', 'V-prova', A_, 'paradoxo do CO', 5, "lâmina 5; lista P1 q3",
    extra='A person with half the normal hemoglobin still delivers O2 normally per molecule.<br>With CO, the rest of each tetramer holds on to its O2.', itens=['F6-3', 'F2-1'], lacuna=LAC_),
 au('rev-terciaria', '<b>Myoglobin</b> and each chain of hemoglobin share very few identical amino acids, yet fold into a very similar {{c1::tertiary}} structure', 'A-aula', A_, 'mesma dobra terciária', 2, "lâmina 2; Lehninger 5.1; resumo da turma",
    extra='Both are built mostly of α-helices lettered A to H around a heme.<br>Substitutions are conservative, nonpolar for nonpolar in the interior, so the fold is kept.<br>Hemoglobin adds a quaternary level with four chains.', itens=['L2b'], lacuna=LAC_),
 au('rev-redutase', 'In red cells, <b>methemoglobin</b> forms by slow oxidation of the heme iron, and the iron is reduced back to Fe2+ by {{c1::cytochrome b5 reductase}}', 'R-detalhe', A_, 'metemoglobina redutase', 2, "lâmina 2; apostila",
    extra='The enzyme uses NADH, so red cells keep almost all their hemoglobin in the ferrous form that can bind O2.<br>Heme iron in the ferric form cannot carry O2.', itens=['F1-3'], lacuna=LAC_),
 au('rev-10a4', 'When pO2 falls from 10 to 4 kPa, <b>hemoglobin</b> at pH 7.4 loses about {{c1::half}} of its saturation, whereas myoglobin loses almost none', 'V-prova', A_, 'lista P1 q1: de 10 para 4 kPa', 3, "lâmina 3; lista P1 q1",
    extra='This range is the steep part of the sigmoid hemoglobin curve, so a small drop in pO2 unloads much O2.<br>Myoglobin is already near its plateau because its P50 is only about 0.26 kPa.', itens=['F6-1'], lacuna=LAC_),
 au('rev-globinas', ORG('<b>Main human globins</b>:<br><br>- single chain in muscle, high affinity, stores O2: {{c1::myoglobin}}<br>- four chains in red cells, sigmoid curve, carries O2: {{c1::hemoglobin}}'), 'A-aula', A_, 'Mb × Hb por estrutura e função', 3, "lâmina 3; banco q-0347; compostas q2",
    extra='Transport needs cooperativity, which needs subunits, and storage needs one high-affinity chain.<br>Swapped, myoglobin in blood would not release O2, and hemoglobin in muscle would not hold it at low pO2.', itens=['Q0347', 'F17-1'], lacuna=LAC_, organizador=True),
 ak('rev-plana', 1473384984006, 'A-aula', A_, 'curva plana entre 60 e 100 mmHg', 4, "lâmina 4", itens=['L4c']),
 au('rev-um-terco', 'In the lungs <b>hemoglobin</b> is about 96% saturated, and in the tissues the steep part of its sigmoid curve lets it release about {{c1::one third}} of the O2 it carries', 'R-detalhe', A_, 'quanto a Hb entrega em repouso', 4, "lâmina 4; Lehninger 5.1",
    extra='Venous blood returns about 64% saturated, so each 100 mL releases 6.5 mL of O2.<br>In exercise, with lower tissue pO2, the delivered fraction is much larger.', itens=['L4c', 'F63-3'], lacuna=LAC_),
 au('rev-equilibrio', '<b>Tense</b> and relaxed hemoglobin are in {{c1::equilibrium}}: O2 only shifts it, so the tense state can exist with O2 bound and the relaxed state without it', 'A-aula', A_, 'T e R em equilíbrio', 4, "lâmina 4; apostila; Lehninger 5.1",
    extra='Without O2 the tense state predominates, and with O2 the relaxed state predominates, but neither is exclusive.<br>Each O2 bound makes the relaxed state more likely.', itens=['L4b'], lacuna=LAC_),
 au('rev-t-para-r', 'When O2 binds, <b>hemoglobin</b> shifts from the low-affinity {{c1::tense}} state to the high-affinity {{c1::relaxed}} state', 'A-aula', A_, 'O2 leva de tense a relaxed', 4, "lâmina 4",
    extra='So O2 is an allosteric modulator of its own carrier.<br>In the lungs, where pO2 is high, the relaxed state wins, and in the tissues the tense state returns.', itens=['L4d'], lacuna=LAC_),
 au('rev-coop-alost', '<b>Cooperativity</b> is the case of allostery in which a ligand bound to one subunit changes the affinity of the other sites for {{c1::the same ligand}}', 'V-prova', A_, 'cooperatividade × alosteria', 4, "lâmina 4; lista P1 q4",
    extra='In hemoglobin, O2 on one subunit raises the affinity of the others for O2.<br>Every cooperative protein is allosteric, but not every allosteric protein is cooperative.', itens=['F6-4'], lacuna=LAC_),
 au('rev-interfaces', 'In <b>hemoglobin</b>, the contacts between subunits are held together mainly by {{c1::hydrophobic}} interactions', 'A-aula', A_, 'forças das interfaces', 2, "lâmina 2; Lehninger 5.1",
    extra='Hydrogen bonds and ion pairs also help.<br>Unlike chains, α with β, make far more contacts than like chains.', itens=['F70-5', 'L2a'], lacuna=LAC_),
 au('rev-hill-mm', 'The hyperbolic <b>Michaelis-Menten</b> equation cannot describe the sigmoid curve of hemoglobin, which is fitted by the {{c1::Hill}} equation', 'R-detalhe', A_, 'Hill × Michaelis-Menten', 5, "lâmina 5; apostila",
    extra='Its coefficient, the Hill coefficient, measures cooperativity.<br>It is 1 without cooperativity.', itens=['F70-8'], lacuna=LAC_),
]

CORRECOES = {"dimeros": ["In <b>hemoglobin</b>, oxygenation barely changes the contacts inside each αβ dimer, but it shifts the contact between the two dimers, the {{c1::α1β2}} interface", "The α1β1 contact has more than 30 residues and survives mild urea.<br>The α1β2 contact has only 19 residues, so it can slide when O2 binds."], "prostetico": ["<b>Heme</b> is a prosthetic group, so the protein without it is the {{c1::apoprotein}} and the protein with it is the {{c1::holoprotein}}", "A prosthetic group is a non-protein part bound permanently and needed for function.<br>Only the holoprotein can bind O2.<br>Myoglobin and each hemoglobin subunit fold almost the same way around heme.<br><br><img src=\"bq12-s1b.png\" style=\"width:100%;max-width:700px;height:auto\">"], "histidinas": ["<div data-nebli-organizacao=\"true\"><b>Heme iron</b> and the two histidines around it:<br><br>- His F8 binds the iron directly: {{c1::proximal}} histidine<br>- His E7 hydrogen-bonds the bound O2: {{c1::distal}} histidine</div>", "Fe2+ makes six bonds: four to the porphyrin nitrogens, one to the proximal His and one to O2.<br>Each heme binds one O2, so hemoglobin binds four.<br><br><img src=\"bq12-s2d.png\" style=\"width:100%;max-width:700px;height:auto\">"], "cor": ["Bright red <b>arterial blood</b> is rich in {{c1::oxyhemoglobin}}, and dark purple venous blood has more {{c1::deoxyhemoglobin}}", "Binding O2 changes the electronic state of the iron, and with it the color of heme.<br>Oxyhemoglobin is written HbO2 and deoxyhemoglobin is plain Hb."], "kd": ["When a protein binds a <b>ligand</b> reversibly, free protein times free ligand divided by the bound complex is the {{c1::dissociation constant}}", "Written Kd = [P][L]/[PL] for P + L ⇌ PL.<br>Binding is reversible, so free protein, free ligand and complex reach an equilibrium.<br>Ka, the association constant, is 1/Kd."], "theta": ["The <b>dissociation constant</b> (Kd) of a protein is the free ligand concentration at which {{c1::half}} of its binding sites are occupied", "θ = [L] / ([L] + Kd), a hyperbola that approaches 1.<br>For 90% of the sites to be full, [L] must be nine times the Kd.<br><br><img src=\"bq12-s3c.png\" style=\"width:100%;max-width:700px;height:auto\">"], "kd-afinidade": ["A protein whose <b>dissociation constant</b> (Kd) for a ligand is a thousand times smaller than another protein's binds that ligand with {{c1::higher}} affinity", "Kd is the ligand concentration that fills half the sites, so a smaller Kd means less ligand is needed.<br>Ka is 1/Kd, so these proteins have Ka of 10⁹ and 10⁶ M⁻¹."], "p50": ["The partial pressure of O2 at which half of the <b>binding sites</b> are occupied, the gas version of Kd, is the {{c1::P50}}", "θ = pO2 / (pO2 + P50).<br>A lower P50 means higher affinity, and myoglobin has a P50 of only about 0.26 kPa."], "mb-recebe": ["When hemoglobin and <b>myoglobin</b> share a solution at low pO2, myoglobin {{c1::receives}} O2 from hemoglobin, as it does in muscle", "Myoglobin has the higher affinity at every pO2, so O2 flows to it.<br>This is what happens between blood and working muscle."], "t-pares-ionicos": ["The deoxygenated <b>tense state</b> of hemoglobin is called tense because it is held together by more {{c1::ion pairs}}, many at the α1β2 contact", "Ion pairs are also called salt bridges.<br>Binding O2 breaks some of them, and the structure relaxes into the relaxed state.<br>Without O2, the tense state is the more stable one."], "curva-entre": ["<div data-nebli-organizacao=\"true\">The sigmoid <b>hemoglobin</b> curve follows each pure state in turn:<br><br>- at low pO2 it follows the curve of the {{c1::tense}} state<br>- at high pO2 it follows the curve of the {{c1::relaxed}} state</div>", "Each pure state alone would give a hyperbola.<br>As O2 binds, more molecules switch to the high-affinity form, so the curve bends upward.<br><br><img src=\"bq12-s4c.png\" style=\"width:100%;max-width:700px;height:auto\">"], "o2-modulador": ["An <b>allosteric modulator</b> that is the ligand itself, as O2 is for hemoglobin, acts in a {{c1::homotropic}} way, and one that is another molecule acts in a {{c1::heterotropic}} way", "O2 is a homotropic modulator because its binding shifts hemoglobin from the tense to the relaxed state.<br>H+ and BPG are heterotropic modulators."], "dimeros-giram": ["In the change from tense to relaxed <b>hemoglobin</b>, each αβ dimer barely changes, but the two dimers rotate by about {{c1::15 degrees}} relative to each other", "The pocket between the two β chains narrows in the relaxed state.<br>Ion pairs at the α1β2 contact break and new ones form."], "quarta-ligacao": ["In <b>hemoglobin</b>, the fourth O2 binds with much higher affinity than the first, because each bound O2 pushes the other subunits toward the {{c1::relaxed state}}", "The first O2 binds weakly, to a subunit in the tense state.<br>By the last one, the molecule is already in the relaxed state.<br><br><img src=\"bq12-s5b.png\" style=\"width:100%;max-width:700px;height:auto\">"], "comunicacao": ["A <b>protein</b> with one binding site gives a {{c1::hyperbolic}} curve even if it changes shape, because cooperativity needs several subunits that pass the change to each other", "Four independent monomers would also give a hyperbola.<br>This is why transport needs a tetramer and storage works with a monomer."], "preso-em-t": ["A mutant <b>hemoglobin</b> that cannot leave the {{c1::tense}} state would give a hyperbolic curve of low affinity and could not fill up in the lungs", "Without the switch to the relaxed state there is no cooperativity.<br>A hemoglobin locked in the relaxed state would load well but release little in the tissues."]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True

# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01; revisao-bioquimica-uc01-2026-11-14/aplicado-bq12.json): chaves bqr-
BQR_RETIRAR = {"p50", "mb-um-heme", "relaxed-alta", "relaxed-pulmao", "rpe-co-entrega", "rev-hill-mm", "sh-1794628718842"}  # sh-1794628718842: nota retirada na 08 (aplicador bq04–09); só sai a associação  # motivos em retirado-motivos.json
_it = {c["key"]: c.get("itens", []) for c in CARDS}
CARDS[:] = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
RPE_ = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
CARDS += [
 ak('bqr-p50', 1473384976677, 'A-aula', A_, 'P50', 3, "lâmina 3; compilado 2023 Q7", itens=_it["p50"],
    extra_add="It is the gas version of Kd, so a lower P50 means higher affinity.<br>Myoglobin has a P50 of only about 0.26 kPa (about 2 mmHg)."),
 au('bqr-coop-passos', ORGD('<b>Cooperativity in hemoglobin</b>: how one bound O2 raises the affinity of the other hemes, in order:<br><br>- the iron moves into the {{c1::heme plane}}<br>- it pulls the {{c1::proximal histidine}} and its helix<br>- ion pairs at the {{c1::α1β2}} contact break<br>- the other subunits shift to the {{c1::relaxed}} state'), 'A-aula', A_, 'a cadeia da cooperatividade em ordem', 5, "lâmina 5; resumo de veterano (Aula 7); Marzzoco cap. 3; compilado 2023 Q4",
    extra='Myoglobin has no subunit contact to pass the signal, so its curve stays hyperbolic.', itens=list(dict.fromkeys(_it["fe-plano"] + ['L5b'])), lacuna=RPE_, organizador=True,
    duplicacao_ok='ganho: o quadro junta em ordem os passos que fe-plano, histidinas, dimeros e quarta-ligacao ensinam soltos'),
]
for _c in CARDS:
    if _c["key"] == "hill":
        _c["itens"] = list(dict.fromkeys(_c["itens"] + _it["rev-hill-mm"]))
    if _c["key"] == "taut-baixa":
        _c["extra_add"] = "The relaxed state binds O2 about 300 times more tightly."
    if _c["key"] == "prostetico":
        _c["extra"] = _c["extra"].replace("Only the holoprotein can bind O2.<br>", "Only the holoprotein can bind O2.<br>So hemoglobin is a conjugated protein, and a metalloprotein because heme holds Fe2+.<br>")
    if _c["key"] == "co-paradoxo":
        _c["extra"] += "<br>The curve of the remaining hemoglobin therefore shifts to the left."
    if _c["key"] == "quarta-ligacao":
        _c["extra"] = _c["extra"].replace("By the last one, the molecule is already in the relaxed state.", "By the last one, the molecule is already in the relaxed state.<br>The fourth O2 binds about 300 times more readily than the first.")
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha da aula acrescentada ao Extra sem apagar o original"} for k in ("bqr-p50", "taut-baixa")})
next(c for c in CARDS if c["key"] == "bqr-p50")["text"] = 'The {{c1::P<sub>50</sub>}} of the <u>oxygen-Hb dissociation curve</u> is the <b>Po<sub>2</sub></b> at which hemoglobin is 50% saturated'
REESCRITA_MOTIVOS["bqr-p50"]["Text"] = "negrito tirado de volta da lacuna e da frase inteira, deixado só em Po2 (gate 7, MODELOS C1); texto igual"

finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"rpe-co-capacidade": "ganho: CO tira capacidade de ligar O2, não a entrega", "mb-afinidade": "ganho: Mb × Hb, não a leitura do Kd", "rev-10a4": "ganho: a pergunta da lista com pO2 de 10 a 4 kPa, não a definição do Kd", "rev-t-para-r": "ganho: o O2 induz a passagem de tense para relaxed, não a forma da curva", "quarta-ligacao": "ganho: afinidade crescente dentro da Hb (cooperatividade), não Mb × Hb", "co-paradoxo": "ganho: o CO trava as subunidades restantes em R, não a forma da curva"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq12-s1b.png": "lâmina 1: Hb α2β2 com as hélices A a H e os quatro hemes", "bq12-s2c.png": "lâmina 2: protoporfirina IX com Fe2+ e o aviso de que Fe3+ não liga O2", "bq12-s2d.png": "lâmina 2: vizinhança do heme com His F8 proximal, His E7 distal, Val E11 e Phe CD1", "bq12-s3a.png": "lâmina 3: O2 liga o Fe inclinado e CO em linha reta", "bq12-s3c.png": "lâmina 3: curva hiperbólica de θ com Kd na meia saturação", "bq12-s3d.png": "lâmina 3: Mb como transportador, pouca entrega entre pulmão e tecido", "bq12-s4a.png": "lâmina 4: transportador ideal passando de baixa a alta afinidade", "bq12-s4c.png": "lâmina 4: curva da Hb entre as curvas dos estados T e R", "bq12-s5a.png": "lâmina 5: Fe entra no plano e puxa His F8 e a hélice F (T para R)", "bq12-s5b.png": "lâmina 5: comportamento alostérico, cada O2 facilita o seguinte"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "estrutura da Hb e do heme, ligação proteína-ligante (Kd, θ), Mb × Hb e a Hb como proteína alostérica cooperativa (T, R, sigmoide)", "centrais": [["hemoglobina-i", "rev-10a4", "rev-coop-alost", "fe-ferroso", "histidinas", "fe-ligacoes", "theta", "kd-afinidade", "mb-transportador", "mb-recebe", "ideal", "alosteria", "fe-plano", "cooperatividade", "quarta-ligacao", "comunicacao", "co-paradoxo"]], "exemplos": ["cor", "dimeros-giram", "hill", "modelos"], "outras_aulas": ["moduladores H+, BPG, CO2, temperatura, HbF e HbS (13 Hemoglobina II)", "enzimas alostéricas (Enzimas II)", "síntese do heme (metabolismo)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
from nebli.spec_lib import _call as _ac
_srcs = {c["src"]: c for c in CARDS if c["kind"] == "text"}
for _n in _ac("notesInfo", notes=list(_srcs)):
    _t = _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|strong|em)>", "", m.group(2)) + "}}", _t, flags=_re.S)
    if _novo != _t:
        _c = _srcs[_n["noteId"]]
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "formatação tirada de dentro da lacuna (gate 7); texto igual"
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"})
for _c in CARDS:
    if _c["kind"] == "text":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).setdefault("Extra", "crédito ou figura pequena retirados de baixo da figura (MODELOS C5, gate 8); conteúdo igual")
        REESCRITA_MOTIVOS[_c["key"]].setdefault("Text", "formatação tirada de dentro da lacuna (gate 7); texto igual")

# lacuna do AnKing encurtada (gate 7: até 3 palavras): o íon sai da lacuna e fica entre parênteses; texto igual
for _n in _ac("notesInfo", notes=[1473375503319, 1473375506777]):
    _c = _srcs[_n["noteId"]]
    _t = _c.get("text") or _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"\{\{c1::\s*(ferrous|ferric) \((Fe\s*<sup>[23]\+</sup>)\)\s*\}\}", lambda m: "{{c1::" + m.group(1) + "}} (" + m.group(2) + ")", _t)
    if _novo != _t:
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "lacuna encurtada para o nome (ferrous/ferric), com o íon entre parênteses fora dela (gate 7); conteúdo igual"

# conferência de fim de UC (14/11): correções de formatação do revisor independente e limpeza de clínica
FIMUC = {"rev-interfaces": [None, "Hydrogen bonds and ion pairs also help.<br>Contacts between different chains, such as α with β, are far more numerous than between like chains."], "theta": [None, "θ, the fraction of sites occupied, equals [L] / ([L] + Kd), a hyperbola that approaches 1.<br>For 90% of the sites to be full, [L] must be nine times the Kd.<br><br><img src=\"bq12-s3c.png\" style=\"width:100%;max-width:700px;height:auto\">"], "p50": [None, "The fraction of sites occupied is θ = pO2 / (pO2 + P50).<br>A lower P50 means higher affinity, and myoglobin has a P50 of only about 0.26 kPa."], "mb-transportador": [None, "From the lungs (100 torr) to an active tissue (20 torr), hemoglobin delivers about two thirds of its O2 and myoglobin only about 7%.<br>At rest, tissue pO2 is higher and hemoglobin releases about one third.<br>So myoglobin stores O2 in muscle instead.<br><br><img src=\"bq12-s3d.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c["key"] in FIMUC:
        _t, _x = FIMUC[_c["key"]]
        if _t:
            _c["text"] = ORG(_t[4:]) if _t.startswith("ORG:") else _t
            if _t.startswith("ORG:"): _c["organizador"] = True
        if _x is not None: _c["extra"] = _x

# bloco anexado ao spec: tira do Extra de cópias AnKing as linhas clínicas/erradas apontadas na conferência de fim de UC (F-09)
LIMPA_EXTRA = {"rpe-co-entrega": [["<br><div>- In carbon monoxide poisoning.*?</div>"], "linha clínica do verso retirada na conferência de fim de UC (F-20261113-CLAUDE-09: sem clínica na UC01); resto igual"]}
for _c in CARDS:
    if _c["key"] in LIMPA_EXTRA and _c["kind"] == "text":
        _base = _ac("notesInfo", notes=[_c["src"]])[0]["fields"].get("Extra", {}).get("value", "")
        _novo = _base
        for _pad in LIMPA_EXTRA[_c["key"]][0]:
            _novo = _re.sub(_pad, "", _novo, flags=_re.S | _re.I)
        if _novo != _base:
            _novo = _re.sub(r"(?:<br>\s*)*<(?:i|em)[^>]*>(?:(?!</(?:i|em)>).)*?(?:licensed|[Cc]redit)(?:(?!</(?:i|em)>).)*?</(?:i|em)>(?:</span>|</i>)*", "", _novo, flags=_re.S)
            for _f in STRIP_IMG.get(_c["key"], []):
                _novo = _re.sub(r'<img[^>]*src="%s"[^>]*>' % _re.escape(_f), "", _novo)
            _c["extra"] = _novo
            REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = LIMPA_EXTRA[_c["key"]][1]
