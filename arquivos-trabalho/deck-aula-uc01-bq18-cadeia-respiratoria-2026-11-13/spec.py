# Especificação — 18 Cadeia respiratória (UC01 P3, Bioquímica; 68 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
_SH = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bq18-20261113a"
SHORT = "bq18"
LESSON = "2026-uc01-bioquimica-18-cadeia-respiratoria"
DECK = "NEBLI::UC01::P3::Bioquímica::18 Cadeia respiratória"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 13/11/2026"
_FIG = (15, 23, 43, 26, 30, 37, 42, 45, 48, 51, 52, 63, 64, 65, 67, 68)
MEDIA = {f"bq18-s{n}.png": f"img/bq18-s{n}.png" for n in _FIG}
IMG = lambda n: f'<img src="bq18-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (13/11/2026): palavra-chave em AnKing e Referências Externas (busca/anking.txt, 28 consultas); palavra no NEBLI vivo "
         "(UC03 P1 lesão celular: ROS, SOD, catalase; UC03 P2: UCP1; UC01 BC03: membrana interna). ")
EXCLUIDOS = [(n, 'antídoto ou sinal clínico do cianeto: conduta/clínica fora da aula de processo (MEMORY §2)') for n in (1473375565346, 1474253541066, 1474253549040, 1474253553494, 1475891012479, 1473375550384)]
FORA_DO_RECORTE = []
A_ = "A-bq18"
LAC_ = ("busquei em AnKing, AnKing-MCAT e Referências Externas (electron transport, complex I–IV, ubiquinone, cytochrome c, Q cycle, rotenone, antimycin, "
        "oligomycin, uncoupler, dinitrophenol, UCP1, ATP synthase, proton gradient, chemiosmotic, shuttle, malate-aspartate, glycerol-3-phosphate, reduction potential, "
        "superoxide, malonate, translocase, oxidative phosphorylation) e no NEBLI vivo por palavra; nenhum card cobra esta relação do item")
ORGD = lambda s: '<div data-nebli-organizacao="true">' + s + '</div>'

CARDS = [
 # B1 — óxido-redução e energia
 au('mito-numero', 'A typical <b>eukaryotic cell</b> has about {{c1::2,000}} mitochondria, each roughly the size of a bacterium, together filling one-fifth of the cell volume', 'R-detalhe', A_, 'número e tamanho das mitocôndrias', 2, "lâmina 2",
    extra='Cells with high energy demand, such as heart muscle, have more mitochondria and more cristae.', itens=['L2'], lacuna=LAC_),
 sh(1794524859154, 'azul', A_, 'membrana interna rica em proteína', 3, "lâmina 3 (NEBLI UC01 BC03)", itens=['L3']),
 ak('o2-aceptor', 1556766628503, 'V-pilar', A_, 'O2 aceptor final', 5, "lâminas 4 e 5", origin='AnKing-MCAT', itens=['L5', 'L4'],
    extra_add='O2 takes 4 electrons and 4 H+ to form 2 H2O, releasing a large amount of energy.'),
 au('fluxo-e', 'Electrons flow spontaneously toward the redox pair with the more {{c1::positive}} reduction potential (E0\'), because the larger the gap, the more free energy is released (<b>ΔG0\' = −nFΔE0\'</b>)', 'V-pilar', A_, 'sentido do fluxo e ΔG', 8, "lâminas 8 e 10",
    extra='Reduction potential measures a pair\'s tendency to gain electrons; one pair is oxidized as the other is reduced.<br>ΔE0\' = E0\'(oxidant) − E0\'(reductant); for pyruvate + NADH → lactate it is +0.13 V.', itens=['L8', 'L10', 'L6', 'L7'], lacuna=LAC_),
 au('e-padrao', 'The {{c1::standard}} reduction potential (E0\') is measured at pH 7 and 1 M of each form; the <b>actual potential</b> also depends on the ratio of oxidized to reduced forms', 'R-detalhe', A_, 'E × E0\'', 9, "lâmina 9; lista do Fred objetivo 1",
    extra='Table values are E0\'; in resting mitochondria the carriers still keep the same order.', itens=['F5-1'], lacuna=LAC_),
 au('delta-g-220', 'From <b>NADH</b> (E0\' −0.32 V) to <b>O2</b> (E0\' +0.82 V), ΔG0\' is about {{c1::−220}} kJ/mol, while making one ATP needs about {{c2::30.5}} kJ/mol', 'V-prova', A_, 'NADH → O2: −220 kJ', 11, "lâminas 9, 11 e 14",
    extra='Released all at once, this energy would be lost as heat.<br>Split into steps along the chain, each drop pumps protons instead.<br><br>' + IMG(45), itens=['L11', 'L14', 'L9', 'F1-1'], lacuna=LAC_),
 # B2 — componentes
 au('componentes', ORGD('<b>Respiratory chain</b> carriers:<br><br>- fixed in the inner membrane: complexes {{c1::I to IV}}<br>- mobile in the lipid layer: {{c1::ubiquinone}}<br>- mobile on the outer face of the inner membrane: {{c1::cytochrome c}}'), 'V-pilar', A_, '4 complexos + 2 móveis', 12, "lâmina 12; resumo P3",
    extra='Ubiquinone is coenzyme Q (CoQ).<br>The two mobile carriers shuttle electrons between the fixed complexes.', itens=['L12', 'L34', 'L25'], organizador=True, lacuna=LAC_),
 sh(1794533839632, 'verde', A_, 'transporte de elétrons gera gradiente', 13, "lâmina 13 (NEBLI UC01 BC14)", itens=['L13']),
 au('caminho', '<b>Electrons</b> flow in order of rising reduction potential: NADH → complex I → {{c1::coenzyme Q}} → complex III → {{c1::cytochrome c}} → complex IV → O2', 'V-pilar', A_, 'ordem da cadeia', 15, "lâminas 13, 15, 44 e 45; q-0312 v",
    extra='Succinate enters through complex II, which also hands electrons to coenzyme Q.<br><br>' + IMG(45), itens=['L15', 'L16', 'L29', 'L39', 'L44', 'L45', 'L13', 'Q0312', 'Q0388'], lacuna=LAC_),
 au('coq-nao-proteina', 'The only <b>respiratory chain</b> carrier that is <u>not a protein</u> is {{c1::coenzyme Q}}, a lipid-soluble benzoquinone', 'A-aula', A_, 'CoQ não é proteína', 17, "lâminas 17, 18 e 25",
    extra='Its long isoprenoid tail keeps it in the membrane, where it diffuses freely.<br>It takes 2 electrons and 2 H+ to become QH2.', itens=['L17', 'L18', 'L25'], lacuna=LAC_),
 au('grupos', ORGD('<b>Electron-carrying groups</b> in the respiratory chain:<br><br>- flavins: FMN in complex I, {{c1::FAD}} in complex II<br>- iron bound to sulfur: {{c1::Fe-S centers}}<br>- iron in a heme: {{c1::cytochromes}}<br>- with heme a3 in complex IV: {{c1::copper}}'), 'A-aula', A_, 'grupos prostéticos', 19, "lâminas 17, 19 e 20; lista do Fred objetivo 2",
    extra='Fe-S centers and cytochromes carry one electron at a time (Fe3+ ⇄ Fe2+).<br>Flavins and coenzyme Q carry two electrons with their protons.', itens=['L17', 'L19', 'L20', 'F5-2'], organizador=True, lacuna=LAC_),
 au('complexo-I', 'In <b>complex I</b>, NADH hands 2 electrons to {{c1::FMN}}, and a chain of Fe-S centers passes them on to coenzyme Q', 'V-pilar', A_, 'complexo I', 21, "lâminas 21 e 23",
    extra='Complex I is NADH:ubiquinone oxidoreductase, about 42 chains with 1 FMN and 6 to 7 Fe-S centers.<br><br>' + IMG(23), itens=['L21', 'L23'], lacuna=LAC_),
 au('exclusao-h', 'Because <b>Fe-S centers</b> accept electrons but <u>not protons</u>, the H+ carried by FMNH2 in complex I are released into the {{c1::intermembrane space}}', 'A-aula', A_, 'exclusão de prótons', 22, "lâmina 22; resumo P3",
    extra='This is part of how complex I pumps 4 H+ per pair of electrons.', itens=['L22', 'F58-1'], lacuna=LAC_),
 au('complexo-II', 'The only Krebs cycle enzyme embedded in the inner mitochondrial membrane, <b>succinate dehydrogenase</b>, is also complex {{c1::II}} of the respiratory chain', 'V-pilar', A_, 'complexo II = succinato desidrogenase', 24, "lâmina 24; resumo P2",
    extra='Its FAD passes the electrons of succinate to coenzyme Q.<br>It pumps no protons, since the H+ of FADH2 return to the matrix.', itens=['L24', 'F46-1', 'F58-1'], lacuna=LAC_),
 au('coq-estados', '<b>Coenzyme Q</b> takes electrons one at a time: ubiquinone (Q) → {{c1::semiquinone}} (QH•) → ubiquinol (QH2)', 'A-aula', A_, 'três estados da CoQ', 26, "lâminas 25 e 26",
    extra='The one-electron semiquinone is what lets complex III split the two electrons in the Q cycle.<br><br>' + IMG(26), itens=['L26', 'L25'], lacuna=LAC_),
 au('coq-entradas', 'Besides complexes I and II, <b>coenzyme Q</b> also receives electrons from {{c1::glycerol 3-phosphate}} dehydrogenase and from {{c1::acyl-CoA}} dehydrogenase', 'A-aula', A_, 'entradas na CoQ', 27, "lâmina 27",
    extra='These FAD enzymes bring electrons from cytosolic NADH (shuttle) and from fatty acid oxidation, skipping complex I.', itens=['L27'], lacuna=LAC_),
 ak('complexo-III', 1474253468146, 'A-aula', A_, 'CoQ → complexo III', 28, "lâmina 28", itens=['L28'],
    extra_add='Inside complex III: QH2 gives one electron to Fe-S (Rieske) → cytochrome c1 → cytochrome c and the other to cytochrome b (Q cycle).'),
 au('ciclo-q', 'In the <b>Q cycle</b> of complex III, each QH2 sends one electron to cytochrome c and the other to {{c1::cytochrome b}}, which uses it to reduce another ubiquinone (Q)', 'A-aula', A_, 'ciclo Q', 30, "lâminas 30, 31 e 33; Marzzoco",
    extra='This solves a mismatch: QH2 carries 2 electrons, but cytochrome c takes only 1.<br><br>' + IMG(30), itens=['L30', 'L31', 'L33', 'L36', 'F71-5'], lacuna=LAC_),
 au('ciclo-q-saldo', 'Net <b>Q cycle</b>: QH2 + 2 cyt c(ox) + 2 H+ from the matrix → ubiquinone (Q) + 2 cyt c(red) + {{c1::4}} H+ in the intermembrane space', 'A-aula', A_, 'saldo do ciclo Q', 32, "lâminas 32 e 33; Marzzoco",
    extra='Each of the two steps reduces one cytochrome c, takes 1 H+ from the matrix and releases 2 H+ outside.', itens=['L32', 'L33', 'F71-5'], lacuna=LAC_),
 au('cit-c', '<b>Cytochrome c</b>, a small peripheral protein on the outer face of the inner membrane, carries {{c1::one}} electron at a time from complex III to complex IV', 'A-aula', A_, 'citocromo c', 34, "lâmina 34",
    extra='Its heme iron cycles between Fe3+ and Fe2+.', itens=['L34'], lacuna=LAC_),
 ak('complexo-IV', 1474253482925, 'A-aula', A_, 'cit c → complexo IV', 35, "lâmina 35", itens=['L35'],
    extra_add='Complex IV, cytochrome oxidase, has 2 cytochromes (a, a3) and 2 copper ions.'),
 au('complexo-IV-o2', '<b>Complex IV</b> holds O2 at its heme a3 and {{c1::copper}} center until 4 electrons arrive, so O2 is reduced to 2 H2O without releasing partly reduced forms', 'V-pilar', A_, 'complexo IV segura o O2', 37, "lâminas 35 e 37; Marzzoco",
    extra='Per O2 it uses 4 H+ from the matrix to make water and pumps another 4 out (2 per electron pair).<br><br>' + IMG(37), itens=['L35', 'L37', 'F71-6'], lacuna=LAC_),
 au('h-por-complexo', ORGD('<b>Protons pumped</b> per pair of electrons from NADH:<br><br>- complex I: {{c1::4}}<br>- complex II: none<br>- complex III: {{c1::4}}<br>- complex IV: {{c1::2}}'), 'V-pilar', A_, 'H+ por complexo', 23, "lâminas 15, 23 e 37; q-0170; caderno P3",
    extra='One NADH pumps 10 H+; FADH2 skips complex I and pumps 6.<br><br>' + IMG(15), itens=['L23', 'L37', 'L15', 'Q0170', 'F61-2', 'F46-1'], organizador=True, lacuna=LAC_),
 ak('po-nadh', 1474224759216, 'A-aula', A_, 'NADH = 2,5 ATP', 38, "lâmina 38; Marzzoco", itens=['L38', 'L55', 'F71-1'],
    extra_add='10 H+ pumped per NADH ÷ about 4 H+ per ATP delivered to the cytosol (3 through ATP synthase + 1 to import Pi).'),
 ak('po-fadh2', 1474224761953, 'A-aula', A_, 'FADH2 = 1,5 ATP', 38, "lâmina 38; lista do Fred objetivo 9", itens=['L38', 'F5-7'],
    extra_add='FADH2 skips complex I, so only 6 H+ are pumped.'),
 au('p-o', 'The <b>P/O ratio</b> is the number of ATP made per {{c1::oxygen atom}} reduced, that is, per NADH or FADH2 oxidized by the chain', 'A-aula', A_, 'definição de P/O', 38, "lâmina 38; lista do Fred objetivo 3; Marzzoco",
    extra='O2 use is stoichiometric with NADH: each NADH reduces half an O2 to one water.', itens=['L38', 'F5-3'], lacuna=LAC_),
 # ROS (lista do Fred, q-0107, Marzzoco)
 sh(1792117368023, 'azul', A_, 'O2 + 1 e− = superóxido', 37, "q-0107 (NEBLI UC03 lesão celular)", itens=['Q0107']),
 sh(1792117368271, 'azul', A_, 'O2 + 2 e− = H2O2', 37, "q-0107 (NEBLI UC03 lesão celular)", itens=['Q0107']),
 au('ros-sequencia', ORGD('One-electron reduction of <b>O2</b>, step by step:<br><br>- O2 + e− → {{c1::superoxide}} (radical)<br>- + e− + 2 H+ → {{c1::hydrogen peroxide}} (not a radical)<br>- + e− → {{c1::hydroxyl radical}} + OH−<br>- + e− + H+ → H2O'), 'A-aula', A_, 'sequência das ROS', 37, "q-0107; lista do Fred q19",
    extra='Complex IV avoids this sequence by holding O2 until all 4 electrons are ready.', itens=['Q0107', 'F5-15'], organizador=True, lacuna=LAC_,
    duplicacao_ok='ganho: a q-0107 pede a ordem inteira e quais são radicais; as associadas da UC03 trazem só os dois primeiros passos'),
 au('radical', 'A <b>free radical</b> is a species with an {{c1::unpaired}} electron, unstable and highly reactive, that starts chain reactions', 'R-detalhe', A_, 'definição de radical livre', 37, "lista do Fred q18; Marzzoco",
    extra='Superoxide and hydroxyl radical are radicals; hydrogen peroxide is not, but can form hydroxyl radical.', itens=['F5-15'], lacuna=LAC_),
 au('ros-origem', 'In mitochondria, <b>superoxide</b> forms mainly at complexes {{c1::I}} and {{c1::III}}, when FMN or the semiquinone of coenzyme Q hands a single electron to O2', 'A-aula', A_, 'onde nasce o superóxido', 37, "lista do Fred texto e q17; Marzzoco",
    extra='It rises when the proton gradient is high for lack of ADP, because electrons linger on these carriers.', itens=['F5-14'], lacuna=LAC_),
 sh(1792117369823, 'azul', A_, 'SOD', 37, "lista do Fred q22 (NEBLI UC03 lesão celular)", itens=['F5-16']),
 sh(1792117370072, 'azul', A_, 'catalase e glutationa peroxidase', 37, "lista do Fred q22 (NEBLI UC03 lesão celular)", itens=['F5-16']),
 # B3 — inibidores
 ak('inib-gradiente', 1474253601690, 'V-pilar', A_, 'inibidor da cadeia: gradiente cai', 40, "lâminas 40 e 58", itens=['L40', 'L58'],
    extra_add='Every pathway that needs the chain to reoxidize NADH and FADH2 also stops.'),
 ak('rotenona', 1474253515312, 'V-prova', A_, 'rotenona: complexo I', 42, "lâminas 41, 42, 59 e 60; resumo P3", itens=['L41', 'L42', 'L59', 'L60'],
    extra_add=IMG(42)),
 ak('barbituricos', 1474253522718, 'A-aula', A_, 'amital/barbitúricos: complexo I', 41, "lâminas 41 e 59", itens=['L41', 'L59'],
    extra_add='Amytal is the barbiturate shown in class.'),
 au('malonato', '<b>Malonate</b>, a succinate look-alike, blocks complex {{c1::II}} by competing with succinate', 'A-aula', A_, 'malonato: complexo II', 42, "q-0315, q-0323; laboratório; resumo P3",
    extra='Unlike rotenone, its block is not bypassed by adding succinate.', itens=['F5-22', 'Q0315'], lacuna=LAC_),
 ak('antimicina', 1474253526372, 'V-prova', A_, 'antimicina A: complexo III', 42, "lâminas 41, 42 e 60", itens=['L42', 'L60', 'L41']),
 ak('cn-co', 1474253531615, 'V-prova', A_, 'CO, cianeto, azida: complexo IV', 42, "lâminas 42 e 60; laboratório", itens=['L42', 'L60', 'F5-22']),
 ak('cn-fe3', 1474253537182, 'A-aula', A_, 'cianeto liga Fe3+ do a3', 42, "lâmina 42", itens=['L42']),
 au('estado-redox', 'With an <b>electron transport inhibitor</b>, carriers <u>before</u> the block stay {{c1::reduced}} and those after it stay {{c1::oxidized}}', 'V-pilar', A_, 'estado redox com inibidor', 43, "lâmina 43; lista do Fred objetivo 7; resumo P2; Marzzoco",
    extra='With antimycin A: NADH, complex I, CoQ and cytochrome b reduced; cytochromes c1, c, a and a3 oxidized.', itens=['F5-6', 'F8-1', 'F71-2'], lacuna=LAC_),
 # B4 — quimiosmose, ATP sintase, controle, saldo
 ak('forca-proton-motriz', 1556918835074, 'V-pilar', A_, 'força próton-motriz', 46, "lâmina 46", origin='AnKing-MCAT', itens=['L46'],
    extra_add='Mitchell\'s chemiosmotic theory: the gradient has a pH part and an electrical part (0.1 to 0.2 V, matrix negative).'),
 au('quimiosmose', 'The <b>proton gradient</b> keeps its energy because the inner mitochondrial membrane is <u>impermeable to H+</u>, which can return to the matrix only through {{c1::ATP synthase}}', 'V-pilar', A_, 'membrana impermeável a H+', 46, "lâmina 46; q-0312 iii; lista do Fred objetivo 10",
    extra='Electrons never reach ATP synthase; the H+ gradient is the only link.<br>An imposed gradient makes ATP even without substrate to oxidize.', itens=['L46', 'Q0312', 'Q0388', 'F5-8'], lacuna=LAC_),
 au('po-classico', 'In the <b>classic ATP count</b> still used in exam problems, each NADH yields {{c1::3}} ATP and each FADH2 yields {{c1::2}} ATP', 'V-prova', A_, 'P/O clássico 3 e 2', 47, "lâminas 47 e 54; q-0399; Marzzoco",
    extra='Measured proton counts revised these values to 2.5 and 1.5.', itens=['L47', 'Q0399', 'F71-1'], lacuna=LAC_),
 sh(1794524856852, 'verde', A_, 'ATP sintase usa o gradiente', 48, "lâminas 48 e 50 (NEBLI UC01 P1)", itens=['L48', 'L50']),
 au('f0-f1', '<b>ATP synthase</b>: the membrane part that forms the H+ channel and binds oligomycin is {{c1::F0}}; the matrix part with the catalytic sites is {{c1::F1}}', 'A-aula', A_, 'F0 × F1', 48, "lâminas 48–50; Marzzoco",
    extra='H+ flowing through F0 turns its c ring and the central γ stalk inside F1.<br>Membrane vesicles stripped of F1 still carry electrons but make no ATP.<br><br>' + IMG(48), itens=['L48', 'L49', 'L50'], lacuna=LAC_),
 au('olt', 'In the <b>binding-change</b> model, each of the 3 catalytic sites of ATP synthase cycles through open, loose and {{c1::tight}} states as the γ stalk turns', 'A-aula', A_, 'sítios O/L/T', 51, "lâmina 51",
    extra='ADP and Pi bind in L, ATP forms in T and leaves from O.<br>One full turn makes 3 ATP.<br><br>' + IMG(51), itens=['L51', 'F2-1'], lacuna=LAC_),
 ak('translocase', 1474253506711, 'A-aula', A_, 'ATP/ADP translocase', 52, "lâmina 52; lista do Fred objetivo 13; resumo P3", itens=['L52', 'F5-11', 'F58-2'],
    extra_add='It brings ADP in for each ATP out; the phosphate translocase brings Pi in together with H+.<br><br>' + IMG(52)),
 au('controle-respiratorio', 'In <b>respiratory control</b>, electron transport speeds up or slows down with the supply of {{c1::ADP}}, the only substrate that becomes limiting', 'V-pilar', A_, 'controle respiratório', 53, "lâmina 53; lista do Fred objetivo 12 e discussão 2",
    extra='Without ADP, H+ cannot return through ATP synthase, the gradient rises and pumping stops.', itens=['L53', 'F5-10', 'F5-17'], lacuna=LAC_),
 au('saldo-classico', ORGD('<b>Glucose fully oxidized</b>, counting NADH = 3 and FADH2 = 2 ATP:<br><br>- liver, malate-aspartate shuttle: {{c1::38}} ATP<br>- muscle, glycerol 3-phosphate shuttle: {{c1::36}} ATP'), 'V-pilar', A_, 'saldo 38 × 36', 54, "lâminas 54 e 57; q-0399; Marzzoco",
    extra='10 NADH × 3 + 2 FADH2 × 2 + 4 from substrate-level phosphorylation = 38.<br>Glucose + 6 O2 → 6 CO2 + 6 H2O.', itens=['L54', 'L57', 'L4', 'Q0399', 'F60-1', 'F49-1'], organizador=True, lacuna=LAC_),
 ak('saldo-32', 1476660857495, 'A-aula', A_, '32 ATP com malato-aspartato', 55, "lâmina 55", itens=['L55']),
 ak('saldo-30', 1476660861362, 'A-aula', A_, '30 ATP no músculo', 55, "lâmina 55", itens=['L55']),
 au('hemacia', 'A <b>red blood cell</b>, with no mitochondria, gets only {{c1::2}} ATP per glucose, so it must use 19 glucose to match one glucose oxidized in the liver', 'V-prova', A_, 'hemácia × fígado', 54, "P3 bioquímica p. 5; caderno P2; lista do Fred objetivo 14",
    extra='Liver with the malate-aspartate shuttle: 38 ATP (classic count).<br>Neurons, unlike red blood cells, do oxidative phosphorylation.', itens=['F5-12', 'F49-1', 'F60-1'], lacuna=LAC_),
 au('carga-energetica', 'High <b>ATP and NADH</b> slow glycolysis, pyruvate dehydrogenase and the Krebs cycle, so these pathways keep pace with {{c1::oxidative phosphorylation}}', 'R-detalhe', A_, 'carga energética coordena as vias', 56, "lâmina 56",
    extra='ADP and AMP do the opposite, activating PFK-1, pyruvate dehydrogenase and isocitrate dehydrogenase.', itens=['L56'], lacuna=LAC_),
 au('pasteur', 'When <b>oxidative phosphorylation</b> stops (no O2 or oligomycin), each glucose yields only 2 ATP, ATP/ADP falls, {{c1::PFK-1}} is activated and glucose uptake rises', 'A-aula', A_, 'mais glicose sem fosforilação oxidativa', 56, "lista do Fred problema 14; P2 turma 95 q3; P3 bioquímica p. 8",
    extra='So yeast or heart muscle use much less glucose when oxygenated.', itens=['F5-20', 'F48-1', 'F60-3'], lacuna=LAC_),
 # B5 — oligomicina, desacopladores, oximetria
 ak('oligomicina', 1474253567960, 'V-prova', A_, 'oligomicina: ATP sintase', 61, "lâminas 48 e 61", itens=['L61', 'L48'],
    extra_add='It binds F0 and makes it impermeable to H+.'),
 ak('oligo-gradiente', 1474253610434, 'V-pilar', A_, 'inibidor da ATP sintase: gradiente sobe', 61, "lâmina 61", itens=['L61']),
 ak('oligo-transporte', 1474253636125, 'V-prova', A_, 'com oligomicina o transporte para', 65, "lâmina 65; q-0325", itens=['L65', 'Q0325'],
    extra_add='The trapped gradient pushes back until pumping stops, so O2 use stops too.'),
 au('oligo-saldo', 'With <b>oligomycin</b>, oxidizing glucose in the liver yields only {{c1::2}} ATP, because the chain stops, pyruvate dehydrogenase and the Krebs cycle stop, and pyruvate goes to lactate', 'V-prova', A_, 'oligomicina: 2 ATP', 61, "q-0325; P1 2020; caderno P3; lista do Fred problema 15",
    extra='The same holds with antimycin: NADH builds up, so the Krebs cycle and fatty acid oxidation stop.', itens=['Q0325', 'F14-1', 'F61-1', 'F5-21'], lacuna=LAC_),
 ak('dnp', 1474253573607, 'V-pilar', A_, 'DNP desacoplador', 62, "lâmina 62", itens=['L62']),
 au('dnp-mecanismo', '<b>2,4-Dinitrophenol</b>, a lipid-soluble weak acid, picks up H+ in the intermembrane space and releases it in the {{c1::matrix}}, bypassing ATP synthase', 'A-aula', A_, 'como o DNP desacopla', 63, "lâminas 62 e 63; resumo P3",
    extra='FCCP works the same way.<br><br>' + IMG(63), itens=['L62', 'L63', 'F5-22'], lacuna=LAC_),
 ak('desacoplador-gradiente', 1474253617396, 'A-aula', A_, 'desacoplador: gradiente cai', 62, "lâmina 62", itens=['L62']),
 ak('desacoplador-o2', 1474253628743, 'V-prova', A_, 'desacoplador aumenta consumo de O2', 65, "lâmina 65; q-0312 i; resumo P2", itens=['Q0312', 'Q0388', 'F46-3', 'F5-5'],
    extra_add='With no gradient to push against, the chain runs faster, but no ATP is made.'),
 ak('desacoplador-transporte', 1474253639592, 'A-aula', A_, 'com desacoplador o transporte continua', 65, "lâmina 65; lista do Fred discussão 4", itens=['L65', 'F5-18']),
 sh(1791647352594, 'azul', A_, 'UCP1 desacoplador fisiológico', 62, "lista do Fred discussão 6; Marzzoco (NEBLI UC03 P2)", itens=['F5-19', 'F71-3']),
 au('dnp-saldo', 'With <b>2,4-dinitrophenol</b>, oxidizing glucose in the liver yields only {{c1::4}} ATP, all from {{c2::substrate-level}} phosphorylation', 'V-prova', A_, 'DNP: 4 ATP', 62, "q-0311, q-0387; P1 2020; caderno P3; Marzzoco",
    extra='2 ATP from glycolysis plus 2 GTP from the Krebs cycle, which keeps turning because the chain still reoxidizes NADH.', itens=['Q0311', 'Q0387', 'F14-1', 'F61-1', 'F71-4'], lacuna=LAC_),
 au('palmitato', '<b>Palmitate</b> oxidation (131 ATP) yields {{c1::−2}} ATP without O2 or with oligomycin, and {{c2::6}} ATP with 2,4-dinitrophenol', 'A-aula', A_, 'palmitato sem O2, com oligomicina e DNP', 62, "q-0106; q-0281",
    extra='Without the chain only the activation cost remains; with DNP only the 8 Krebs GTP minus that cost.<br>Ketone bodies likewise cannot be oxidized without O2.', itens=['Q0106', 'Q0281', 'F48-2'], lacuna=LAC_),
 au('teste-dnp', 'If an inhibitor stops O2 use and an <b>uncoupler</b> restores it, the inhibitor acts on {{c1::ATP synthase}}, not on the electron transport chain', 'V-prova', A_, 'DNP distingue os inibidores', 65, "lâmina 65; q-0284, q-0315; P3 bioquímica; lista do Fred objetivo 11; Marzzoco",
    extra='Oligomycin is reversed by DNP; antimycin, rotenone and cyanide are not.<br>ATP synthesis stays blocked in both cases.<br><br>' + IMG(65), itens=['Q0284', 'Q0315', 'F5-9', 'F58-3', 'F60-2', 'F61-3', 'L65'], lacuna=LAC_),
 au('amital', 'With <b>amytal</b> blocking complex I, NADH is no longer oxidized, but {{c1::FADH2}} still is, because it enters at coenzyme Q', 'V-prova', A_, 'amital poupa o FADH2', 42, "q-0289; P2 turma 93; caderno P3",
    extra='ATP falls to what FADH2 and substrate-level phosphorylation give, and an uncoupler does not reverse it.', itens=['Q0289', 'F47-1', 'F61-3'], lacuna=LAC_),
 au('rotenona-succinato', 'After <b>rotenone</b> stops O2 use by mitochondria oxidizing NADH substrates, adding {{c1::succinate}} restores it, because its electrons enter at complex II', 'V-prova', A_, 'succinato contorna a rotenona', 64, "q-0323, q-0400; resumo P2; lista do Fred objetivo 4; P3 bioquímica",
    extra='With 2,4-dinitrophenol instead, the membrane potential falls to zero and O2 is used up fast.<br>With cyanide or antimycin, succinate does not help.<br><br>' + IMG(43), itens=['L43', 'Q0323', 'Q0400', 'F46-2', 'F5-4', 'F60-2', 'F61-3'], lacuna=LAC_),
 au('tmpd', 'After <b>antimycin A</b> stops O2 use, {{c1::TMPD}} with ascorbate restores it by giving electrons straight to cytochrome c, past the block', 'R-detalhe', A_, 'TMPD contorna a antimicina', 43, "lâmina 43; laboratório multimídia",
    extra='Cyanide then stops O2 use for good, since complex IV is the last step.<br>TMPD = tetramethyl-p-phenylenediamine, an artificial electron donor.<br><br>' + IMG(43), itens=['L43', 'F5-23'], lacuna=LAC_),
 au('oximetria-cn', 'In <b>isolated mitochondria</b> respiring on succinate, adding ADP and Pi speeds O2 use, and adding {{c1::cyanide}} then stops both O2 use and ATP synthesis', 'A-aula', A_, 'oximetria com ADP e cianeto', 64, "lâmina 64",
    extra='Without ADP, O2 use is slow because the gradient holds back the chain.<br><br>' + IMG(64), itens=['L64'], lacuna=LAC_),
 # B6 — lançadeiras
 au('lancadeiras', ORGD('<b>NADH shuttles</b> by tissue:<br><br>- liver, kidney, heart: {{c1::malate-aspartate}}<br>- skeletal muscle, brain: {{c1::glycerol 3-phosphate}}'), 'V-pilar', A_, 'lançadeiras por tecido', 66, "lâminas 66–68; lista do Fred p. 33 q8; resumo P2",
    extra='The inner membrane is impermeable to NADH, so only its electrons cross.<br>Malate-aspartate is reversible and keeps NADH; glycerol phosphate is irreversible and yields less.', itens=['L66', 'L67', 'L68', 'F5-24', 'F5-13'], organizador=True, lacuna=LAC_,
    duplicacao_ok='ganho: o organizador liga cada lançadeira ao tecido (lâminas 67 e 68); os AnKing de 32 e 30 ATP cobram o rendimento'),
 au('malato-aspartato', 'In the NADH shuttle of <b>liver, kidney and heart</b>, cytosolic NADH reduces oxaloacetate to {{c1::malate}}, which enters the matrix and regenerates NADH; oxaloacetate returns as {{c2::aspartate}}', 'A-aula', A_, 'malato-aspartato', 67, "lâmina 67; resumo P2",
    extra='Malate enters in exchange for α-ketoglutarate; aspartate leaves in exchange for glutamate.<br><br>' + IMG(67), itens=['L67', 'F45-1', 'F5-13'], lacuna=LAC_),
 au('glicerol-fosfato', 'In the <b>glycerol 3-phosphate shuttle</b>, the mitochondrial dehydrogenase passes the electrons through {{c1::FAD}} straight to coenzyme Q, skipping complex I', 'A-aula', A_, 'glicerol-3-fosfato', 68, "lâmina 68; resumo P2",
    extra='That is why each cytosolic NADH yields 2 ATP (classic) or 1.5 ATP here, instead of 3 or 2.5.<br><br>' + IMG(68), itens=['L68', 'F5-24'], lacuna=LAC_),
]
CARDS += [
 au('desacoplador-calor', 'Because <b>uncoupling agents</b> such as 2,4-DNP let electron transport run without making ATP, the energy of the chain is released as {{c1::heat}}', 'A-aula', A_, 'desacoplador: energia vira calor', 62, 'lâmina 62; Marzzoco; lista do Fred discussão 6', extra='This is the mechanism of UCP1 in brown fat, which warms the newborn.', itens=['L62', 'F71-3'], lacuna=LAC_),
 au('glicose-equacao', '<b>Complete oxidation of glucose</b>: C6H12O6 + {{c1::6 O2}} → 6 CO2 + {{c2::6 H2O}}', 'R-detalhe', A_, 'equação da oxidação da glicose', 4, 'lâmina 4', extra='O2 is the final electron acceptor of the chain and ends up as the water; the CO2 comes from pyruvate dehydrogenase and the Krebs cycle.', itens=['L4'], lacuna=LAC_),
 au('redutor-oxidante', 'In a <b>redox reaction</b>, the pair that loses electrons is the {{c1::reductant}} and is oxidized, while the pair that gains them is the {{c2::oxidant}} and is reduced', 'A-aula', A_, 'redutor × oxidante', 6, 'lâminas 6 e 7', extra='One pair is always oxidized as the other is reduced, as in Fe2+ + Cu2+ → Fe3+ + Cu+.<br>The tendency of a pair to gain electrons is its reduction potential E.', itens=['L6', 'L7'], lacuna=LAC_),
 au('um-eletron', 'In the <b>respiratory chain</b>, the iron carriers that move <u>one electron at a time</u> (Fe3+ ⇄ Fe2+) are {{c1::Fe-S centers}} and {{c1::cytochromes}}; flavins and coenzyme Q move two', 'R-detalhe', A_, 'Fe-S e citocromos: 1 elétron', 20, 'lâminas 19 e 20', extra='This mismatch is why complex III needs the Q cycle: QH2 gives 2 electrons, cytochrome c takes only 1.', itens=['L20', 'L19'], lacuna=LAC_),
 au('inibidores-sitio', '<div data-nebli-organizacao="true"><b>Electron transport inhibitors</b> by site:<br><br>- complex I: {{c1::rotenone}} and amytal<br>- complex II: {{c1::malonate}}<br>- complex III: {{c1::antimycin A}}<br>- complex IV: {{c1::cyanide}}, CO and azide</div>', 'V-pilar', A_, 'inibidores por sítio', 42, 'lâminas 41, 42, 59 e 60; laboratório; Marzzoco', extra='Everything before the block stays reduced and everything after it stays oxidized.<br>Oligomycin is not on this list: it blocks ATP synthase, not electron flow.<br><br><img src="bq18-s42.png" style="width:100%;max-width:700px;height:auto">', itens=['L42', 'L41', 'L59', 'L60', 'F5-22'], organizador=True, duplicacao_ok='ganho: organizador dos inibidores por sítio (lâmina 42) que junta os AnKing soltos e acrescenta malonato', lacuna=LAC_),
 au('queda-potencial', 'Along the <b>respiratory chain</b>, the largest drop in reduction potential (0.58 V) occurs across complex {{c1::IV}}', 'A-aula', A_, 'queda de potencial por complexo', 45, 'lâminas 44 e 45', extra='Complex I drops 0.36 V and complex III 0.19 V, both enough to make ATP; complex II drops little and pumps no H+.<br><br>' + IMG(45), itens=['L45', 'L44'], lacuna=LAC_),
 au('rotacao-libera', "In <b>ATP synthase</b>, ATP forms in the tight (T) site, and the energy of the γ stalk's rotation is used to {{c1::release}} it", 'A-aula', A_, 'rotação libera o ATP', 51, 'lâmina 51; apostila', extra='Rotation turns T into open (O), which lets the ATP leave.', itens=['F2-1', 'L51'], lacuna=LAC_),
 au('gradiente-imposto', '<b>Mitochondria</b> with no oxidizable substrate {{c1::make ATP}} if a proton gradient is imposed from outside, proving that the gradient links the chain to ATP synthase', 'R-detalhe', A_, 'ATP com gradiente imposto', 46, 'lista do Fred objetivo 10; Marzzoco', extra='Electrons never touch ATP synthase; only H+ flowing back through it makes ATP.', itens=['F5-8'], lacuna=LAC_),
 au('antioxidantes', '<b>Dietary antioxidants</b> that neutralize free radicals include {{c1::vitamin C}} and {{c1::vitamin E}}', 'R-detalhe', A_, 'antioxidantes da dieta', 37, 'lista do Fred q22; Marzzoco', extra='They add to the enzyme defenses: superoxide dismutase, catalase and glutathione peroxidase.', itens=['F5-16'], lacuna=LAC_),
]
REESCRITA_MOTIVOS = {**{c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"}, **{c["key"]: {"Text": "negrito/sublinhado tirado de dentro da lacuna quando havia (MODELOS-AUTORAL C1); texto igual", "Extra": "créditos de imagem tirados do fim (MEMORY §5); uma linha da aula (lâmina, lista do Fred ou Marzzoco) acrescentada ao Extra sem apagar o original, para ligar o card ao item da aula"} for c in CARDS if c["kind"] == "text"}}
CORRECOES = {"e-padrao": ["The <b>standard</b> reduction potential (E0') is measured at pH {{c1::7}} and 1 M of each form, whereas the actual potential also depends on the <u>ratio of oxidized to reduced</u> forms", "E0' is the biochemical standard (pH 7); E0 refers to pH 0.<br>Table values are E0'; in resting mitochondria the carriers still keep the same order."], "coq-nao-proteina": ["The only <b>respiratory chain</b> carrier that is <u>not a protein</u> is the lipid-soluble {{c1::coenzyme Q}}, which therefore diffuses in the membrane lipids", "It is a benzoquinone (ubiquinone) with a long isoprenoid tail that keeps it in the membrane.<br>It takes 2 electrons and 2 H+ to become QH2."], "grupos": ["<div data-nebli-organizacao=\"true\"><b>Electron-carrying groups</b> by complex:<br><br>- complex I: {{c1::FMN}} and Fe-S centers<br>- complex II: {{c1::FAD}} and Fe-S centers<br>- complexes III and IV: {{c1::heme}} (cytochromes)<br>- complex IV also: {{c1::copper}}</div>", "Fe-S centers and cytochromes carry one electron at a time (Fe3+ ⇄ Fe2+).<br>Flavins and coenzyme Q carry two electrons with their protons."], "h-por-complexo": ["<div data-nebli-organizacao=\"true\"><b>Protons pumped</b> by each complex per pair of electrons passing through it:<br><br>- complex I: {{c1::4}}<br>- complex II: none<br>- complex III: {{c1::4}}<br>- complex IV: {{c1::2}}</div>", "NADH passes through I, III and IV and pumps 10 H+; FADH2 skips complex I and pumps 6.<br><br><img src=\"bq18-s15.png\" style=\"width:100%;max-width:700px;height:auto\">"], "p-o": ["The <b>P/O ratio</b> counts the ATP made per <u>oxygen atom</u> reduced, which equals ATP per {{c1::pair of electrons}} passed down the chain by one NADH or FADH2", "Each NADH or FADH2 gives 2 electrons, which reduce half an O2 (one O atom) to one water.<br>So P/O is ATP per NADH or FADH2 oxidized."], "amital": ["With <b>amytal</b> blocking complex I, NADH can no longer be oxidized, but electrons from FADH2 still reach O2 because they enter the chain at {{c1::coenzyme Q}}", "ATP falls to what FADH2 and substrate-level phosphorylation give, and an uncoupler does not reverse it.<br>Coenzyme Q is downstream of complex I, so the block does not reach FADH2."], "estado-redox": ["With an <b>electron transport inhibitor</b>, carriers <u>before</u> the block stay reduced and those <u>after</u> it stay oxidized: with <b>antimycin A</b> (complex III), {{c1::cytochrome b}} stays reduced and cytochrome {{c2::c1}} stays oxidized", "Reduced: NADH, complex I, CoQ and cytochrome b.<br>Oxidized: cytochromes c1, c, a and a3."], "tmpd": ["<b>TMPD</b> with ascorbate, an artificial electron donor, restores O2 use after antimycin A by giving electrons straight to {{c1::cytochrome c}}, past the block at complex III", "Cyanide then stops O2 use for good, since complex IV is the last step.<br>TMPD = tetramethyl-p-phenylenediamine.<br><br><img src=\"bq18-s43.png\" style=\"width:100%;max-width:700px;height:auto\">"], "quimiosmose": ["The <b>proton gradient</b> keeps its energy because the inner mitochondrial membrane is <u>impermeable to H+</u>, which return to the matrix mainly through {{c1::ATP synthase}}", "Electrons never reach ATP synthase; the H+ gradient is the only link.<br>Uncouplers and UCP1 are the exceptions that let H+ leak back."], "f0-f1": ["<div data-nebli-organizacao=\"true\"><b>ATP synthase</b> parts:<br><br>- in the membrane, forms the H+ channel and binds oligomycin: {{c1::F0}}<br>- in the matrix, holds the catalytic sites: {{c1::F1}}</div>", "H+ flowing through F0 turns its c ring and the central γ stalk inside F1.<br>Membrane vesicles stripped of F1 still carry electrons but make no ATP.<br><br><img src=\"bq18-s48.png\" style=\"width:100%;max-width:700px;height:auto\">"], "hemacia": ["A <b>red blood cell</b>, with no mitochondria, gets only {{c1::2}} ATP per glucose, so in the classic count it needs <u>19 glucose</u> to match one glucose fully oxidized in the liver", "Liver with the malate-aspartate shuttle: 38 ATP (classic count), and 38 ÷ 2 = 19.<br>Neurons, unlike red blood cells, do oxidative phosphorylation."], "dnp-mecanismo": ["<b>2,4-Dinitrophenol</b> is a lipid-soluble {{c1::weak acid}} that picks up H+ in the intermembrane space and releases it in the matrix, so H+ return without passing through ATP synthase", "FCCP works the same way.<br>The energy that would make ATP is lost as heat.<br><br><img src=\"bq18-s63.png\" style=\"width:100%;max-width:700px;height:auto\">"], "oximetria-cn": ["<b>Isolated mitochondria</b> respiring on succinate use O2 slowly until {{c1::ADP}} and Pi are added, which speeds O2 use and makes ATP; cyanide then stops both", "Without ADP, the proton gradient holds back the chain (respiratory control).<br>Cyanide blocks complex IV, so O2 use and ATP synthesis stop.<br><br><img src=\"bq18-s64.png\" style=\"width:100%;max-width:700px;height:auto\">"], "teste-dnp": ["If an inhibitor stops O2 use and an <b>uncoupler</b> restores it, the inhibitor acts on {{c1::ATP synthase}}", "The chain itself still works; the trapped gradient was holding it back, and the uncoupler dissipates it.<br>Oligomycin is reversed by DNP; antimycin, rotenone and cyanide are not.<br>ATP synthesis stays blocked in both cases.<br><br><img src=\"bq18-s65.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c["key"] in CORRECOES:
        _c["text"], _c["extra"] = CORRECOES[_c["key"]]
        _c["cores"] = {}

FORMATACAO = {"grupos": ["<div data-nebli-organizacao=\"true\"><b>Electron-carrying groups</b> by complex:<br><br>- complex I: {{c1::FMN}} and Fe-S centers<br>- complex II: {{c1::FAD}} and Fe-S centers<br>- complexes III and IV: {{c1::heme}} (cytochromes)<br>- complex IV also: {{c1::copper}}</div>", "Fe-S centers and cytochromes carry one electron at a time (Fe3+ ⇄ Fe2+).<br>Flavins and coenzyme Q carry two electrons with their protons.<br>FMN is flavin mononucleotide, FAD is flavin adenine dinucleotide, and Fe-S means iron-sulfur."], "complexo-I": ["In <b>complex I</b>, NADH hands 2 electrons to {{c1::FMN}}, and a chain of Fe-S centers passes them on to coenzyme Q", "Complex I is NADH:ubiquinone oxidoreductase, about 42 chains with 1 FMN (flavin mononucleotide) and 6 to 7 Fe-S (iron-sulfur) centers.<br><br><img src=\"bq18-s23.png\" style=\"width:100%;max-width:700px;height:auto\">"], "exclusao-h": ["Because <b>Fe-S centers</b> accept electrons but <u>not protons</u>, the H+ carried by FMNH2 in complex I are released into the {{c1::intermembrane space}}", "This is part of how complex I pumps 4 H+ per pair of electrons.<br>FMNH2 is the reduced form of FMN (flavin mononucleotide)."], "h-por-complexo": ["<div data-nebli-organizacao=\"true\"><b>Protons pumped</b> by each complex per pair of electrons passing through it:<br><br>- complex I: {{c1::4}}<br>- complex II: none<br>- complex III: {{c1::4}}<br>- complex IV: {{c1::2}}</div>", "NADH passes through I, III and IV and pumps 10 H+; FADH2 skips complex I and pumps 6.<br><br><img src=\"bq18-s15.png\" style=\"width:100%;max-width:700px;height:auto\">"], "complexo-II": ["The only Krebs cycle enzyme embedded in the inner mitochondrial membrane, <b>succinate dehydrogenase</b>, is also complex {{c1::II}} of the respiratory chain", "Its FAD (flavin adenine dinucleotide) passes the electrons of succinate to coenzyme Q.<br>It pumps no protons, since the H+ of FADH2 return to the matrix."], "coq-entradas": ["Besides complexes I and II, <b>coenzyme Q</b> also receives electrons from {{c1::glycerol 3-phosphate}} dehydrogenase and from {{c1::acyl-CoA}} dehydrogenase", "These FAD (flavin adenine dinucleotide) enzymes bring electrons from cytosolic NADH (shuttle) and from fatty acid oxidation, skipping complex I."], "ros-origem": ["In mitochondria, <b>superoxide</b> forms mainly at complexes {{c1::I}} and {{c1::III}}, when FMN or the semiquinone of coenzyme Q hands a single electron to O2", "It rises when the proton gradient is high for lack of ADP, because electrons linger on these carriers.<br>FMN is flavin mononucleotide."], "antioxidantes": ["The two classic <b>antioxidant vitamins</b> that neutralize free radicals are {{c1::vitamin C}} and {{c1::vitamin E}}", "They add to the enzyme defenses: superoxide dismutase, catalase and glutathione peroxidase."], "estado-redox": ["With an <b>electron transport inhibitor</b>, carriers <u>before</u> the block stay reduced and those <u>after</u> it stay oxidized: with <b>antimycin A</b> (complex III), {{c1::cytochrome b}} stays reduced and cytochrome {{c2::c1}} stays oxidized", "Reduced: NADH, complex I, coenzyme Q and cytochrome b.<br>Oxidized: cytochromes c1, c, a and a3."], "quimiosmose": ["The <b>proton gradient</b> keeps its energy because the inner mitochondrial membrane is <u>impermeable to H+</u>, which return to the matrix mainly through {{c1::ATP synthase}}", "Electrons never reach ATP synthase, so the H+ gradient is the only link.<br>Uncouplers and UCP1 (uncoupling protein 1) are the exceptions that let H+ leak back."], "gradiente-imposto": ["<b>Mitochondria</b> with no oxidizable substrate still make ATP when a <u>proton gradient</u> is imposed from outside, which supports the {{c1::chemiosmotic}} model", "Electrons never touch ATP synthase; only H+ flowing back through it makes ATP."], "olt": ["In the <b>binding-change</b> model, each of the 3 catalytic sites of ATP synthase cycles through open, loose and {{c1::tight}} states as the γ stalk turns", "ADP and Pi bind in L, ATP forms in T and leaves from O.<br>One full turn makes 3 ATP.<br><br><img src=\"bq18-s51.png\" style=\"width:100%;max-width:700px;height:auto\">"], "rotacao-libera": ["In <b>ATP synthase</b>, the energy of the <u>γ stalk's rotation</u> turns the tight (T) site, where ATP formed, into the {{c1::open}} (O) site, which lets ATP leave", "ATP forms spontaneously in the tight site, and energy is needed to release it.<br>ADP and Pi bind in the loose (L) site, not in the open one."], "carga-energetica": ["High <b>ATP and NADH</b> slow glycolysis, pyruvate dehydrogenase and the Krebs cycle, so these pathways keep pace with {{c1::oxidative phosphorylation}}", "ADP and AMP do the opposite, activating phosphofructokinase-1 (PFK-1), pyruvate dehydrogenase and isocitrate dehydrogenase."], "pasteur": ["When <b>oxidative phosphorylation</b> stops (no O2 or oligomycin), each glucose yields only 2 ATP, ATP/ADP falls, {{c1::phosphofructokinase-1}} is activated and glucose uptake rises", "So yeast or heart muscle use much less glucose when oxygenated.<br>PFK-1 is the usual short name of this enzyme."], "desacoplador-calor": ["Because <b>uncoupling agents</b> such as 2,4-dinitrophenol let electron transport run without making ATP, the energy of the chain is released as {{c1::heat}}", "This is the mechanism of UCP1 (uncoupling protein 1) in brown fat, which warms the newborn."], "dnp-mecanismo": ["<b>2,4-Dinitrophenol</b> is a lipid-soluble {{c1::weak acid}} that picks up H+ in the intermembrane space and releases it in the matrix, so H+ return without passing through ATP synthase", "FCCP, an artificial uncoupler, works the same way.<br>The energy that would make ATP is lost as heat.<br><br><img src=\"bq18-s63.png\" style=\"width:100%;max-width:700px;height:auto\">"], "glicerol-fosfato": ["In the <b>glycerol 3-phosphate shuttle</b>, the mitochondrial dehydrogenase passes the electrons through {{c1::FAD}} straight to coenzyme Q, skipping complex I", "That is why each cytosolic NADH yields 2 ATP (classic) or 1.5 ATP here, instead of 3 or 2.5.<br>FAD is flavin adenine dinucleotide.<br><br><img src=\"bq18-s68.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c["key"] in FORMATACAO:
        _c["text"], _c["extra"] = FORMATACAO[_c["key"]]
        _c["cores"] = {}

# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05): auditoria de completude independente
RPE_ = "revisão pós-entrega: " + LAC_
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
CARDS += [
 # (1) contas de saldo, com o raciocínio na frente
 au('rpe-coenzimas-glicose', ORGD('<b>Coenzymes per glucose</b> fully oxidized:<br><br>- glycolysis: 2 NADH and 2 net ATP<br>- pyruvate dehydrogenase: {{c1::2}} NADH<br>- Krebs cycle: {{c1::6}} NADH, {{c1::2}} FADH2 and 2 GTP'), 'V-pilar', A_, 'coenzimas por glicose', 54, "lâmina 54; q-0399; Marzzoco",
    extra='In total, 10 NADH and 2 FADH2 go to the chain.<br>The 4 substrate-level ATP are 2 from glycolysis and 2 GTP from the Krebs cycle.', itens=['L54', 'Q0399'], organizador=True, lacuna=RPE_),
 au('rpe-conta-classica', 'In the <b>classic count</b> (NADH = 3, FADH2 = 2 ATP), glucose gives 10 × 3 + 2 × 2 + 4 substrate-level ATP = {{c1::38}} ATP, or {{c2::36}} when the <b>glycerol 3-phosphate shuttle</b> makes the 2 cytosolic NADH worth 2 each', 'V-prova', A_, 'conta do 38 e do 36', 54, "lâmina 54; q-0399",
    extra='That shuttle hands the electrons to FAD, so each cytosolic NADH skips complex I and loses 1 ATP.', itens=['L54', 'Q0399', 'F49-1'], lacuna=RPE_,
    duplicacao_ok='ganho: aqui a conta inteira fica na frente (q-0399, lâmina 54); o organizador saldo-classico liga cada total ao tecido'),
 au('rpe-conta-moderna', 'With the <b>measured yields</b> (NADH = 2.5, FADH2 = 1.5 ATP), glucose gives 10 × 2.5 + 2 × 1.5 + 4 substrate-level ATP = {{c1::32}} ATP, or {{c2::30}} with the glycerol 3-phosphate shuttle', 'V-prova', A_, 'conta do 32 e do 30', 55, "lâmina 55; lista do Fred problema 13",
    extra='With that shuttle the 2 cytosolic NADH count 1.5 each, so the total drops by 2.', itens=['L55', 'F71-1'], lacuna=RPE_),
 au('rpe-4h-atp', 'Each ATP delivered to the <b>cytosol</b> costs about {{c1::4}} H+ returning to the matrix: 3 through ATP synthase and 1 to bring in Pi with ADP', 'A-aula', A_, '4 H+ por ATP', 52, "Marzzoco p. 160 e 163; apostila Etapa 3",
    extra='So NADH (10 H+) gives 10 ÷ 4 = 2.5 ATP and FADH2 (6 H+) gives 6 ÷ 4 = 1.5 ATP.', itens=['F71-1', 'L38', 'L52'], lacuna=RPE_,
    duplicacao_ok='ganho: o 4 aqui é o custo em H+ de cada ATP (Marzzoco); no saldo do ciclo Q é o número de H+ liberados fora'),
 au('rpe-acetil-coa', 'One <b>acetyl-CoA</b> oxidized in the Krebs cycle gives 3 NADH × 2.5 + 1 FADH2 × 1.5 + 1 GTP = {{c1::10}} ATP', 'A-aula', A_, '10 ATP por acetil-CoA', 55, "q-0281; lâmina 55",
    extra='This is the unit for ketone bodies and fatty acids, which are oxidized as acetyl-CoA.', itens=['Q0281', 'L55'], lacuna=RPE_),
 au('rpe-bhb-aerobio', '<b>β-Hydroxybutyrate</b> in the heart gives 1 NADH (2.5) + 2 acetyl-CoA × 10 − 1 to activate acetoacetate = {{c1::21.5}} ATP', 'V-prova', A_, 'β-hidroxibutirato: 21,5 ATP', 55, "q-0281 (2.1); P2 turma 95",
    extra='Activation uses succinyl-CoA, so 1 GTP of the Krebs cycle is lost.<br>Without O2 it gives about 0, because NADH builds up and the Krebs cycle stops.', itens=['Q0281', 'F48-2'], lacuna=RPE_),
 au('rpe-bhb-dnp', 'With <b>2,4-dinitrophenol</b>, β-hydroxybutyrate in the heart gives only 2 GTP from its 2 acetyl-CoA − 1 for activation = {{c1::1}} ATP', 'A-aula', A_, 'β-hidroxibutirato com DNP: 1 ATP', 62, "q-0281 (2.3); P2 turma 95",
    extra='The chain still reoxidizes NADH, so the Krebs cycle turns, but no oxidative ATP is made.', itens=['Q0281', 'F48-2'], lacuna=RPE_),
 au('rpe-oligo-dnp', 'With <b>oligomycin</b> plus <b>2,4-dinitrophenol</b>, palmitate gives 8 Krebs GTP − 2 for activation = {{c1::6}} ATP, the same as with the uncoupler alone', 'V-prova', A_, 'oligomicina + DNP', 65, "q-0106 item 4; lista do Fred discussão 4g e 15",
    extra='The uncoupler reopens the way back for H+ that oligomycin closed, so O2 use returns but no ATP is made.<br>Glucose in the liver likewise gives 4 ATP.<br><br>' + IMG(65), itens=['Q0106', 'F5-18', 'L65'], lacuna=RPE_),
 au('rpe-amital-glicose', 'With <b>amytal</b> at complex I, the exam count per glucose is 2 ATP from glycolysis + 2 FADH2 × 1.5 + 2 GTP = {{c1::7}} ATP', 'V-prova', A_, 'amital: ~7 ATP por glicose', 42, "q-0289 (c); P2 turma 93",
    extra='All the ATP of NADH is lost because it is not reoxidized.<br>In practice NADH builds up and slows the Krebs cycle, so the real yield is even lower.', itens=['Q0289', 'F47-1'], lacuna=RPE_,
    duplicacao_ok='ganho: o 7 aqui é o saldo de ATP com amital (q-0289 c); no card do E0\' é o pH padrão, sem relação'),
 # (2) radicais livres (lista do Fred, introdução e questões 17 a 22)
 au('rpe-reperfusao', 'When <b>O2 returns</b> to a respiratory chain whose carriers are fully reduced, they hand it single electrons, making a burst of {{c1::superoxide}}', 'A-aula', A_, 'isquemia e reperfusão', 37, "lista do Fred introdução B e texto p. 39",
    extra='FMN in complex I and the semiquinone of coenzyme Q in complex III are the leak points.<br>Electrons pile up on these carriers when O2 is missing.', itens=['F5-14'], lacuna=RPE_),
 au('rpe-dismutacao', 'When <b>two superoxide radicals</b> react, one is oxidized to O2 and the other reduced to H2O2, a reaction between two identical radicals called {{c1::dismutation}}', 'A-aula', A_, 'dismutação', 37, "lista do Fred introdução A e texto p. 40; Marzzoco p. 158",
    extra='Superoxide dismutase catalyzes it and is found in all aerobic cells.<br>Mice that lack it die as fetuses.', itens=['F5-16'], lacuna=RPE_),
 au('rpe-fontes-ros', 'Besides the <b>mitochondrial chain</b>, their largest source, reactive oxygen species are also made in {{c1::peroxisomes}} and the endoplasmic reticulum', 'A-aula', A_, 'fontes de ROS', 37, "lista do Fred q17 e texto p. 40; Marzzoco p. 157",
    extra='About 0.1 to 2% of the O2 used by mitochondria becomes superoxide.<br>Radiation, pollution and many drugs add more from outside.', itens=['F5-14'], lacuna=RPE_),
 sh(1791780361432, 'azul', A_, 'NADPH oxidase faz superóxido de propósito', 37, "lista do Fred q21 e texto p. 41 (NEBLI UC03 imunologia 22)", itens=['F5-14']),
 au('rpe-estresse', 'When <b>reactive oxygen species</b> are made faster than superoxide dismutase, catalase, glutathione peroxidase and antioxidant vitamins can remove them, the cell is under {{c1::oxidative stress}}', 'A-aula', A_, 'estresse oxidativo', 37, "lista do Fred q21 e texto p. 41; Marzzoco p. 158",
    extra='These species react with proteins, lipids and DNA indiscriminately, so the damage accumulates.', itens=['F5-16', 'F5-14'], lacuna=RPE_),
 au('rpe-ucp2-5', 'A <u>mild</u> H+ leak that lowers the membrane potential and so cuts superoxide formation is the role of <b>uncoupling proteins</b> {{c1::2 to 5}}', 'A-aula', A_, 'UCP2 a UCP5 contra ROS', 62, "lista do Fred discussão 6 e texto p. 42; Marzzoco p. 165–166",
    extra='Superoxide rises steeply when the gradient is high, so a small drop cuts it a lot.<br>Uncoupling protein 1 (thermogenin) instead uncouples strongly to make heat in brown fat.', itens=['F5-19'], lacuna=RPE_),
 # óxido-redução, componentes e ciclo Q
 au('rpe-meio-o2', 'Oxidizing one <b>NADH</b> sends 2 electrons down the chain, enough to reduce {{c1::half}} an O2 molecule to one water', 'A-aula', A_, 'NADH : O2 estequiométrico', 38, "lista do Fred objetivo 3",
    extra='So the O2 consumed is proportional to the NADH oxidized.', itens=['F5-3'], lacuna=RPE_),
 au('rpe-delta-e', "From <b>NAD+/NADH</b> (−0.32 V) to <b>O2/H2O</b> (+0.82 V), the difference in reduction potential is {{c1::1.14}} V, which with 2 electrons per NADH gives about −220 kJ/mol", 'A-aula', A_, 'ΔE0\' = 1,14 V', 11, "lâminas 8, 10 e 11; Marzzoco p. 148",
    extra="ΔE0' is E0' of the oxidant minus E0' of the reductant: 0.82 − (−0.32).<br>ΔG0' = −2 × 96.5 × 1.14 ≈ −220 kJ/mol.", itens=['L11', 'L8', 'L10'], lacuna=RPE_),
 au('rpe-escada', "On the <b>reduction potential (E0')</b> ladder, coenzyme Q sits near +0.05 V and cytochrome c near {{c1::+0.25}} V", 'R-detalhe', A_, 'E0\' da CoQ e do cit c', 44, "lâminas 9, 44 e 45",
    extra='Both lie between NADH (−0.32 V) and O2 (+0.82 V), so every transfer releases free energy.<br><br>' + IMG(45), itens=['L9', 'L44'], lacuna=RPE_),
 au('rpe-complexo-III-caminho', 'In <b>complex III</b>, each QH2 gives one electron to the {{c1::iron-sulfur}} protein, which passes it through cytochrome c1 to cytochrome c, and its other electron to cytochrome b', 'A-aula', A_, 'caminho no complexo III', 30, "lâminas 30 e 36; Marzzoco p. 155",
    extra='QH2 is oxidized at the Qo site, facing the intermembrane space, where its H+ are released.<br>Cytochrome b carries the other electron to the Qi site, near the matrix, to reduce another ubiquinone.<br><br>' + IMG(30), itens=['L30', 'L36', 'L28'], lacuna=RPE_),
 au('rpe-ciclo-q-voltas', 'In the <b>Q cycle</b>, the electron that the first QH2 sends through cytochrome b only turns ubiquinone (Q) at the Qi site into {{c1::semiquinone}}, and the second QH2 completes it to QH2', 'A-aula', A_, 'duas voltas do ciclo Q', 31, "lâminas 31 e 33; resumo P3",
    extra='Two QH2 are oxidized and one is regenerated, so 2 cytochrome c are reduced per electron pair.', itens=['L31', 'L33'], lacuna=RPE_,
    duplicacao_ok='ganho: aqui a semiquinona é o intermediário do sítio Qi entre as duas voltas do ciclo Q (lâmina 31); no outro card é um dos três estados da CoQ'),
 au('rpe-bombeamento', '<b>Pumping H+</b> out of the matrix by complexes I, III and IV is {{c1::endergonic}}, paid by electron flow, and their return through ATP synthase releases the energy that makes ATP', 'A-aula', A_, 'bombeamento endergônico', 46, "resumo P2 p. 25; resumo P3 p. 11",
    extra='Electron transfer down the chain is exergonic, so it can drive the pumps.', itens=['L13', 'L46'], lacuna=RPE_),
 au('rpe-pmf-acido', 'In <b>respiring mitochondria</b> the intermembrane space is more {{c1::acidic}} and the matrix more negative, the two parts of the proton-motive force', 'A-aula', A_, 'componentes da força próton-motriz', 46, "lâmina 46; Marzzoco p. 159",
    extra='The matrix is therefore alkaline, and the membrane potential is 0.1 to 0.2 V.', itens=['L46'], lacuna=RPE_),
 au('rpe-membrana-externa', 'The <b>outer mitochondrial membrane</b> lets small molecules through freely because it has {{c1::porins}}, unlike the inner membrane', 'A-aula', A_, 'membrana externa permeável', 3, "resumo P2 p. 23; lâmina 3",
    extra='The inner membrane is impermeable even to H+ and holds the chain, ATP synthase and the transporters.<br>The matrix holds pyruvate dehydrogenase and the Krebs cycle enzymes.', itens=['L2'], lacuna=RPE_),
 # (3) inibidores, desacoplador e curvas
 au('rpe-rotenona-redox', 'When an <b>electron transport inhibitor</b> leaves NADH reduced but coenzyme Q and all cytochromes oxidized, it acts at complex {{c1::I}}', 'A-aula', A_, 'estado redox com rotenona', 43, "resumo P2 p. 26; Marzzoco p. 164",
    extra='Rotenone and amytal do this.<br>With antimycin A, coenzyme Q and cytochrome b stay reduced as well.', itens=['F71-2', 'F46-2'], lacuna=RPE_),
 au('rpe-succinato-nao', '<b>Succinate</b> restores O2 use after rotenone but not after antimycin A or cyanide, because these block beyond {{c1::coenzyme Q}}, where electrons from NADH and succinate meet', 'A-aula', A_, 'succinato não contorna CN nem antimicina', 42, "lista do Fred objetivo 4; resumo P2 p. 26",
    extra='Rotenone blocks complex I, upstream of coenzyme Q, so succinate bypasses it through complex II.', itens=['F5-4'], lacuna=RPE_,
    duplicacao_ok='ganho: a coenzima Q aqui é o ponto de encontro que decide se o succinato contorna o bloqueio (lista do Fred objetivo 4)'),
 au('rpe-falta-pi', 'Besides ADP, the other <b>ATP synthase substrate</b> whose lack raises the gradient and stops O2 consumption is {{c1::inorganic phosphate}}', 'A-aula', A_, 'falta de Pi', 53, "lista do Fred discussão 4b; Marzzoco p. 164",
    extra='Without it H+ cannot flow back through ATP synthase, so the pumps stall against the gradient.', itens=['F5-18', 'L53'], lacuna=RPE_),
 au('rpe-dnp-sem-adp', 'With <b>2,4-dinitrophenol</b>, mitochondria keep using O2 even without ADP or Pi, so {{c1::respiratory control}} is lost', 'A-aula', A_, 'DNP sem ADP/Pi', 65, "lista do Fred discussão 4e",
    extra='H+ return through the uncoupler instead of ATP synthase, so the gradient never builds up.', itens=['F5-18'], lacuna=RPE_),
 au('rpe-antimicina-dnp', 'With <b>antimycin A</b> plus <b>2,4-dinitrophenol</b>, NADH is still not reoxidized, so the Krebs cycle and {{c1::β-oxidation}} stay stopped', 'A-aula', A_, 'antimicina + DNP', 65, "lista do Fred discussão 15d; q-0284",
    extra='The uncoupler only dissipates the gradient. It cannot carry electrons past complex III to O2.', itens=['F5-21', 'Q0284'], lacuna=RPE_),
 au('rpe-dnp-vias', 'With <b>2,4-dinitrophenol</b>, ATP/ADP falls and the chain keeps reoxidizing NADH and FADH2, so glycolysis, β-oxidation and the {{c1::Krebs cycle}} speed up', 'A-aula', A_, 'DNP acelera as vias', 62, "lista do Fred discussão 2 e 15c; Marzzoco p. 164",
    extra='Low ATP activates phosphofructokinase-1, and the electron transport chain speeds up when the ATP/ADP ratio falls.<br>All this energy ends as heat.', itens=['F5-21', 'F5-17'], lacuna=RPE_),
 au('rpe-sem-potencial', 'Oxidative ATP synthesis always needs a <b>membrane potential</b>, but O2 consumption can go on without one, as with {{c1::uncouplers}}', 'A-aula', A_, 'O2 sem potencial, ATP não', 65, "lista do Fred objetivo 5d, 5e, 5g e 5h",
    extra='ATP can even form with no O2 use if a gradient is imposed from outside.<br>So O2 use alone does not prove that ATP is made.', itens=['F5-5'], lacuna=RPE_),
 au('rpe-curva-oligo', 'In an <b>oxygraph</b> that also records the membrane potential, oligomycin stops O2 use while the potential stays {{c1::high}}, whereas 2,4-dinitrophenol drops it to zero', 'V-prova', A_, 'curvas de potencial: oligomicina × DNP', 65, "q-0323; q-0400; lista do Fred passos 10–11",
    extra='Oligomycin traps the gradient, while the uncoupler dissipates it and O2 is used up fast.<br>Rotenone also stops O2 use, but the potential falls slightly.<br><br>' + IMG(65), itens=['Q0323', 'Q0400', 'L65'], lacuna=RPE_),
 au('rpe-translocase-bloqueio', 'Blocking the <b>ATP/ADP translocase</b> stops ATP synthase and then electron transport, because the matrix runs out of {{c1::ADP}}', 'A-aula', A_, 'translocase bloqueada', 53, "resumo P3 p. 13; Marzzoco p. 170",
    extra='The gradient then rises until the pumps stop (respiratory control).', itens=['F58-2', 'F5-11'], lacuna=RPE_,
    duplicacao_ok='ganho: ADP aqui falta por bloqueio da translocase (resumo P3); no controle respiratório é o regulador'),
 au('rpe-succinato-malato', 'Oxidizing <b>succinate</b> gives less ATP than oxidizing malate, because its FADH2 hands electrons straight to coenzyme Q and skips {{c1::complex I}}', 'A-aula', A_, 'succinato × malato', 38, "lista do Fred objetivo 9",
    extra='Malate gives NADH, which passes complexes I, III and IV (10 H+).<br>Succinate passes only III and IV (6 H+).', itens=['F5-7'], lacuna=RPE_),
 # lançadeiras e carga energética
 au('rpe-malato-trocas', 'In the <b>malate-aspartate shuttle</b>, malate enters the matrix in exchange for {{c1::α-ketoglutarate}}, and aspartate leaves in exchange for glutamate', 'R-detalhe', A_, 'trocadores da malato-aspartato', 67, "resumo P2 p. 38–39; lâmina 67",
    extra='Oxaloacetate cannot cross the inner membrane, so it leaves as aspartate.<br>Only the electrons cross, not NADH itself.<br><br>' + IMG(67), itens=['F45-1', 'L67'], lacuna=RPE_),
 au('rpe-krebs-freio', 'In the <b>Krebs cycle</b>, high ATP and NADH inhibit citrate synthase, α-ketoglutarate dehydrogenase and {{c1::isocitrate dehydrogenase}}', 'R-detalhe', A_, 'enzimas freadas por ATP e NADH', 56, "lâmina 56",
    extra='In glycolysis they brake phosphofructokinase-1 and pyruvate kinase, and they also inhibit pyruvate dehydrogenase.<br>ADP and AMP do the opposite.', itens=['L56'], lacuna=RPE_),
]
REESCRITA_MOTIVOS.update({k: {**REESCRITA_MOTIVOS.get(k, {}), "Extra": "créditos de imagem tirados do fim (MEMORY §5); revisão pós-entrega: linha da aula acrescentada ao Extra sem apagar o original, agora com o caminho certo do complexo III (QH2 → Fe-S → c1 → c e o outro elétron ao citocromo b; lâmina 30, Marzzoco p. 155)"} for k in ("complexo-III",)})
REESCRITA_MOTIVOS["sh-1791780361432"] = dict(_SH)
finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {
 "amital": "ganho: coenzima Q aqui é o ponto de entrada do FADH2 que o amital poupa (q-0289); no outro card é o único transportador não proteico",
 "oximetria-cn": "ganho: ADP aqui é a adição que acelera o O2 no traçado da lâmina 64; no controle respiratório é o regulador",
 "malonato": "ganho: o complexo II aparece aqui como alvo de inibidor competitivo (q-0315, q-0323), não como identidade da succinato desidrogenase",
 "oligo-saldo": "ganho: o 2 vem da glicólise que sobra com oligomicina (q-0325); no card da hemácia vem da falta de mitocôndria",
 "desacoplador-gradiente": "ganho: AnKing do trio inibidor × inibidor de ATP sintase × desacoplador; a resposta igual é o contraste que a prova cobra",
 "teste-dnp": "ganho: aqui ATP sintase é o alvo que o DNP revela (q-0284, q-0315); no card da quimiosmose é a única via de volta do H+",
 "desacoplador-o2": "ganho: O2 aumentado com desacoplador × gradiente aumentado com oligomicina; respostas iguais em eixos diferentes",
}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "bq18-s15.png": "cadeia inteira com os H+ bombeados por I, III e IV (lâmina 15)",
 "bq18-s23.png": "complexo I: NADH → FMN → Fe-S → Q, 4 H+ (lâmina 23)",
 "bq18-s26.png": "três estados da coenzima Q (lâmina 26)",
 "bq18-s30.png": "ciclo Q, primeira etapa, sítios Qo e Qi (lâmina 30)",
 "bq18-s37.png": "complexo IV com CuA, a, a3, CuB; 4 H+ substrato e 4 bombeados (lâmina 37)",
 "bq18-s42.png": "sítios da rotenona, antimicina e CN/CO na cadeia (lâmina 42)",
 "bq18-s45.png": "escada de E°' com a queda em cada complexo e os inibidores (lâmina 45)",
 "bq18-s48.png": "ATP sintase F1/F0, haste e anel c (lâmina 48)",
 "bq18-s51.png": "sítios L, T, O da mudança de ligação (lâmina 51)",
 "bq18-s52.png": "ATP/ADP translocase, ATP sintase e fosfato translocase (lâmina 52)",
 "bq18-s63.png": "DNP atravessa protonado e solta o H+ na matriz (lâmina 63)",
 "bq18-s64.png": "oximetria: ADP+Pi, succinato, CN− (lâmina 64)",
 "bq18-s65.png": "oximetria: oligomicina para, DNP volta o O2 sem ATP (lâmina 65)",
 "bq18-s67.png": "lançadeira malato-aspartato (lâmina 67)",
 "bq18-s68.png": "lançadeira glicerol-3-fosfato (lâmina 68)",
}
REVISAO = {}
ESCOPO = {"objetivo": "como a energia das coenzimas reduzidas vira ATP pela cadeia respiratória e o que acontece quando ela é bloqueada ou desacoplada",
          "centrais": [["redox e energia", "o2-aceptor", "fluxo-e", "delta-g-220"],
                       ["componentes e complexos", "componentes", "caminho", "complexo-I", "complexo-II", "complexo-IV-o2", "h-por-complexo"],
                       ["quimiosmose e controle", "forca-proton-motriz", "quimiosmose", "controle-respiratorio", "po-classico", "saldo-classico", "hemacia"],
                       ["inibidores", "inibidores-sitio", "inib-gradiente", "rotenona", "antimicina", "cn-co", "estado-redox", "amital", "rotenona-succinato"],
                       ["oligomicina e desacopladores", "oligomicina", "oligo-gradiente", "oligo-transporte", "oligo-saldo", "dnp", "desacoplador-o2", "dnp-saldo", "teste-dnp"],
                       ["lançadeiras", "lancadeiras"],
                       ["revisão pós-entrega", "rpe-coenzimas-glicose", "rpe-conta-classica", "rpe-conta-moderna", "rpe-bhb-aerobio", "rpe-oligo-dnp", "rpe-amital-glicose", "rpe-curva-oligo"]],
          "exemplos": [], "outras_aulas": ["17 Ciclo de Krebs (q-0312/q-0388 ii, iv, vi, vii; trecho do Krebs com DNP)", "19 Simulação mitocondrial (TMPD)", "integração CoQ10 (fora, Davi)"]}
FORMATACAO_FINAL_14 = {"rotacao-libera": ["In <b>ATP synthase</b>, the energy of the <u>γ stalk's rotation</u> turns the tight site, where ATP formed, into the {{c1::open}} site, which lets ATP leave", "ATP forms spontaneously in the tight site, and energy is needed to release it.<br>ADP and Pi bind in the loose (L) site, not in the open one."], "rpe-delta-e": ["From <b>NAD+/NADH</b> (−0.32 V) to <b>O2/H2O</b> (+0.82 V), with 2 electrons per NADH the free-energy change is about {{c1::−220}} kJ/mol", "ΔE0' is E0' of the oxidant minus E0' of the reductant: 0.82 − (−0.32) = 1.14 V.<br>ΔG0' = −2 × 96.5 × 1.14 ≈ −220 kJ/mol."], "rpe-dismutacao": ["When <b>two superoxide radicals</b> react, one is oxidized to O2 and the other reduced to H2O2, a reaction between two identical radicals called {{c1::dismutation}}", "Superoxide dismutase catalyzes it and is found in all aerobic cells.<br>Mice that lack the mitochondrial form die soon after birth."], "rpe-amital-glicose": ["With <b>amytal</b> at complex I, of all the coenzymes made from glucose only {{c1::FADH2}} can still be reoxidized by the chain", "That gives 2 ATP from glycolysis + 2 GTP + 2 × 1.5 = 7 ATP per glucose.<br>All the ATP of NADH is lost, and NADH builds up and slows the Krebs cycle, so the real yield is even lower."], "rpe-escada": ["On the <b>reduction potential (E0')</b> ladder, coenzyme Q sits near +0.05 V and cytochrome c near {{c1::+0.23}} V", "Both lie between NADH (−0.32 V) and O2 (+0.82 V), so every transfer releases free energy.<br><br><img src=\"bq18-s45.png\" style=\"width:100%;max-width:700px;height:auto\">"], "rpe-bombeamento": ["The return of <b>H+</b> into the matrix through ATP synthase is {{c1::exergonic}}, and that released energy is what makes ATP", "Pumping H+ out against its gradient costs energy, which electron flow through complexes I, III and IV pays."], "rpe-4h-atp": ["Each ATP delivered to the <b>cytosol</b> costs about {{c1::4}} H+ returning to the matrix", "3 H+ go through ATP synthase and 1 brings in inorganic phosphate (Pi) with ADP.<br>So NADH (10 H+) gives 10 ÷ 4 = 2.5 ATP and FADH2 (6 H+) gives 6 ÷ 4 = 1.5 ATP."], "rpe-translocase-bloqueio": ["Blocking the <b>adenine nucleotide translocase</b> stops ATP synthase and then electron transport, because the matrix runs out of {{c1::ADP}}", "The gradient then rises until the pumps stop (respiratory control)."], "rpe-conta-classica": ["In the <b>classic count</b> (NADH = 3, FADH2 = 2 ATP), one glucose gives about {{c1::38}} ATP, or {{c2::36}} when the <b>glycerol 3-phosphate shuttle</b> carries the electrons of the 2 cytosolic NADH", "10 × 3 + 2 × 2 + 4 substrate-level ATP = 38.<br>That shuttle hands the electrons to FAD, so each cytosolic NADH skips complex I and is worth 2, which gives 36."], "rpe-conta-moderna": ["With the <b>measured yields</b> (NADH = 2.5, FADH2 = 1.5 ATP), one glucose gives about {{c1::32}} ATP, or {{c2::30}} with the <b>glycerol 3-phosphate shuttle</b>", "10 × 2.5 + 2 × 1.5 + 4 substrate-level ATP = 32.<br>With that shuttle the 2 cytosolic NADH count 1.5 each, so the total drops by 2."], "rpe-acetil-coa": ["One <b>acetyl-CoA</b> oxidized in the Krebs cycle gives about {{c1::10}} ATP", "3 NADH × 2.5 + 1 FADH2 × 1.5 + 1 GTP = 10 ATP.<br>This is the unit for ketone bodies and fatty acids, which are oxidized as acetyl-CoA."], "rpe-bhb-aerobio": ["<b>β-Hydroxybutyrate</b> oxidized in the heart gives about {{c1::21.5}} ATP", "1 NADH (2.5) + 2 acetyl-CoA × 10 − 1 to activate acetoacetate = 21.5.<br>Activation uses succinyl-CoA, so 1 GTP of the Krebs cycle is lost.<br>Without O2 it gives about 0, because NADH builds up and the Krebs cycle stops."], "rpe-bhb-dnp": ["With <b>2,4-dinitrophenol</b>, β-hydroxybutyrate in the heart gives only {{c1::1}} ATP", "Its 2 acetyl-CoA give 2 GTP, minus 1 for activation.<br>The chain still reoxidizes NADH, so the Krebs cycle turns, but no oxidative ATP is made."], "rpe-oligo-dnp": ["With <b>oligomycin</b> plus <b>2,4-dinitrophenol</b>, palmitate gives only {{c1::6}} ATP, the same as with the uncoupler alone", "It is 8 Krebs GTP minus 2 for activation.<br>The uncoupler reopens the way back for H+ that oligomycin closed, so O2 use returns but no ATP is made.<br>Glucose in the liver likewise gives 4 ATP.<br><br><img src=\"bq18-s65.png\" style=\"width:100%;max-width:700px;height:auto\">"], "rpe-curva-oligo": ["In an <b>oxygraph</b> with succinate, ADP and Pi, O2 use drops after oligomycin and then rises steeply when {{c1::2,4-dinitrophenol}} is added, because it dissipates the gradient", "Oligomycin traps the gradient, so the membrane potential stays high and O2 use is low.<br>The uncoupler dissipates the gradient, so the potential falls to zero and O2 is used up fast.<br><br><img src=\"bq18-s65.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:  # formatação final independente (14/11) prevalece
    if _c["key"] in FORMATACAO_FINAL_14:
        _c["text"], _c["extra"] = FORMATACAO_FINAL_14[_c["key"]]

CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# ── Conferência de fim de UC01 (bq16/conferencia-uc01-nebli34.json, 14/11/2026): faltas, contradições e clínica
# (F-20261113-CLAUDE-04/09). Retirar = sair do plano: o instalador suspende com tag de retirado, sem apagar; sh() sai só deste deck.
# Convenção de ATP: todo card com rendimento que depende da conta de NADH diz a convenção na frente; cópia AnKing recebe no Extra.
# Ficam sem rótulo os números de fosforilação no substrato (2 da hemácia/oligomicina, 4 do DNP, 6 e 1 do palmitato e do
# β-hidroxibutirato com DNP), que não dependem da conta; po-classico já diz "classic ATP count" e a lacuna é o próprio 3.
# Citocromo c: a escada (lâmina 45, figura do card) dá +0.235 V, coerente com o degrau de 0.19 V do complexo III (queda-potencial);
# a tabela da lâmina 9 dá +0.254 V, dita no verso.
UC1F_ = "conferência de fim de UC01: " + LAC_
UC1F_RETIRAR = {
 "sh-1791780361432": "clínica: verso fala da doença granulomatosa crônica; associada de outra aula, sai só deste deck",
 "barbituricos": "clínica: frente do AnKing pergunta a classe de fármacos (barbitúricos); amital no complexo I segue em inibidores-sitio, rotenona e rpe-amital-glicose",
}
UC1F_TEXTO = {
 "rpe-escada": ["On the <b>reduction potential (E0')</b> ladder, coenzyme Q sits near +0.05 V and cytochrome c near {{c1::+0.235}} V",
                'Both lie between NADH (−0.32 V) and O2 (+0.82 V), so every transfer releases free energy.<br>The standard table lists cytochrome c at +0.254 V.<br><br><img src="bq18-s45.png" style="width:100%;max-width:700px;height:auto">'],
 "hemacia": ['A <b>red blood cell</b>, with no mitochondria, gets only {{c1::2}} ATP per glucose, so it needs <u>19 glucose molecules</u> to match one glucose fully oxidized in the liver (classic count, NADH = 3)',
             'Liver with the malate-aspartate shuttle: 38 ATP (classic count), and 38 ÷ 2 = 19.<br>Neurons, unlike red blood cells, do oxidative phosphorylation.'],
 "palmitato": ['<b>Palmitate</b> oxidation (131 ATP in the classic count, NADH = 3) yields {{c1::−2}} ATP without O2 or with oligomycin, and {{c2::6}} ATP with 2,4-dinitrophenol (DNP)',
               'Without the chain only the activation cost remains; with DNP only the 8 Krebs GTP minus that cost.<br>Ketone bodies likewise cannot be oxidized without O2.'],
 "rpe-acetil-coa": ['One <b>acetyl-CoA</b> oxidized in the Krebs cycle gives about {{c1::10}} ATP (current count, NADH = 2.5, FADH2 = 1.5)',
                    '3 NADH × 2.5 + 1 FADH2 × 1.5 + 1 GTP = 10 ATP.<br>This is the unit for ketone bodies and fatty acids, which are oxidized as acetyl-CoA.'],
 "rpe-bhb-aerobio": ['<b>β-Hydroxybutyrate</b> oxidized in the heart gives about {{c1::21.5}} ATP (current count, NADH = 2.5)',
                     '1 NADH (2.5) + 2 acetyl-CoA × 10 − 1 to activate acetoacetate = 21.5.<br>Activation uses succinyl-CoA, so 1 GTP of the Krebs cycle is lost.<br>Without O2 it gives about 0, because NADH builds up and the Krebs cycle stops.'],
 "rpe-conta-moderna": ['In the <b>current count</b> (NADH = 2.5, FADH2 = 1.5 ATP), one glucose gives about {{c1::32}} ATP, or {{c2::30}} with the <b>glycerol 3-phosphate shuttle</b>',
                       '10 × 2.5 + 2 × 1.5 + 4 substrate-level ATP = 32.<br>With that shuttle the 2 cytosolic NADH count 1.5 each, so the total drops by 2.'],
 "rpe-amital-glicose": ['With <b>amytal</b> at complex I (current count, NADH = 2.5), of all the coenzymes made from glucose only {{c1::FADH2}} can still be reoxidized by the chain',
                        'That gives 2 ATP from glycolysis + 2 GTP + 2 × 1.5 = 7 ATP per glucose.<br>All the ATP of NADH is lost, and NADH builds up and slows the Krebs cycle, so the real yield is even lower.'],
 "saldo-classico": ['<div data-nebli-organizacao="true"><b>Glucose fully oxidized</b> (classic count, NADH = 3, FADH2 = 2 ATP):<br><br>- liver, malate-aspartate shuttle: {{c1::38}} ATP<br>- muscle, glycerol 3-phosphate shuttle: {{c1::36}} ATP</div>',
                    '10 NADH × 3 + 2 FADH2 × 2 + 4 from substrate-level phosphorylation = 38.<br>Glucose + 6 O2 → 6 CO2 + 6 H2O.'],
}
UC1F_EXTRA_ADD = {  # frente do AnKing não muda: a convenção vai ao Extra
 "po-nadh": 'Current count, NADH = 2.5; the classic count, still used in exam problems, takes NADH = 3.',
 "po-fadh2": 'Current count, FADH2 = 1.5; the classic count takes FADH2 = 2.',
 "saldo-32": 'Current count, NADH = 2.5 and FADH2 = 1.5; the classic count (NADH = 3) gives 38.',
 "saldo-30": 'Current count, NADH = 2.5 and FADH2 = 1.5; the classic count (NADH = 3) gives 36.',
}
UC1F_NOVOS = [
 au('uc1f-respiracao-38', '<b>Aerobic respiration</b> of glucose (classic count, NADH = 3): C6H12O6 + 6 O2 → 6 CO2 + 6 H2O + {{c1::38}} ATP',
    'A-aula', A_, 'equação da respiração aeróbia com o saldo', 57, "lâmina 57",
    extra='The 38 is 34 from oxidative phosphorylation plus 4 from substrate-level phosphorylation.<br>With the current count (NADH = 2.5, FADH2 = 1.5) it is about 32.',
    itens=['L57'], lacuna=UC1F_, duplicacao_ok='ganho: a equação global da lâmina 57 com o saldo; saldo-classico e rpe-conta-classica dão a conta por coenzima e por lançadeira'),
 au('uc1f-malato-reverso', 'The same reversible enzyme, malate dehydrogenase, reduces oxaloacetate to malate in the {{c1::cytosol}} in the <b>malate-aspartate shuttle</b> and in the {{c1::matrix}} in <b>gluconeogenesis</b>, so malate crosses the inner membrane in opposite directions',
    'A-aula', A_, 'lançadeira malato-aspartato × rota do malato da gliconeogênese', 67, "lâmina 67; aula 16 lâminas 16, 22 e 23",
    extra='Glycolysis sends cytosolic NADH electrons into the matrix as malate.<br>Gluconeogenesis needs NADH in the cytosol for glyceraldehyde 3-phosphate dehydrogenase, so malate comes out and is oxidized there.',
    itens=['L67'], lacuna=UC1F_),
]
for _c in CARDS:
    if _c["key"] in UC1F_TEXTO:
        _c["text"], _c["extra"] = UC1F_TEXTO[_c["key"]]
        _f = next(iter(_c["flags"].values()))
        _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _c["text"]))}
    if _c["key"] in UC1F_EXTRA_ADD:
        _c["extra_add"] = (_c["extra_add"] + "<br>" if _c.get("extra_add") else "") + UC1F_EXTRA_ADD[_c["key"]]
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = "conferência de fim de UC01: convenção de ATP acrescentada ao Extra (a frente do AnKing não muda), sem apagar o original"
CARDS[:] = [c for c in CARDS if c["key"] not in UC1F_RETIRAR]
CARDS += finalizar(UC1F_NOVOS, HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in UC1F_RETIRAR]

# ── Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01; revisao-bioquimica-uc01-2026-11-14/APLICAR.md e aplicado-bq18.json).
# Um card por fato (AnKing equivalente fica e recebe no Extra o porquê do autoral); quadro da oximetria; repetições da revisão
# pós-entrega retiradas com a conta passada ao Extra do card que fica. Entre aulas: hemácia 19 glicoses e efeito Pasteur moram
# na BQ28 (P2, lâmina 52 e caderno P2 q8) e entram aqui associados; regulação do Krebs mora na BQ17.
# Citocromo c: um valor só, +0.235 V, o da escada da lâmina 45 (figura do card, coerente com o degrau de 0,19 V do complexo III).
BQR_ = "revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
BQR_RETIRAR = {
 "rpe-acetil-coa": ("substituido-anking-uc01", "AnKing 1474224763902 (10 ATP equivalentes por volta) cobra o mesmo; a conta vai ao Extra da cópia"),
 "radical": ("substituido-anking-uc01", "AnKing-MCAT 1553876113909 define radical livre pelo elétron não pareado; o verso vai ao Extra da cópia"),
 "antioxidantes": ("substituido-anking-uc01", "AnKing 1476584071161 (vitaminas A, C e E) cobre e é mais completo; o verso vai ao Extra da cópia"),
 "desacoplador-calor": ("substituido-anking-uc01", "desacoplador-transporte (AnKing, Extra: mais calor) e a associada da termogenina 1791647352594 ensinam o mesmo"),
 "rpe-conta-moderna": ("substituido-anking-uc01", "o par AnKing saldo-32/saldo-30 cobra os mesmos 32/30; a conta vai ao Extra de saldo-32"),
 "rpe-succinato-nao": ("organizador-uc01", "o quadro bqr-oximetria (linha 1 e Extra) e rotenona-succinato cobrem"),
 "rpe-conta-classica": ("repeticao-bq-uc01", "terceiro card com a resposta 38: saldo-classico e uc1f-respiracao-38 cobram"),
 "rpe-delta-e": ("repeticao-bq-uc01", "mesma resposta (−220 kJ/mol) de delta-g-220; a conta vai ao verso dele"),
 "rpe-ciclo-q-voltas": ("repeticao-bq-uc01", "mesma resposta (semiquinona) de coq-estados; o ciclo Q fica com ciclo-q e ciclo-q-saldo"),
 "rpe-complexo-III-caminho": ("repeticao-bq-uc01", "quinto card de complexo III; o trajeto Fe-S → c1 → c está no Extra de complexo-III e no ciclo-q"),
 "rpe-malato-trocas": ("repeticao-bq-uc01", "repete o Extra de malato-aspartato (trocas malato/α-cetoglutarato e aspartato/glutamato)"),
 "rpe-krebs-freio": ("repeticao-bq-uc01", "regulação do Krebs mora na BQ17 (quadro bqr-controle-krebs); aqui carga-energetica cobre"),
 "rpe-sem-potencial": ("repeticao-bq-uc01", "desacoplador-o2, desacoplador-transporte e rpe-dnp-sem-adp dizem o mesmo"),
 "rpe-oligo-dnp": ("repeticao-bq-uc01", "mesma resposta (6 ATP) de palmitato; 'com ou sem oligomicina' vai ao verso dele"),
 "hemacia": ("repeticao-bq-uc01", "repete hemacia-19 da BQ28 (dona da questão da P2), que entra associada"),
 "pasteur": ("repeticao-bq-uc01", "repete pasteur da BQ28 (lâmina 52, dona do efeito Pasteur), que entra associado"),
}
BQR_TEXTO = {
 "rpe-escada": [None, 'Both lie between NADH (−0.32 V) and O2 (+0.82 V), so every transfer releases free energy.<br><br>' + IMG(45)],
 "delta-g-220": [None, "ΔE0' = 0.82 − (−0.32) = 1.14 V, so ΔG0' = −2 × 96.5 × 1.14 ≈ −220 kJ/mol.<br>Released all at once this energy would be heat, but split along the chain each drop pumps protons.<br><br>" + IMG(45)],
 "palmitato": [None, 'Without the chain only the activation cost remains; with DNP only the 8 Krebs GTP minus that cost.<br>Adding oligomycin to DNP changes nothing, since H+ already return through DNP.<br>Ketone bodies likewise cannot be oxidized without O2.'],
}
BQR_EXTRA_ADD = {
 "saldo-32": '10 NADH × 2.5 + 2 FADH2 × 1.5 + 4 substrate-level ATP = 32.',
 "antimicina": 'With it, coenzyme Q and cytochrome b stay reduced, and cytochromes c1, c, a and a3 stay oxidized.',
}
_TAB_ERRADA = "Inhibitors of the TCA cycle and their effect on the proton gradient"
_TAB_CERTA = "Oxidative phosphorylation blockers and their effect on the proton gradient"
from nebli.spec_lib import _call as _bqr_call
BQR_TABELA = {c["key"]: c["src"] for c in CARDS if c["key"] in ("inib-gradiente", "oligo-gradiente", "desacoplador-gradiente")}
for _k, _src in BQR_TABELA.items():
    _orig = _bqr_call("notesInfo", notes=[_src])[0]["fields"]["Extra"]["value"]
    assert _TAB_ERRADA in _orig, _k
    BQR_TEXTO[_k] = [None, _orig.replace(_TAB_ERRADA, _TAB_CERTA)]
    REESCRITA_MOTIVOS.setdefault(_k, {})["Extra"] = ("revisão Bioquímica UC01 (F-20261114-CLAUDE-01): título da tabela corrigido de 'Inhibitors of the TCA cycle' para "
        "'Oxidative phosphorylation blockers' (são bloqueadores da cadeia, da ATP sintase e desacopladores, lâminas 40 e 61-62, não do ciclo de Krebs); resto do Extra igual")
BQR_ITENS = {"saldo-32": ['F71-1'], "delta-g-220": ['L8', 'L10'], "palmitato": ['F5-18'], "rotenona-succinato": ['F5-4'],
             "desacoplador-transporte": ['L62', 'F71-3'], "desacoplador-o2": ['F5-5'], "complexo-III": ['L30', 'L36'], "ciclo-q": ['L31', 'L33', 'L36'],
             "malato-aspartato": ['L67'], "carga-energetica": ['L56'], "saldo-classico": ['L54', 'Q0399', 'F49-1']}
BQR_NOVOS = [
 ak('bqr-dez-atp', 1474224763902, 'A-aula', A_, '10 ATP por acetil-CoA (volta do ciclo)', 55, "lâmina 55; q-0281; substitui rpe-acetil-coa (critério 1)", itens=['Q0281', 'L55'],
    extra_add='Current count, NADH = 2.5 and FADH2 = 1.5; the classic count (NADH = 3, FADH2 = 2) gives 12.<br>This is the unit for ketone bodies and fatty acids, which are oxidized as acetyl-CoA.'),
 ak('bqr-radical', 1553876113909, 'A-aula', A_, 'radical livre: elétron não pareado', 34, "Fred F5-15; substitui o autoral radical (critério 1)", origin='AnKing-MCAT', itens=['F5-15'],
    extra_add='Unstable and highly reactive, it starts chain reactions.<br>Superoxide and hydroxyl radical are radicals; hydrogen peroxide is not, but can form hydroxyl radical.'),
 ak('bqr-antioxidantes', 1476584071161, 'A-aula', A_, 'vitaminas antioxidantes', 34, "Fred F5-16; substitui o autoral antioxidantes (critério 1)", itens=['F5-16'],
    text='<div>What <u>vitamins</u> function as <b>antioxidants</b>?</div><br><div>Vitamins {{c1::A}}, {{c1::C}} and {{c1::E}}</div>',
    extra_add='They add to the enzyme defenses: superoxide dismutase, catalase and glutathione peroxidase.'),
 au('bqr-oximetria', ORGD('<b>O2 consumption</b> of respiring mitochondria (oxygen electrode), reading the blocker:<br><br>- O2 use stops and <u>succinate</u> restores it: inhibitor of {{c1::complex I}}<br>- O2 use stops and <u>2,4-dinitrophenol</u> restores it: inhibitor of {{c1::ATP synthase}}<br>- O2 use <u>rises</u> but no ATP is made: {{c1::uncoupler}}'),
    'V-pilar', A_, 'leitura do oxígrafo: onde age o bloqueador', 64, "lâminas 64-65; q-0315, q-0323, q-0400, q-0284; Fred F5-4, F5-9; resumo P3 F58-3",
    extra='Rotenone and amytal act at complex I, oligomycin at ATP synthase.<br>After antimycin A or cyanide neither succinate nor an uncoupler restores O2 use, since they block beyond coenzyme Q.<br><br>' + IMG(65),
    itens=['L64', 'L65', 'Q0315', 'Q0323', 'Q0400', 'Q0284', 'F5-4', 'F5-9', 'F58-3'], organizador=True,
    lacuna="quadro de comparação pedido pela revisão (F-20261114-CLAUDE-01): o AnKing traz cada inibidor em card solto e nenhum ensina a ler o consumo de O2 com succinato, desacoplador e oligomicina lado a lado (a questão de toda P3); " + LAC_,
    duplicacao_ok='ganho: quadro do raciocínio do oxígrafo; rotenona-succinato e teste-dnp ensinam o porquê de cada linha'),
 sh(1794624642703, 'azul', A_, 'hemácia: 19 glicoses (BQ28)', 57, "Fred F5-12; caderno P2 q8 (NEBLI UC01 BQ28, dona)", itens=['F5-12', 'F49-1', 'F60-1']),
 sh(1794624643704, 'azul', A_, 'efeito Pasteur (BQ28)', 57, "Fred F5-20; lâmina 52 da BQ28 (NEBLI UC01 BQ28, dona)", itens=['F5-20', 'F48-1', 'F60-3']),
]
for _k in BQR_EXTRA_ADD: REESCRITA_MOTIVOS.setdefault(_k, {})["Extra"] = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha acrescentada ao Extra, sem apagar o original"
REESCRITA_MOTIVOS["bqr-dez-atp"] = {"Extra": "revisão Bioquímica UC01: convenção de ATP (critério 8) e o verso do autoral substituído acrescentados ao Extra, sem apagar o original"}
REESCRITA_MOTIVOS["bqr-radical"] = {"Extra": "revisão Bioquímica UC01: o verso do autoral substituído (Fred F5-15) acrescentado ao Extra, sem apagar o original"}
REESCRITA_MOTIVOS["bqr-antioxidantes"] = {"Text": "lacuna de 4 palavras dividida em três lacunas de uma letra no mesmo índice (MODELOS B4); dica '3' substituída pelo plural visível; sentido igual",
                                          "Extra": "revisão Bioquímica UC01: o verso do autoral substituído (Fred F5-16) no Extra vazio"}
for _c in CARDS:
    if _c["key"] in BQR_TEXTO:
        _t, _e = BQR_TEXTO[_c["key"]]
        if _t:
            _c["text"] = _t
            _f = next(iter(_c["flags"].values()))
            _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _t))}
        if _e: _c["extra"] = _e
    if _c["key"] in BQR_EXTRA_ADD:
        _c["extra_add"] = (_c["extra_add"] + "<br>" if _c.get("extra_add") else "") + BQR_EXTRA_ADD[_c["key"]]
    if _c["key"] in BQR_ITENS:
        _c["itens"] = list(dict.fromkeys(list(_c.get("itens", [])) + BQR_ITENS[_c["key"]]))
CARDS[:] = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
CARDS += finalizar(BQR_NOVOS, HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in BQR_RETIRAR]
ESCOPO["centrais"].append(["revisão Bioquímica UC01", "bqr-oximetria"])

# Formatação final independente (gate 12, F-20261114-CLAUDE-01): correções de forma, uma por chave.
FORMATACAO_FINAL_15 = {
 "palmitato": [
  None,
  "Without the chain only the activation cost remains, and with DNP only the 8 Krebs GTP minus that cost.<br>Adding oligomycin to DNP changes nothing, since H+ already return through DNP.<br>Ketone bodies likewise cannot be oxidized without O2."
 ],
 "rpe-bombeamento": [
  "The return of <b>H+</b> into the matrix through ATP synthase is {{c1::exergonic}}, and this is what makes ATP",
  None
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
