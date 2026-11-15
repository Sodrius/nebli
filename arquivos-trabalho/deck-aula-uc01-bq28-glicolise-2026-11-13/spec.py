# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"sh-1794623083122": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346370": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346246": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346120": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791054011372": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794500220808": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346620": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647351570": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647351746": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647344895": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621331111": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346871": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346746": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346994": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1792240368267": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347370": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347871": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347996": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1792241690195": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347495": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347621": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791729318014": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347746": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791729320461": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647348120": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621331111": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, }  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq28-20261113a"
SHORT = "bq28c"
LESSON = "2026-uc01-bioquimica-28-glicolise"
DECK = "NEBLI::UC01::P2::Bioquímica::28 Glicólise"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 + FEEDBACKS até F-20261113-CLAUDE-09, 13/11/2026"
MEDIA = {f"bq28-s{n}.png": f"img/bq28-s{n}.png" for n in (18, 19, 24, 28, 37, 43, 44, 80, 81, 85)}
IMG = lambda n: f'<img src="bq28-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (13/11/2026): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = [(1556897148836, 'conferência de fim de UC: PK irreversível → oxaloacetato/PEP é desvio da gliconeogênese, já na BQ16 (desvios, pc-pepck-pk) do nebli-34'), (1556595908675, 'MCAT reação da PGK: figura externa (wikimedia) ausente na coleção; coberto por ak-pgk e passos-pagamento'), ]  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
A_ = "A-bq28"
LAC_ = ("busquei em AnKing, AnKing-MCAT e acervos externos (palavra: glycolysis, hexokinase, glucokinase, phosphofructokinase, fructose-2,6-bisphosphate, aldolase, triose phosphate isomerase, glyceraldehyde-3-phosphate dehydrogenase, phosphoglycerate kinase, enolase, pyruvate kinase, lactate dehydrogenase, fermentation, lactate, substrate-level phosphorylation, GLUT, SGLT, Pasteur, NAD+ regeneration, allosteric, feed-forward; seções First Aid 07-09, B&B Glycolysis, Physeo, Bootcamp, Sketchy, NinjaNerd, Pixorize, OME, DirtyMedicine); nenhum card cobra a relação deste item como a aula pede")

CARDS = [
 au('cerebro-glicose', 'The <b>brain</b> uses about {{c1::half}} (50-60%) of the glucose in the blood, and red blood cells have glucose as their only fuel', 'A-aula', A_, 'cérebro e hemácia dependem de glicose', 2, "lâmina 2; Marzzoco cap. 9",
    extra='Red blood cells have no mitochondria; the brain stores almost no fuel.', itens=['L2', 'BL1', 'L1'], lacuna=LAC_),
 au('digestao', ORG('<b>Carbohydrate digestion</b> before absorption:<br><br>- monosaccharides: absorbed {{c1::without}} hydrolysis<br>- disaccharides: brush-border {{c1::disaccharidases}}<br>- starch: salivary and pancreatic {{c1::amylases}}, then brush-border enzymes'), 'A-aula', A_, 'digestão', 3, "lâmina 3",
    extra='Only monosaccharides cross the enterocyte membrane.', itens=['L3'], organizador=True, lacuna=LAC_),
 sh(1794500220808, 'azul', A_, 'α-amilase', 3, "nota NEBLI viva (aula 25): lâmina 3", itens=['L3']),
 ak('ak-glicolise-def', 1556510737519, 'V-pilar', A_, 'glicose → 2 piruvato', 5, "lâminas 5 e 14", origin='AnKing-MCAT', itens=['L5', 'L14']),
 ak('ak-c6-c3', 1556595024539, 'A-aula', A_, '6 C → 3 C', 5, "lâmina 5", origin='AnKing-MCAT', itens=['L5']),
 au('trinta-reacoes', 'Glycolysis takes 10 <b>reactions</b> to make pyruvate, while the full oxidation of glucose to CO2 and water takes about {{c1::30}}', 'R-detalhe', A_, '10 × 30 reações', 8, "lâminas 4 e 8",
    extra='The pathway was fully worked out by 1940.', itens=['L8', 'L4'], lacuna=LAC_),
 ak('ak-citoplasma', 1474164548629, 'A-aula', A_, 'glicólise no citosol', 9, "lâminas 9 e 13", itens=['L9', 'L13']),
 ak('ak-citoplasma-mcat', 1556904192854, 'A-aula', A_, 'vias no citoplasma', 13, "lâmina 13", origin='AnKing-MCAT', itens=['L13']),
 au('glut', ORG('<b>Glucose transporters</b> by tissue:<br><br>- red cells and blood-brain barrier, basal uptake: {{c1::GLUT1}}<br>- liver and β cells, low affinity: {{c1::GLUT2}}<br>- neurons, high affinity: {{c1::GLUT3}}<br>- muscle and fat, insulin-dependent: {{c1::GLUT4}}'), 'V-pilar', A_, 'GLUTs', 11, "lâminas 10-12",
    extra='All four work by facilitated diffusion, down the gradient.', itens=['L11', 'L10', 'L12'], organizador=True, lacuna=LAC_),
 au('glut-saturavel', 'A GLUT binds glucose, changes conformation and releases it on the other side, so <b>uptake</b> saturates and is described by a {{c1::Km}} (Michaelis constant), like an enzyme', 'A-aula', A_, 'cinética saturável', 11, "lâmina 11",
    extra='GLUT2 has a high Km (about 15-20 mM), so the liver takes up glucose in proportion to glycemia.', itens=['L11'], lacuna=LAC_),
 ak('ak-glut2', 1556506112710, 'A-aula', A_, 'GLUT2 no fígado', 11, "lâmina 11", origin='AnKing-MCAT', itens=['L11']),
 ak('ak-glut4', 1556506310232, 'A-aula', A_, 'GLUT4 músculo e adiposo', 11, "lâmina 11", origin='AnKing-MCAT', itens=['L11']),
 au('sglt', 'In the <b>intestine</b> and proximal tubule, glucose enters cells against its gradient by cotransport with {{c1::Na+}} (SGLT) and leaves to the blood through GLUT2', 'A-aula', A_, 'SGLT', 12, "lâminas 11 e 12",
    extra='This is secondary active transport, driven by the Na+ gradient of the Na+/K+ pump.', itens=['L12', 'L11'], lacuna=LAC_),
 sh(1791647346620, 'azul', A_, 'G6P presa na célula', 9, "nota NEBLI viva: resumo P2 (G6P não sai)", itens=['F45-1', 'L9']),
 au('estrategia', 'Glycolysis couples oxidation to <b>phosphorylation</b>: it builds phosphorylated intermediates that become {{c1::high-energy}} compounds able to phosphorylate ADP', 'V-pilar', A_, 'estratégia da via', 14, "lâminas 14 e 15",
    extra='The energy of glucose oxidation is captured as ATP made directly from those intermediates.', itens=['L14', 'L15'], lacuna=LAC_),
 au('equacao', '<b>Glycolysis</b>: glucose + 2 NAD+ + 2 ADP + 2 Pi → 2 pyruvate + 2 {{c1::NADH}} + 2 ATP + 2 H2O + 2 H+', 'V-pilar', A_, 'equação geral', 16, "lâmina 16; q-0168; caderno P2 q7",
    extra='Net gain per glucose: 2 ATP and 2 NADH.<br>The NADH must be reoxidized for the pathway to continue.', itens=['L16', 'Q0168', 'F48-1', 'F73-1', 'L1'], lacuna=LAC_),
 ak('ak-equacao-mcat', 1556853043258, 'A-aula', A_, 'reação líquida', 16, "lâmina 16", origin='AnKing-MCAT', itens=['L16']),
 ak('ak-2-4-atp', 1556596164177, 'V-prova', A_, 'gasta 2, faz 4 ATP', 17, "lâmina 17; q-0168", origin='AnKing-MCAT', itens=['L17', 'Q0168']),
 ak('ak-2-nadh', 1556596205152, 'V-prova', A_, '2 NADH', 17, "q-0168", origin='AnKing-MCAT', itens=['Q0168']),
 au('fases', ORG('<b>Glycolysis</b> has two phases:<br><br>- preparatory: spends {{c1::2 ATP}} and makes 2 glyceraldehyde 3-phosphate<br>- payoff: makes {{c1::4 ATP}} and 2 NADH, ending in 2 pyruvate'), 'V-pilar', A_, 'investimento e pagamento', 17, "lâminas 17 e 32; resumo P2",
    extra='The first half invests ATP to prepare the molecule; the second half recovers it with profit.', itens=['L17', 'L32', 'F44-1'], organizador=True, lacuna=LAC_),
 au('equacao-nao-reacao', 'A tube with all glycolytic enzymes plus glucose, NAD+, ADP and Pi does nothing, because the pathway needs {{c1::ATP}} to start', 'A-aula', A_, 'o que inicia e mantém a via', 16, "lista IQUSP (q. 2); Marzzoco cap. 9",
    extra='To keep it running it needs NAD+, ADP and Pi to be regenerated.', itens=['F4-2', 'BL5'], lacuna=LAC_),
 au('destinos-piruvato', ORG('<b>Pyruvate</b> fate:<br><br>- animal cells short of O2: {{c1::lactate}}<br>- yeast without O2: {{c1::ethanol}} and CO2<br>- with O2: {{c1::acetyl-CoA}}, into the citric acid cycle') + '<br>' + IMG(44), 'V-pilar', A_, 'destinos do piruvato', 20, "lâminas 5, 6, 20, 44 e 59",
    extra='The fermentations exist to regenerate NAD+; with O2 the respiratory chain does it.', itens=['L20', 'L5', 'L6', 'L44', 'L59'], organizador=True, lacuna=LAC_),
 ak('ak-piruvato-tres', 1556562130885, 'A-aula', A_, 'piruvato → três', 20, "lâmina 20", origin='AnKing-MCAT', itens=['L20']),
 sh(1794623083122, 'azul', A_, 'única via anaeróbia', 6, 'nota NEBLI viva de outra aula', itens=['L6']),
 au('g6p-encruzilhada', '<b>Glucose 6-phosphate</b> is a branch point: it can enter glycolysis, glycogen synthesis or the {{c1::pentose phosphate}} pathway', 'R-detalhe', A_, 'G6P encruzilhada', 7, "lâmina 7",
    extra='Which way it goes depends on the tissue and its needs.', itens=['L7'], lacuna=LAC_),
 ak('ak-g6p-pentoses', 1556850884842, 'A-aula', A_, 'G6P → pentoses', 7, "lâmina 7", origin='AnKing-MCAT', itens=['L7']),
 au('passos-preparacao', ORG('<b>Preparatory phase</b>, in order:<br><br>- glucose → glucose 6-phosphate: {{c1::hexokinase}}<br>- → fructose 6-phosphate: {{c1::phosphoglucose isomerase}}<br>- → fructose 1,6-bisphosphate: {{c1::phosphofructokinase-1}}<br>- → two trioses: {{c1::aldolase}}<br>- dihydroxyacetone phosphate → glyceraldehyde 3-phosphate: {{c1::triose phosphate isomerase}}') + '<br>' + IMG(18), 'V-pilar', A_, 'fase preparatória', 18, "lâminas 18 e 31; q-0397; resumo P2",
    extra='Steps 1 and 3 spend ATP and are irreversible.', itens=['L18', 'L31', 'Q0397', 'F44-1'], organizador=True, lacuna=LAC_),
 ak('ak-hk', 1474164736251, 'A-aula', A_, 'hexocinase', 18, "lâmina 18", itens=['L18']),
 ak('ak-isomerase', 1474164755424, 'A-aula', A_, 'isomerase', 24, "lâmina 24", itens=['L24']),
 ak('ak-pfk1-passo', 1474164760024, 'A-aula', A_, 'PFK-1', 26, "lâmina 26", itens=['L26']),
 ak('ak-aldolase', 1474164861841, 'A-aula', A_, 'aldolase', 27, "lâmina 27", itens=['L27']),
 ak('ak-atp-passos', 1474164858230, 'A-aula', A_, 'passos que gastam ATP', 17, "lâmina 17", itens=['L17']),
 ak('ak-r-hk', 1556595608094, 'A-aula', A_, 'reação da hexocinase', 18, "lâmina 18", origin='AnKing-MCAT', itens=['L18']),
 ak('ak-r-pgi', 1556595678551, 'A-aula', A_, 'reação da isomerase', 24, "lâmina 24", origin='AnKing-MCAT', itens=['L24', 'L25']),
 ak('ak-r-pfk', 1556595732058, 'A-aula', A_, 'reação da PFK-1', 26, "lâmina 26", origin='AnKing-MCAT', itens=['L26']),
 ak('ak-r-aldolase', 1556595779230, 'A-aula', A_, 'reação da aldolase', 28, "lâminas 28 e 29", origin='AnKing-MCAT', itens=['L28', 'L29']),
 ak('ak-r-tpi', 1556596049847, 'A-aula', A_, 'reação da TPI', 30, "lâmina 30", origin='AnKing-MCAT', itens=['L30']),
 au('hk-mg', '<b>Hexokinase</b> transfers the γ phosphate of Mg-ATP to the C6 hydroxyl of glucose, a step with ΔG°\' ≈ −16.7 kJ/mol and therefore {{c1::irreversible}}', 'A-aula', A_, 'hexocinase irreversível', 21, "lâminas 21-23",
    extra='Mg2+ shields the negative charges of the phosphates, exposing the γ phosphorus to attack.', itens=['L21', 'L22', 'L23'], lacuna=LAC_),
 au('isomerizacao', '<b>Phosphoglucose isomerase</b> turns glucose 6-phosphate, an aldose, into fructose 6-phosphate, a {{c1::ketose}}, freeing C1 for the second phosphorylation', 'A-aula', A_, 'aldose → cetose', 24, "lâminas 24 e 25",
    extra='ΔG°\' ≈ +1.7 kJ/mol: near equilibrium and reversible.<br><br>' + IMG(24), itens=['L24', 'L25'], lacuna=LAC_),
 au('pfk-c1', '<b>Phosphofructokinase-1</b> phosphorylates the C1 hydroxyl of fructose 6-phosphate with Mg-ATP, the second ATP-spending and {{c1::committed}} step of glycolysis', 'V-pilar', A_, 'PFK-1 passo comprometido', 26, "lâmina 26",
    extra='Same mechanism as hexokinase; it is the main allosteric control point.', itens=['L26'], lacuna=LAC_),
 ak('ak-pfk-comprometido', 1556854259305, 'A-aula', A_, 'PFK-1 comprometido', 26, "lâmina 26", origin='AnKing-MCAT', itens=['L26']),
 au('aldolase', '<b>Aldolase</b> splits fructose 1,6-bisphosphate by a reverse aldol reaction into dihydroxyacetone phosphate (C1-C3) and {{c1::glyceraldehyde 3-phosphate}} (C4-C6)', 'V-pilar', A_, 'aldolase cliva', 28, "lâminas 27-29; resumo P2",
    extra='One hexose becomes two phosphorylated trioses.<br><br>' + IMG(28), itens=['L27', 'L28', 'L29', 'F45-3'], lacuna=LAC_),
 au('tpi', 'Only glyceraldehyde 3-phosphate continues, so <b>triose phosphate isomerase</b> converts dihydroxyacetone phosphate into it and all six carbons of glucose end up in {{c1::pyruvate}}', 'A-aula', A_, 'TPI salva a DHAP', 30, "lâminas 28 e 30",
    extra='From here on every intermediate is doubled.', itens=['L30', 'L28'], lacuna=LAC_),
 au('puxada', '<b>Aldolase</b> and triose phosphate isomerase have ΔG°\' > 0, yet run forward because the next step keeps {{c1::removing}} glyceraldehyde 3-phosphate, making ΔG negative', 'A-aula', A_, 'ΔG°\' > 0 mas segue', 28, "Marzzoco cap. 9",
    extra='At equilibrium fructose 1,6-bisphosphate and dihydroxyacetone phosphate would predominate.', itens=['BL2'], lacuna=LAC_),
 au('aldoses-via', '<b>Glyceraldehyde 3-phosphate</b> is not the only aldose in glycolysis: glucose and {{c1::glucose 6-phosphate}} are aldoses too', 'R-detalhe', A_, 'aldoses da via', 30, "P1 2020 (falso)",
    extra='Fructose 6-phosphate, fructose 1,6-bisphosphate and dihydroxyacetone phosphate are ketoses.', itens=['F13-2'], lacuna=LAC_),
 au('passos-pagamento', ORG('<b>Payoff phase</b>, twice per glucose:<br><br>- 1,3-bisphosphoglycerate → 3-phosphoglycerate, first ATP: {{c1::phosphoglycerate kinase}}<br>- 3- → 2-phosphoglycerate: {{c1::phosphoglycerate mutase}}<br>- 2-phosphoglycerate → phosphoenolpyruvate, loses water: {{c1::enolase}}<br>- phosphoenolpyruvate → pyruvate, second ATP: {{c1::pyruvate kinase}}') + '<br>' + IMG(19), 'V-pilar', A_, 'fase de pagamento', 19, "lâminas 19 e 43; q-0397",
    extra='Before these steps, glyceraldehyde 3-phosphate dehydrogenase makes 1,3-bisphosphoglycerate and NADH.', itens=['L19', 'L43', 'Q0397', 'F44-1'], organizador=True, lacuna=LAC_),
 au('gapdh', '<b>Glyceraldehyde 3-phosphate dehydrogenase</b> oxidizes the aldehyde bound to its cysteine as a thioester while reducing NAD+, and Pi then forms the high-energy {{c1::acyl phosphate}} of 1,3-bisphosphoglycerate', 'V-pilar', A_, 'mecanismo da GAPDH', 37, "lâminas 34, 36 e 37; Marzzoco cap. 9",
    extra='Aldehyde oxidation is favorable and pays for the acyl phosphate through the thioester.<br>Iodoacetate, which blocks SH groups, inhibits it.<br><br>' + IMG(37), itens=['L37', 'L34', 'L36', 'BL3'], lacuna=LAC_),
 ak('ak-gapdh', 1474164865360, 'A-aula', A_, 'GAPDH', 34, "lâmina 34", itens=['L34']),
 ak('ak-gapdh-nadh', 1474164867965, 'A-aula', A_, 'GAPDH faz NADH', 34, "lâmina 34", itens=['L34']),
 ak('ak-pgk', 1474164871257, 'A-aula', A_, 'fosfoglicerato cinase', 38, "lâmina 38", itens=['L38']),
 ak('ak-mutase', 1474164904756, 'A-aula', A_, 'mutase', 39, "lâmina 39", itens=['L39']),
 ak('ak-enolase', 1474164907315, 'A-aula', A_, 'enolase', 40, "lâmina 40", itens=['L40']),
 ak('ak-pk', 1474164916236, 'A-aula', A_, 'piruvato cinase', 41, "lâmina 41", itens=['L41']),
 ak('ak-atp-produzido', 1474164935062, 'A-aula', A_, 'passos que fazem ATP', 38, "lâminas 38 e 41", itens=['L38', 'L41']),
 ak('ak-r-gapdh', 1556595862320, 'A-aula', A_, 'reação da GAPDH', 34, "lâmina 34", origin='AnKing-MCAT', itens=['L34']),
 ak('ak-r-mutase', 1556595950746, 'A-aula', A_, 'reação da mutase', 39, "lâmina 39", origin='AnKing-MCAT', itens=['L39']),
 ak('ak-r-enolase', 1556595983138, 'A-aula', A_, 'reação da enolase', 40, "lâmina 40", origin='AnKing-MCAT', itens=['L40']),
 ak('ak-r-pk', 1556596013406, 'A-aula', A_, 'reação da piruvato cinase', 41, "lâmina 41", origin='AnKing-MCAT', itens=['L41']),
 au('nivel-substrato', 'Making ATP by moving a phosphate from a high-energy intermediate (1,3-bisphosphoglycerate, phosphoenolpyruvate) straight to ADP is {{c1::substrate-level}} <b>phosphorylation</b>', 'V-pilar', A_, 'fosforilação ao nível do substrato', 38, "lâminas 38 e 43",
    extra='Unlike oxidative phosphorylation, it needs no membrane or O2.<br><br>' + IMG(43), itens=['L38', 'L43', 'L33'], lacuna=LAC_),
 au('mutase-enolase', 'Moving the phosphate to C2 (mutase) and removing water (<b>enolase</b>) turns a low-energy phosphate ester into the high-energy {{c1::enol phosphate}} of phosphoenolpyruvate', 'A-aula', A_, 'mutase + enolase criam o PEP', 40, "lâminas 39 e 40; resumo P2",
    extra='The mutase passes through 2,3-bisphosphoglycerate; fluoride inhibits enolase.', itens=['L39', 'L40', 'F45-2'], lacuna=LAC_),
 au('pk-tautomero', 'The <b>pyruvate kinase</b> step is highly exergonic and irreversible because the enol pyruvate formed converts spontaneously to the more stable {{c1::keto}} form', 'V-pilar', A_, 'piruvato cinase irreversível', 41, "lâminas 41 e 42",
    extra='This makes the second ATP of the payoff phase.', itens=['L41', 'L42'], lacuna=LAC_),
 au('ligacoes', ORG('<b>Glycolytic phosphate bonds</b>:<br><br>- phosphoenolpyruvate: {{c1::enol phosphate}}<br>- 1,3-bisphosphoglycerate, at C1: {{c1::acyl phosphate}}<br>- glucose 6-phosphate: phosphate {{c1::ester}}'), 'A-aula', A_, 'tipos de ligação fosfato', 33, "lista IQUSP (q. 3); lâmina 33",
    extra='The first two are high-energy and phosphorylate ADP; the ester is low-energy.<br>The vitamin needed is niacin (NAD+).', itens=['F4-3', 'L33'], organizador=True, lacuna=LAC_),
 au('arseniato', '<b>Arsenate</b> replaces Pi at glyceraldehyde 3-phosphate dehydrogenase, forming an unstable product that hydrolyzes, so that step yields no {{c1::ATP}}', 'A-aula', A_, 'arseniato na GAPDH', 35, "lâmina 35; lista IQUSP",
    extra='Glycolysis continues but the net ATP falls to zero; red blood cells, which rely only on glycolysis, are hit hardest.', itens=['L35', 'F4-9'], lacuna=LAC_),
 au('hemacia-pep', 'A compound that destroys <b>phosphoenolpyruvate</b> mainly harms red blood cells, because without mitochondria they make ATP {{c1::only}} through glycolysis', 'A-aula', A_, 'hemácia depende da glicólise', 41, "q-0285; caderno P2 q128",
    extra='No pyruvate kinase step means no net ATP from glycolysis.', itens=['Q0285', 'F48-1'], lacuna=LAC_),
 au('nad-limitante', '<b>NAD+</b> is scarce (about 0.8 mmol/kg of muscle) while ATP turnover in a sprint reaches 125 mmol/kg/min, so glycolysis stops unless NADH is {{c1::reoxidized}} as fast as it forms', 'V-pilar', A_, 'NAD+ é gargalo', 45, "lâminas 45 e 46; Marzzoco cap. 9",
    extra='That is the purpose of lactate or ethanol formation.', itens=['L45', 'L46', 'L16'], lacuna=LAC_),
 sh(1791647351570, 'azul', A_, 'LDH', 44, "nota NEBLI viva: lâminas 44 e 47", itens=['L44', 'L47']),
 sh(1791647351746, 'azul', A_, 'piruvato → lactato regenera NAD+', 44, "nota NEBLI viva: lâmina 44", itens=['L44']),
 au('fermentacao-alcoolica', 'In <b>alcoholic fermentation</b>, pyruvate is first {{c1::decarboxylated}} to acetaldehyde, which then takes the electrons of NADH and becomes ethanol', 'A-aula', A_, 'fermentação alcoólica', 51, "lâmina 51; resumo P2",
    extra='Yeast use it to make bread rise and drinks; the decarboxylase uses thiamine pyrophosphate.', itens=['F44-3', 'L51'], lacuna=LAC_),
 ak('ak-etanol', 1556562467041, 'A-aula', A_, 'acetaldeído → etanol', 51, "lâmina 51", origin='AnKing-MCAT', itens=['L51']),
 au('nad-fad', 'In reduction, <b>NAD+</b> takes two electrons and {{c1::one}} proton, while FAD takes two electrons and two protons', 'R-detalhe', A_, 'NAD+ × FAD', 44, "resumo P2",
    extra='The second proton released by the substrate goes to the solution.', itens=['F44-2'], lacuna=LAC_),
 au('quem-fermenta', '<b>Lactic fermentation</b> supplies ATP in red blood cells, fast-twitch {{c1::white}} fibers and muscle in intense effort', 'A-aula', A_, 'quem faz lactato', 47, "lâmina 47; resumo P2",
    extra='In aerobes it happens when NADH is made faster than O2 can reoxidize it.', itens=['L47'], lacuna=LAC_),
 au('lactato-equacao', '<b>Anaerobic glycolysis</b>: glucose + 2 ADP + 2 Pi → 2 {{c1::lactate}} + 2 ATP + 2 H2O, with no net NADH', 'A-aula', A_, 'equação da glicólise anaeróbia', 48, "lâmina 48",
    extra='The 2 NADH made are spent reducing the 2 pyruvate.', itens=['L48'], lacuna=LAC_),
 ak('ak-anaer-2atp', 1474164557796, 'A-aula', A_, '2 ATP anaeróbio', 48, "lâmina 48", itens=['L48']),
 ak('ak-anaer-0nadh', 1474164561899, 'A-aula', A_, '0 NADH anaeróbio', 48, "lâmina 48", itens=['L48']),
 au('acidose', 'In intense effort, lactate leaves the muscle together with {{c1::H+}}, and <b>muscle pH</b> falling from 7.1 to about 6.5 inhibits phosphofructokinase and causes pain', 'A-aula', A_, 'lactato, H+ e pH', 49, "lâminas 49, 50 e 60; Marzzoco cap. 9",
    extra='The H+ come mostly from ATP hydrolysis, not from "lactic acid".', itens=['L49', 'L50', 'L60', 'BL4'], lacuna=LAC_),
 au('pasteur', 'Without O2, cells consume much more <b>glucose</b> because glycolysis gives only 2 ATP per glucose, and the falling ATP/ADP ratio activates {{c1::phosphofructokinase-1}} (Pasteur effect)', 'V-prova', A_, 'efeito Pasteur', 52, "lâmina 52; q-0292, q-0282, q-0401; P2 turma 95",
    extra='With O2, the high ATP and citrate made by oxidation slow phosphofructokinase-1 again.<br>Oligomycin, blocking mitochondrial ATP, has the same effect in yeast.', itens=['L52', 'Q0292', 'Q0282', 'Q0401', 'F47-1', 'F4-8', 'F48-1'], lacuna=LAC_),
 au('velocidade', ORG('<b>Muscle energy systems</b>:<br><br>- ATP-phosphocreatine, fastest: lasts {{c1::seconds}} (sprint)<br>- glycolysis to lactate: about {{c1::1-2 minutes}}<br>- oxidative phosphorylation, slowest: lasts {{c1::hours}} (walking)'), 'A-aula', A_, 'sistemas energéticos', 53, "lâminas 53-58",
    extra='Anaerobic glycolysis makes ATP up to 100 times faster than oxidation but with a low yield.', itens=['L53', 'L54', 'L55', 'L56', 'L57', 'L58'], organizador=True, lacuna=LAC_),
 au('rendimento', 'Glucose → 2 lactate releases about 196 kJ/mol, of which 2 ATP keep about 62 kJ: an <b>efficiency</b> of about {{c1::31}}%', 'A-aula', A_, 'rendimento da fermentação', 48, "resumo P2; lista IQUSP",
    extra='Each ATP stores about 31 kJ/mol.', itens=['F44-4', 'F4-4'], lacuna=LAC_),
 au('hemacia-19', 'Counting NADH = 3 ATP, a <b>liver cell</b> gets 38 ATP per glucose and a red blood cell only 2, so the red cell must burn {{c1::19}} glucoses to match', 'V-prova', A_, '19 glicoses', 48, "q-0321; caderno P2 q8",
    extra='38 / 2 = 19; the liver uses the malate-aspartate shuttle.', itens=['Q0321', 'F48-1'], lacuna=LAC_),
 au('fibras', 'Fast-twitch white <b>fibers</b> have little myoglobin and few mitochondria and rely on glycolysis, while dark slow fibers rely on {{c1::aerobic oxidation}}', 'A-aula', A_, 'fibras brancas × escuras', 61, "lâmina 61",
    extra='Chicken breast is white and explosive; the flight muscle of migratory birds is dark and tireless.', itens=['L61'], lacuna=LAC_),
 au('pontos-controle', '<b>Glycolysis</b> is controlled at its three {{c1::irreversible}} steps: hexokinase, phosphofructokinase-1 and pyruvate kinase', 'V-pilar', A_, 'três pontos de controle', 63, "lâminas 62-64 e 78; lista IQUSP",
    extra='In the steady state the flux varies with the cell\'s needs.', itens=['L63', 'L64', 'L78', 'L62', 'F4-1'], lacuna=LAC_),
 ak('ak-tres-reguladoras', 1556595607274, 'A-aula', A_, 'três reguladoras', 63, "lâmina 63", origin='AnKing-MCAT', itens=['L63']),
 au('alosterica', 'An <b>allosteric enzyme</b> has a sigmoid rate curve; a positive modulator shifts it to the {{c1::left}} (lower K0.5) and a negative one to the right', 'A-aula', A_, 'curva alostérica', 69, "lâminas 65, 68-70",
    extra='K0.5 replaces the Michaelis constant for sigmoid kinetics.', itens=['L69', 'L65', 'L68', 'L70'], lacuna=LAC_),
 ak('ak-sigmoide', 1472426633744, 'A-aula', A_, 'cinética sigmoide', 68, "lâmina 68", itens=['L68']),
 au('retroinibicao', 'In <b>feedback inhibition</b>, the end product of a pathway (isoleucine) inhibits its {{c1::first}} enzyme (threonine dehydratase)', 'A-aula', A_, 'retroinibição', 67, "lâmina 67",
    extra='Controlling the first step avoids accumulating intermediates.', itens=['L67'], lacuna=LAC_),
 au('estrategias-reg', ORG('<b>Metabolic regulation</b> acts on:<br><br>- enzyme amount: {{c1::gene expression}}<br>- enzyme activity: allosteric modulation and {{c1::covalent modification}}<br>- location: {{c1::compartmentalization}}<br>- signals: hormones and coenzyme levels'), 'A-aula', A_, 'estratégias de regulação', 87, "lâminas 71, 87 e 88",
    extra='Changing enzyme amount is slow; changing activity is fast.', itens=['L87', 'L88', 'L71'], organizador=True, lacuna=LAC_),
 sh(1791647344895, 'azul', A_, 'fosforilase ativada por fosforilação', 72, "nota NEBLI viva: lâmina 72", itens=['L72']),
 au('hk-gk', ORG('<b>Glucose phosphorylation</b> by tissue:<br><br>- most tissues, low Km, inhibited by glucose 6-phosphate: {{c1::hexokinase}}<br>- liver and β cells, Km about 15 mM, not inhibited: {{c1::glucokinase}}'), 'V-pilar', A_, 'hexocinase × glicocinase', 76, "lâminas 74-76; lista IQUSP",
    extra='Product inhibition stops tissues from taking glucose they do not use.', itens=['L74', 'L75', 'L76', 'F4-5'], organizador=True, lacuna=LAC_),
 au('gk-esponja', 'With low affinity and high capacity, <b>glucokinase</b> keeps the liver phosphorylating glucose after a carbohydrate meal and works mainly after meals, when blood glucose is {{c1::elevated}}', 'V-prova', A_, 'fígado como esponja', 75, "lâminas 75 e 76; P1 2020",
    extra='In fasting it barely acts, sparing blood glucose for the brain.', itens=['L75', 'L76', 'F13-1'], lacuna=LAC_),
 ak('ak-hk-g6p', 1474164716617, 'A-aula', A_, 'hexocinase inibida por G6P', 74, "lâmina 74", itens=['L74']),
 ak('ak-hk-vmax', 1474164683962, 'A-aula', A_, 'hexocinase Vmax baixa', 76, "lâmina 76", itens=['L76']),
 sh(1794621331111, 'azul', A_, 'glicocinase Vmax alta', 76, 'nota NEBLI viva de outra aula', itens=['L76']),
 ak('ak-hk-g6p-mcat', 1556853600255, 'A-aula', A_, 'G6P inibe hexocinase', 74, "lâmina 74", origin='AnKing-MCAT', itens=['L74']),
 sh(1791647346871, 'azul', A_, 'hexocinase Km baixo', 76, "nota NEBLI viva: lâmina 76", itens=['L76']),
 sh(1791647346746, 'azul', A_, 'glicocinase Km alto', 76, "nota NEBLI viva: lâmina 76", itens=['L76']),
 sh(1791647346994, 'azul', A_, 'glicocinase não inibida por G6P', 75, "nota NEBLI viva: lâmina 75", itens=['L75']),
 sh(1792240368267, 'azul', A_, 'órgãos com glicocinase', 75, "nota NEBLI viva: lâmina 75", itens=['L75']),
 au('pfk-reg', ORG('<b>Phosphofructokinase-1</b> modulators:<br><br>- inhibitors, signs of plenty: ATP and {{c1::citrate}}<br>- activators, signs of need: AMP and {{c1::fructose 2,6-bisphosphate}}') + '<br>' + IMG(80), 'V-pilar', A_, 'reguladores da PFK-1', 80, "lâminas 79, 80, 93 e 77; q-0279",
    extra='It is the main control valve of glycolysis.', itens=['L80', 'L79', 'L93', 'L77', 'Q0279'], organizador=True, lacuna=LAC_),
 au('pfk-atp-curva', 'At high <b>ATP</b>, phosphofructokinase-1 needs more fructose 6-phosphate for the same rate, because ATP is both its substrate and an {{c1::allosteric inhibitor}}', 'A-aula', A_, 'curva da PFK-1 com ATP', 81, "lâmina 81; caderno P2 q127",
    extra='Fructose 2,6-bisphosphate reverses the inhibition and moves the curve back to the left.<br><br>' + IMG(81), itens=['L81', 'F48-2'], lacuna=LAC_),
 sh(1791647347370, 'azul', A_, 'PFK-1 limitante', 79, "nota NEBLI viva: lâmina 79", itens=['L79']),
 sh(1791647347871, 'azul', A_, 'ATP e citrato inibem PFK-1', 80, "nota NEBLI viva: lâmina 80; q-0279", itens=['L80', 'Q0279']),
 sh(1791647347996, 'azul', A_, 'AMP e F2,6BP ativam PFK-1', 80, "nota NEBLI viva: lâmina 80; q-0279", itens=['L80', 'Q0279']),
 ak('ak-pfk-inib-mcat', 1556855694244, 'A-aula', A_, 'ATP e citrato inibem', 80, "lâmina 80", origin='AnKing-MCAT', itens=['L80']),
 ak('ak-pfk-ativ-mcat', 1556856934734, 'A-aula', A_, 'AMP e F2,6BP ativam', 80, "lâmina 80", origin='AnKing-MCAT', itens=['L80']),
 ak('ak-f26bp-anula', 1474209244126, 'A-aula', A_, 'F2,6BP anula ATP', 81, "lâmina 81", itens=['L81']),
 au('f26bp', '<b>Fructose 2,6-bisphosphate</b>, made by phosphofructokinase-2, is not a glycolytic intermediate but a strong {{c1::activator}} of phosphofructokinase-1', 'V-pilar', A_, 'F2,6BP ativa PFK-1', 83, "lâminas 82 e 83",
    extra='Its second phosphate is at C2, not C1 as in fructose 1,6-bisphosphate.', itens=['L83', 'L82'], lacuna=LAC_),
 au('f26bp-duas', '<b>Fructose 2,6-bisphosphate</b> acts on two enzymes: it activates phosphofructokinase-1 and {{c1::inhibits}} fructose 1,6-bisphosphatase of gluconeogenesis', 'V-prova', A_, 'F2,6BP: duas enzimas', 83, "q-0395; caderno P2 q132; q-0401",
    extra='So the same signal turns glycolysis on and gluconeogenesis off.', itens=['Q0395', 'F48-2', 'Q0401'], lacuna=LAC_),
 sh(1792241690195, 'azul', A_, 'PFK-2 faz F2,6BP', 83, "nota NEBLI viva: lâmina 83", itens=['L83']),
 sh(1791647347495, 'azul', A_, 'enzima bifuncional', 85, "nota NEBLI viva: lâmina 85", itens=['L85']),
 sh(1791647347621, 'azul', A_, 'glucagon → FBPase-2', 84, "nota NEBLI viva: lâminas 84 e 85", itens=['L84', 'L85']),
 sh(1791729318014, 'azul', A_, 'insulina → PFK-2', 85, "nota NEBLI viva: lâmina 85", itens=['L85']),
 sh(1791647347746, 'azul', A_, 'PFK-2 estimula glicólise', 85, "nota NEBLI viva: lâmina 85", itens=['L85']),
 sh(1791729320461, 'azul', A_, 'glucagon baixa F2,6BP', 84, "nota NEBLI viva: lâmina 84", itens=['L84']),
 sh(1791647348120, 'azul', A_, 'F2,6BP inibe FBPase-1', 83, "nota NEBLI viva: q-0395", itens=['Q0395']),
 au('glucagon-f26bp', 'In the <b>liver</b>, glucagon raises cAMP and protein kinase A phosphorylates the bifunctional enzyme, switching it to its {{c1::phosphatase}} activity: less fructose 2,6-bisphosphate, less glycolysis', 'V-pilar', A_, 'glucagon desliga a glicólise hepática', 84, "lâminas 84, 85 e 90; lista IQUSP",
    extra='Insulin activates a phosphatase that removes this phosphate and restores the kinase activity.<br><br>' + IMG(85), itens=['L84', 'L85', 'L90', 'F4-7'], lacuna=LAC_),
 au('tecido-pfk2', 'The effect of phosphorylating PFK-2 (phosphofructokinase-2) is <b>tissue-specific</b>: in liver glucagon lowers fructose 2,6-bisphosphate, while in heart adrenaline {{c1::activates}} PFK-2 and glycolysis', 'A-aula', A_, 'efeito tecido-específico', 92, "lâminas 89, 91 e 92",
    extra='Skeletal muscle in exercise relies more on Ca2+ and AMP.', itens=['L92', 'L89', 'L91'], lacuna=LAC_),
 au('pk-feedforward', '<b>Pyruvate kinase</b> is activated by fructose 1,6-bisphosphate made upstream ({{c1::feed-forward}}) and inhibited by ATP; when it is blocked, phosphoenolpyruvate accumulates', 'V-pilar', A_, 'regulação da piruvato cinase', 94, "lâmina 94; lista IQUSP",
    extra='In liver, alanine also inhibits it.', itens=['L94', 'F4-6'], lacuna=LAC_),
 ak('ak-pk-atp', 1474164928483, 'A-aula', A_, 'PK inibida por ATP e alanina', 94, "lâmina 94", itens=['L94']),
 ak('ak-pk-f16', 1474164932526, 'A-aula', A_, 'PK ativada por F1,6BP', 94, "lâmina 94", itens=['L94']),
 ak('ak-pk-atp-mcat', 1556856958420, 'A-aula', A_, 'PK inibida por ATP', 94, "lâmina 94", origin='AnKing-MCAT', itens=['L94']),
 ak('ak-pk-f16-mcat', 1556857003733, 'A-aula', A_, 'PK ativada por F1,6BP', 94, "lâmina 94", origin='AnKing-MCAT', itens=['L94']),
 au('rev28-01', 'Digesting sucrose gives glucose plus {{c1::fructose}}, and digesting lactose gives glucose plus {{c2::galactose}}', 'A-aula', A_, 'rev28-01', 3, 'revisor: L3 + RESUMO_UC01_P2 intro + Marzzoco 9.1 (produtos da digestão)', extra='Only monosaccharides are absorbed; fructose and galactose enter glycolysis by other routes (another lesson).', itens=['L3'], lacuna=LAC_),
 au('rev28-02', ORG('<b>Sodium-glucose cotransporters</b>:<br><br>- intestine, absorption, very high affinity: {{c1::SGLT1}}<br>- kidney, reabsorption, low affinity: {{c1::SGLT2}}'), 'A-aula', A_, 'rev28-02', 11, 'revisor: L11 (tabela SGLT1 × SGLT2)', extra='Both are driven by the Na+ gradient (secondary active transport), and the glucose then leaves through GLUT2.', itens=['L11'], organizador=True, lacuna=LAC_),
 au('rev28-03', '<b>Kinases</b> use ATP bound to {{c1::Mg2+}}, which shields the negative charges of the phosphates and lets a hydroxyl of the substrate attack the γ phosphorus', 'A-aula', A_, 'rev28-03', 21, 'revisor: L21-L23 (escudo de Mg2+, três lâminas)', extra='In hexokinase the attacking group is the C6 hydroxyl of glucose; in PFK-1 it is the C1 hydroxyl of fructose 6-phosphate.<br>Without the shield, the charges repel the substrate.', itens=['L21', 'L22', 'L23'], lacuna=LAC_),
 au('rev28-04', 'Hydrolysis of <b>phosphoenolpyruvate</b> releases more energy than that of {{c1::1,3-bisphosphoglycerate}}, which releases more than ATP, and ATP more than glucose 6-phosphate', 'A-aula', A_, 'rev28-04', 33, 'revisor: L33 (escala de energia de hidrólise)', extra='Above ATP: phosphoenolpyruvate (about −62 kJ/mol), 1,3-bisphosphoglycerate (−49), phosphocreatine (−43). They can phosphorylate ADP; the ester cannot.<br><br>[recortar a lâmina 33 do slides.pdf]', itens=['L33'], lacuna=LAC_),
 au('rev28-05', ORG('<b>ATP production rate</b> of muscle systems:<br><br>- ATP-phosphocreatine: {{c1::9-10}} ATP/s<br>- glycolysis to lactate: {{c1::2-3}} ATP/s<br>- oxidative phosphorylation: {{c1::0.5-1}} ATP/s'), 'A-aula', A_, 'rev28-05', 53, 'revisor: L53-L55 (velocidades em ATP/s)', extra='The faster the system, the shorter it lasts: seconds, 1-2 minutes, hours.', itens=['L53', 'L54', 'L55'], organizador=True, lacuna=LAC_),
 au('rev28-06', 'The phosphatase half of the bifunctional enzyme removes the C2 phosphate of fructose 2,6-bisphosphate, giving {{c1::fructose 6-phosphate}} and Pi', 'A-aula', A_, 'rev28-06', 85, 'revisor: L84-L85 + Fred seção Glicólise q7 (reação da FBPase-2)', extra='The kinase half does the reverse: fructose 6-phosphate + ATP → fructose 2,6-bisphosphate + ADP.<br>Which half is on depends on phosphorylation by protein kinase A.', itens=['L84', 'L85', 'F4-7'], lacuna=LAC_),
 au('rev28-07', ORG('<b>Glycolysis</b> reactions numbered 1 to 10:<br><br>- ATP spent, irreversible: {{c1::1}} and {{c1::3}}<br>- NADH made with Pi: {{c1::6}}<br>- ATP made at the substrate level: {{c1::7}} and {{c1::10}}'), 'A-aula', A_, 'rev28-07', 19, 'revisor: Lâminas 18-19 + q-0395/q-0397/q-0132 (numeração 1-10 do Mapa)', extra='Order: 1 hexokinase, 2 phosphoglucose isomerase, 3 PFK-1, 4 aldolase, 5 triose phosphate isomerase, 6 glyceraldehyde 3-phosphate dehydrogenase, 7 phosphoglycerate kinase, 8 mutase, 9 enolase, 10 pyruvate kinase.<br><br><img src="bq28-s19.png" style="width:100%;max-width:700px;height:auto">', itens=['Q0395', 'Q0397', 'F48-2', 'L18', 'L19'], organizador=True, lacuna=LAC_),
 au('rev28-08', '<b>Oligomycin</b> blocks the {{c1::ATP synthase}}, so yeast on glucose must make all their ATP by glycolysis, and the falling ATP/ADP ratio activates phosphofructokinase-1, raising glucose consumption', 'A-aula', A_, 'rev28-08', 52, 'revisor: q-0282 3.1 + caderno q126 3.1 + P2 turma 95 q3.1 (oligomicina com glico', extra='Alcoholic fermentation reoxidizes NADH, so glycolysis keeps going.<br>Each glucose gives only 2 ATP instead of about 30, so consumption rises and growth continues.', itens=['Q0282', 'F47-1', 'F48-1'], lacuna=LAC_),
 au('rev28-09', 'Yeast on <b>glycerol</b> cannot grow with oligomycin, because converting glycerol 3-phosphate to dihydroxyacetone phosphate hands electrons to the {{c1::respiratory chain}}', 'A-aula', A_, 'rev28-09', 52, 'revisor: q-0282 3.2 + caderno q126 3.2 + P2 turma 95 q3.2 (glicerol)', extra='Glycerol 3-phosphate dehydrogenase is mitochondrial and linked to FAD: with the chain stopped it stalls and no glycolytic ATP is made.<br>On glucose, glycolysis alone still gives ATP.', itens=['Q0282', 'F48-1'], lacuna=LAC_),
 au('rev28-10', 'When <b>NADH</b> accumulates in the cytosol, pyruvate is reduced and the blood level of {{c1::lactate}} rises', 'A-aula', A_, 'rev28-10', 45, 'revisor: q-0401 III (NADH acumulado aumenta lactato)', extra='This reduction is what reoxidizes NADH to NAD+ when O2 is short.<br>It is the same push whenever NADH is made faster than the chain can use it.', itens=['Q0401'], lacuna=LAC_),
 au('rev28-11', 'Both neurons and red blood cells depend on glucose, but only red blood cells rely on glycolysis alone, because only neurons have {{c1::mitochondria}}', 'A-aula', A_, 'rev28-11', 47, 'revisor: q-0401 VI + RESUMO_UC01_P2_completo (cérebro × hemácia)', extra='Neurons regenerate NAD+ and make most of their ATP by oxidative phosphorylation.<br>Red blood cells regenerate NAD+ only by lactic fermentation.', itens=['Q0401'], lacuna=LAC_),
 au('rev28-12', 'If an enzyme needs one deprotonated group with a pK (acid dissociation constant) of 4, like a glutamate carboxyl, it has {{c1::half}} of its maximal activity at pH 4 and nearly full activity from about pH 6 up to its stability limit', 'A-aula', A_, 'rev28-12', 81, 'revisor: Caderno q127 4.5 + P2 turma 95 q4.5 (atividade × pH)', extra='At pH = pK, half of the group is deprotonated; two pH units above, 99%.<br>PFK-1 is stable from pH 2 to 9, so the curve rises like a sigmoid and stays on a plateau up to pH 9.', itens=['F48-2'], lacuna=LAC_),
 au('rev28-13', '<b>NAD+</b>, needed for the glyceraldehyde 3-phosphate dehydrogenase step of glycolysis, is made from the vitamin {{c1::niacin}}', 'A-aula', A_, 'rev28-13', 34, 'revisor: Fred seção Glicólise q3 (vitamina)', extra='Nicotinamide is the amide form of niacin (vitamin B3).<br>FAD, the other dehydrogenase coenzyme, comes from riboflavin (B2).', itens=['F4-3'], lacuna=LAC_),
 au('rev28-14', 'Glucose → 2 lactate releases about 47 kcal/mol and each ATP stores about 8 kcal/mol, so the two ATP of glycolysis save about {{c1::34}}% of the energy', 'A-aula', A_, 'rev28-14', 48, 'revisor: Fred seção Glicólise q4b (cálculo em calorias)', extra='2 × 8 = 16 kcal out of 47 kcal.<br>In kJ the lecture summary gives 62 of 196, about 31.6%.', itens=['F4-4'], lacuna=LAC_),
 au('rev28-15', ORG('<b>Glycolysis</b> in four events:<br><br>- phosphorylation twice, spending 2 ATP: makes {{c1::fructose 1,6-bisphosphate}}<br>- cleavage into two phosphorylated {{c1::trioses}}<br>- oxidation plus phosphorylation by Pi: makes {{c1::1,3-bisphosphoglycerate}}<br>- transfer of 4 phosphates to ADP: 4 ATP and 2 pyruvate'), 'A-aula', A_, 'rev28-15', 17, 'revisor: RESUMO_UC01_P2 Aula 12: quatro eventos (F44-1)', extra='These four events take 10 reactions.<br>The first two form the preparatory phase, the last two the payoff phase.', itens=['F44-1'], organizador=True, lacuna=LAC_),
 sh(1791647346246, 'azul', A_, 'AnKing 1462809498251', 11, 'nota NEBLI viva de outra aula', itens=['L11']),
 sh(1791647346370, 'azul', A_, 'AnKing 1462809626737', 11, 'nota NEBLI viva de outra aula', itens=['L11']),
 sh(1791647346120, 'azul', A_, 'AnKing 1462809621604', 11, 'nota NEBLI viva de outra aula', itens=['L11', 'L12']),
 sh(1791054011372, 'azul', A_, 'AnKing 1462128186045', 11, 'nota NEBLI viva de outra aula', itens=['L11']),
 ak('ak-1479267261208', 1479267261208, 'A-aula', A_, 'AnKing 1479267261208', 2, 'F-09 e revisor: AnKing em volume para L2', itens=['L2', 'BL1']),
 ak('ak-1479267263688', 1479267263688, 'A-aula', A_, 'AnKing 1479267263688', 2, 'F-09 e revisor: AnKing em volume para L2', itens=['L2', 'BL1']),
 ak('ak-1474164774907', 1474164774907, 'A-aula', A_, 'AnKing 1474164774907', 92, 'F-09 e revisor: AnKing em volume para L92', itens=['L92']),
 ak('ak-1556597012755', 1556597012755, 'A-aula', A_, 'AnKing 1556597012755', 17, 'F-09 e revisor: AnKing em volume para L17', origin='AnKing-MCAT', itens=['L17', 'L18']),
 ak('ak-1556597547054', 1556597547054, 'A-aula', A_, 'AnKing 1556597547054', 26, 'F-09 e revisor: AnKing em volume para L17', origin='AnKing-MCAT', itens=['L17', 'L26']),
 ak('ak-1556597569744', 1556597569744, 'A-aula', A_, 'AnKing 1556597569744', 38, 'F-09 e revisor: AnKing em volume para L38', origin='AnKing-MCAT', itens=['L38']),
 ak('ak-1556597641771', 1556597641771, 'A-aula', A_, 'AnKing 1556597641771', 41, 'F-09 e revisor: AnKing em volume para L41', origin='AnKing-MCAT', itens=['L41']),
 ak('ak-1556597863887', 1556597863887, 'A-aula', A_, 'AnKing 1556597863887', 34, 'F-09 e revisor: AnKing em volume para L34', origin='AnKing-MCAT', itens=['L34']),
 ak('ak-1462128231420', 1462128231420, 'A-aula', A_, 'AnKing 1462128231420', 85, 'F-09 e revisor: AnKing em volume para L85', itens=['L85']),
]

finalizar(CARDS, HERE, BUSCA)

CORRECOES_REV = {"cerebro-glicose": ["The <b>brain</b> uses about {{c1::50-60%}} of the glucose in the blood, and red blood cells have glucose as their only fuel", "Red blood cells have no mitochondria; the brain stores almost no fuel."], "digestao": ["<div data-nebli-organizacao=\"true\"><b>Carbohydrate digestion</b> before absorption:<br><br>- monosaccharides: absorbed directly, no hydrolysis needed<br>- disaccharides: split by enzymes on the {{c1::brush border}} of the small intestine<br>- starch: amylases of {{c1::saliva}} and pancreatic juice first</div>", "Amylases leave di- and trisaccharides, and the surface enzymes finish them.<br>Only monosaccharides cross the enterocyte membrane."], "glut-saturavel": ["A glucose transporter (<b>GLUT</b>) binds glucose, changes shape and releases it on the other side, so uptake saturates, like an enzyme, and is described by a {{c1::Michaelis constant}} (Km)", "GLUT2 has a high Km (about 15-20 mM), so the liver takes up glucose in proportion to glycemia."], "sglt": ["In the <b>intestine</b> and proximal tubule, a sodium-glucose cotransporter (SGLT) brings glucose in against its gradient, and glucose then leaves to the blood through {{c1::GLUT2}}", "Secondary active transport: the Na+ gradient built by the Na+/K+ pump drives glucose uptake."], "destinos-piruvato": ["<div data-nebli-organizacao=\"true\"><b>Pyruvate</b> fate:<br><br>- animal cells short of O2: {{c1::lactate}}<br>- yeast without O2: {{c1::ethanol}} and CO2<br>- with O2: {{c1::acetyl-CoA}}, into the citric acid cycle</div>", "The fermentations exist to regenerate NAD+; with O2 the respiratory chain does it.<br><br><img src=\"bq28-s44.png\" style=\"width:100%;max-width:700px;height:auto\">"], "hk-mg": ["<b>Hexokinase</b> moves the γ phosphate of Mg-ATP to the {{c1::C6}} hydroxyl of glucose, and the standard free-energy change (ΔG°') of about −16.7 kJ/mol makes the step irreversible", "Mg2+ shields the negative charges of the phosphates, exposing the γ phosphorus to attack.<br>Phosphorylated glucose cannot leave the cell."], "isomerizacao": ["<b>Phosphoglucose isomerase</b> turns the aldose glucose 6-phosphate into the ketose fructose 6-phosphate, which frees {{c1::C1}} for the second phosphorylation", "Standard free-energy change (ΔG°') of about +1.7 kJ/mol: near equilibrium, reversible.<br><br><img src=\"bq28-s24.png\" style=\"width:100%;max-width:700px;height:auto\">"], "puxada": ["<b>Aldolase</b> and triose phosphate isomerase have a positive standard free-energy change, yet run forward because the next enzyme, glyceraldehyde 3-phosphate {{c1::dehydrogenase}}, keeps removing their product", "At equilibrium, fructose 1,6-bisphosphate and dihydroxyacetone phosphate would predominate.<br>Constant removal of the product makes the real ΔG negative."], "ligacoes": ["<div data-nebli-organizacao=\"true\"><b>Glycolytic phosphate bonds</b>:<br><br>- enol phosphate, high energy: {{c1::phosphoenolpyruvate}}<br>- acyl phosphate (anhydride) at C1, high energy: {{c1::1,3-bisphosphoglycerate}}<br>- phosphate ester, low energy: glucose 6-phosphate</div>", "Both high-energy bonds phosphorylate ADP; the ester does not.<br>ATP itself carries phosphoric anhydride bonds."], "arseniato": ["<b>Arsenate</b> replaces Pi at glyceraldehyde 3-phosphate dehydrogenase, and the unstable product breaks down at once, so the {{c1::phosphoglycerate kinase}} step makes no ATP", "Glycolysis keeps running, but its net ATP falls to zero.<br>Red blood cells, with no mitochondria, lose their only ATP source and lyse."], "mutase-enolase": ["The <b>mutase</b> moves the phosphate of 3-phosphoglycerate to {{c1::C2}}, so that enolase can remove water and make the high-energy enol phosphate of phosphoenolpyruvate", "The mutase passes through 2,3-bisphosphoglycerate; fluoride inhibits enolase."], "pk-tautomero": ["The <b>pyruvate kinase</b> step is highly exergonic and irreversible because the enol pyruvate formed becomes the more stable keto form by {{c1::tautomerization}}", "This makes the second ATP of the payoff phase."], "hemacia-pep": ["A drug that degrades <b>phosphoenolpyruvate</b> wipes out the ATP made by {{c1::pyruvate kinase}}, and red blood cells, with no mitochondria, depend only on glycolysis", "Pyruvate kinase makes half of the 4 ATP of glycolysis.<br>Without ATP the cell cannot keep its membrane pumps working, so it lyses."], "nad-fad": ["In reduction, <b>NAD+</b> (nicotinamide adenine dinucleotide) takes two electrons and {{c1::one}} proton, while FAD (flavin adenine dinucleotide) takes two electrons and two protons", "The second proton released by the substrate goes to the solution.<br>NAD+ comes from niacin and FAD from riboflavin."], "nad-limitante": ["Glycolysis can run only as fast as <b>cytosolic</b> {{c1::NAD+}} is regenerated: muscle holds about 0.8 mmol/kg, while ATP turnover in a sprint reaches 125 mmol/kg/min", "NADH must be reoxidized as fast as it forms: by lactate or ethanol formation without O2, by the respiratory chain with O2."], "rendimento": ["Glucose → 2 lactate releases about 196 kJ/mol, and each ATP stores about 31 kJ/mol, so glycolysis captures an <b>efficiency</b> of about {{c1::31.6}}%", "2 ATP × 31 kJ = 62 kJ out of 196 kJ.<br>The IQUSP list gives the same calculation in calories (see the next card)."], "acidose": ["In intense effort, lactate leaves the muscle together with H+, and <b>muscle pH</b> falls from 7.1 to about {{c1::6.5}}, inhibiting phosphofructokinase and causing pain", "The lecture attributes the acidity to lactic acid ionization.<br>Marzzoco: most H+ come from ATP hydrolysis, and lactate formation consumes H+."], "fibras": ["Dark slow muscle fibers are rich in {{c1::myoglobin}} and mitochondria and rely on aerobic oxidation, while white fast fibers have little of both and rely on glycolysis", "Chicken breast is white and explosive; the flight muscle of migratory birds is dark and tireless."], "alosterica": ["A positive modulator shifts the sigmoid rate curve of an <b>allosteric enzyme</b> to the {{c1::left}}", "A negative modulator shifts it to the right.<br>K0.5, the substrate concentration at half-maximal rate, replaces Km for sigmoid curves."], "gk-esponja": ["<b>Glucokinase</b> has low affinity (Km about {{c1::15 mM}}) and high capacity, so the liver phosphorylates glucose mainly after a carbohydrate meal, like a sponge", "In fasting it barely acts, sparing blood glucose for the brain."], "pfk-reg": ["<div data-nebli-organizacao=\"true\"><b>Phosphofructokinase-1</b> modulators:<br><br>- inhibitors, signs of plenty: ATP and {{c1::citrate}}<br>- activators, signs of need: AMP and {{c1::fructose 2,6-bisphosphate}}</div>", "It is the main control valve of glycolysis.<br><br><img src=\"bq28-s80.png\" style=\"width:100%;max-width:700px;height:auto\">"], "f26bp-duas": ["<b>Fructose 2,6-bisphosphate</b> activates phosphofructokinase-1 and, in the opposite direction of the same step, inhibits {{c1::fructose 1,6-bisphosphatase}}", "So the same signal turns glycolysis on and gluconeogenesis off."], "glucagon-f26bp": ["In the <b>liver</b>, glucagon raises cyclic AMP (cAMP) and protein kinase A phosphorylates the bifunctional enzyme, switching it to its {{c1::phosphatase}} activity, so fructose 2,6-bisphosphate falls and glycolysis slows", "Insulin activates a phosphatase that removes this phosphate and restores the kinase activity.<br><br><img src=\"bq28-s85.png\" style=\"width:100%;max-width:700px;height:auto\">"], "tecido-pfk2": ["Phosphorylating <b>PFK-2</b> (phosphofructokinase-2) is <u>tissue-specific</u>: glucagon lowers fructose 2,6-bisphosphate in the liver, while adrenaline raises it in the {{c1::heart}}", "Skeletal muscle in exercise relies more on Ca2+ and AMP."], "pk-feedforward": ["<b>Pyruvate kinase</b> is switched on by fructose 1,6-bisphosphate made upstream, a {{c1::feed-forward}} control, and when ATP inhibits it, {{c2::phosphoenolpyruvate}} piles up behind it", "In liver, alanine also inhibits it."]}
for _k, (_t, _e) in CORRECOES_REV.items():
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"] = _t; _c["extra"] = _e
    _f = next(iter(_c["flags"].values()))
    _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _t))}
next(c for c in CARDS if c["key"] == "ak-glut4")["extra_add"] = "In the lecture table GLUT4 has an intermediate Km (about 5 mM), between GLUT3 (very low) and GLUT2 (about 15-20 mM)."
REESCRITA_MOTIVOS.setdefault("ak-glut4", {})["Extra"] = "linha acrescentada: Km do GLUT4 na tabela da aula (revisor)"

IMG_FLUIDO = True
for _c in CARDS:  # negrito de contexto no primeiro termo, fora da lacuna, quando faltar
    if _c["kind"] == "autoral" and "<b>" not in _re.sub(r"\{\{c\d+::.*?\}\}", "", _c["text"]):
        _t = _c["text"]; _pos = _t.find("{{")
        _m = next((m for m in _re.finditer(r"(?<![<\w/])([A-Za-z][A-Za-z+-]{3,})", _t) if m.start() < (_pos if _pos >= 0 else len(_t)) and not _t[:m.start()].endswith("<") and m.group(1).lower() not in ("with", "when", "from", "that", "this", "while", "into", "because", "only", "both")), None)
        if _m: _c["text"] = _t[:_m.start()] + "<b>" + _m.group(1) + "</b>" + _t[_m.end():]
_FIX = {'ak-glicolise-def': '{{c1::Glycolysis}} is the process in which {{c2::one glucose}} <b>molecule</b> is broken down into {{c2::two pyruvate}} molecules', 'ak-glut2': '<b>GLUT-2</b> is found in the {{c1::liver}} and has a {{c2::low}} affinity for glucose', 'ak-glut4': '<b>GLUT-4</b> is found in {{c1::adipose tissue}} and {{c1::muscle}} and has a {{c2::high}} affinity for glucose', 'ak-citoplasma-mcat': 'Glycolysis, glycogenolysis and fatty acid synthesis occur in the {{c1::cytoplasm}}; the citric acid cycle, oxidative phosphorylation, β-oxidation and pyruvate oxidation occur in the {{c1::mitochondria}} of the <b>cell</b>', 'ak-equacao-mcat': 'Net reaction of <b>glycolysis</b>: glucose + 2 NAD+ + 2 ADP + 2 Pi → 2 {{c1::pyruvate}} + 2 {{c1::ATP}} + 2 {{c1::NADH}} + 2 H2O', 'ak-atp-passos': 'The steps of <b>glycolysis</b> that require ATP are glucose → {{c1::glucose 6-phosphate}} and fructose 6-phosphate → {{c1::fructose 1,6-bisphosphate}}', 'ak-hk': '<b>Glucose</b> is converted to {{c2::glucose 6-phosphate}} by the enzyme {{c1::hexokinase}} in most tissues', 'ak-isomerase': '{{c1::Glucose 6-phosphate}} is converted to {{c2::fructose 6-phosphate}} via an <b>isomerase</b>', 'ak-pfk1-passo': '{{c1::Fructose 6-phosphate}} is converted to {{c2::fructose 1,6-bisphosphate}} via the <b>enzyme</b> {{c3::phosphofructokinase-1}}', 'ak-pfk-comprometido': '{{c1::Phosphofructokinase-1}} is the enzyme that catalyzes the {{c2::committed}} step of <b>glycolysis</b>', 'ak-aldolase': '<b>Fructose 1,6-bisphosphate</b> is converted into {{c1::glyceraldehyde 3-phosphate}} and dihydroxyacetone phosphate by aldolase', 'ak-gapdh': '<b>Glyceraldehyde 3-phosphate</b> is converted into {{c1::1,3-bisphosphoglycerate}} by glyceraldehyde 3-phosphate dehydrogenase', 'ak-pgk': '<b>1,3-Bisphosphoglycerate</b> is converted into {{c1::3-phosphoglycerate}} by phosphoglycerate kinase', 'ak-atp-produzido': 'The steps of <b>glycolysis</b> that produce ATP are 1,3-bisphosphoglycerate → {{c1::3-phosphoglycerate}} and phosphoenolpyruvate → {{c1::pyruvate}}', 'ak-mutase': '<b>3-Phosphoglycerate</b> is converted into {{c1::2-phosphoglycerate}} by phosphoglycerate mutase', 'ak-enolase': '<b>2-Phosphoglycerate</b> is converted into {{c1::phosphoenolpyruvate}} by enolase', 'ak-pk': '{{c1::Phosphoenolpyruvate}} is converted into {{c2::pyruvate}} by the <b>enzyme</b> {{c3::pyruvate kinase}}', 'ak-sigmoide': 'While most enzymatic reactions follow a hyperbolic curve (Michaelis-Menten), {{c2::allosteric}} <b>kinetics</b> follow a {{c1::sigmoidal}} curve', 'ak-hk-g6p-mcat': '{{c2::Hexokinase}} is <b>inhibited</b> by {{c1::glucose 6-phosphate}}', 'ak-hk-vmax': '<b>Hexokinase</b> has a {{c1::low}} maximal velocity (Vmax) relative to glucokinase', 'ak-pfk-inib-mcat': '<b>Phosphofructokinase-1</b> is {{c2::inhibited}} by {{c1::ATP}} and {{c1::citrate}}', 'ak-pfk-ativ-mcat': '<b>Phosphofructokinase-1</b> is {{c2::activated}} by {{c1::AMP}} and {{c1::fructose 2,6-bisphosphate}}', 'ak-pk-atp-mcat': '<b>Pyruvate kinase</b> is {{c2::inhibited}} by {{c1::ATP}}', 'ak-pk-f16-mcat': '<b>Pyruvate kinase</b> is {{c2::activated}} by {{c1::fructose 1,6-bisphosphate}}', 'ak-1462128231420': '<b>Insulin</b> lowers blood glucose by downregulating {{c1::gluconeogenesis}} through increased production of fructose 2,6-bisphosphate'}
_FINAL = {'rev28-03': '<b>Kinases</b> use ATP bound to {{c1::magnesium}} ions (Mg2+), which shield the negative charges of the phosphates and let a hydroxyl of the substrate attack the γ phosphorus', 'rev28-04': 'Hydrolysis of <b>phosphoenolpyruvate</b> releases more energy than that of {{c1::1,3-bisphosphoglycerate}}, which releases more than ATP, and ATP more than glucose 6-phosphate', 'rev28-13': '<b>NAD+</b> (nicotinamide adenine dinucleotide), needed for the glyceraldehyde 3-phosphate dehydrogenase step of glycolysis, is made from the vitamin {{c1::niacin}}', 'rev28-10': 'When <b>NADH</b> (reduced nicotinamide adenine dinucleotide) accumulates in the cytosol, pyruvate is reduced and the blood level of {{c1::lactate}} rises'}
_FINAL_EX = {'rev28-03': 'In hexokinase the attacking group is the C6 hydroxyl of glucose; in PFK-1 it is the C1 hydroxyl of fructose 6-phosphate.<br>Without the shield, the charges repel the substrate.', 'rev28-04': 'Above ATP: phosphoenolpyruvate (about −62 kJ/mol), 1,3-bisphosphoglycerate (−49), phosphocreatine (−43). They can phosphorylate ADP; the ester cannot.', 'rev28-13': 'Nicotinamide is the amide form of niacin (vitamin B3).<br>FAD, the other dehydrogenase coenzyme, comes from riboflavin (B2).', 'rev28-10': 'This reduction is what reoxidizes NADH to NAD+ when O2 is short.<br>It is the same push whenever NADH is made faster than the chain can use it.'}
for _k, _v in _FINAL_EX.items():
    next(c for c in CARDS if c['key'] == _k)['extra'] = _v
for _k, _v in list(_FIX.items()) + list(_FINAL.items()):
    _c = next(c for c in CARDS if c["key"] == _k); _c["text"] = _v
    _f = next(iter(_c["flags"].values()))
    _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _v))}
    if _k in _FIX: REESCRITA_MOTIVOS.setdefault(_k, {})["Text"] = "formatação tirada de dentro das lacunas e lacuna encurtada para até 3 palavras (MODELOS B3 e C1); sentido igual"

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"ak-1556597641771": "ganho: figura da reação da piruvato cinase", "lactato-equacao": "ganho: equação da glicólise anaeróbia; rev28-10 é o NADH acumulado", "ak-1556597547054": "ganho: figura da reação da PFK-1; a outra é a da hexocinase", "ak-1556597569744": "ganho: figura da reação da fosfoglicerato cinase", "ak-gapdh": "ganho: produto da GAPDH; rev28-04 é a escala de energia", "hemacia-pep": "ganho: hemácia sem PEP perde ATP; ak-r-pk é a reação", "aldolase": "ganho: mecanismo aldólico e carbonos de cada triose; ak-aldolase é o produto", "pontos-controle": "ganho: três passos irreversíveis como pontos de controle; hk-mg é a hexocinase", "ak-hk-g6p-mcat": "ganho: inibição pelo produto; ak-hk é a reação", "aldoses-via": "ganho: G6P é aldose; ak-g6p-pentoses é o destino da G6P", "ak-gapdh-nadh": "ganho: NADH sai da GAPDH; equacao é a soma da via", "arseniato": "ganho: arseniato zera o ATP da etapa; equacao-nao-reacao é o ATP para iniciar", "ak-anaer-2atp": "ganho: saldo anaeróbio de ATP; ak-2-nadh é o NADH"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq28-s18.png": "lâmina 18: fase preparatória com as 5 reações e os 2 ATP gastos", "bq28-s19.png": "lâmina 19: fase de pagamento com NADH e os 2 ATP por triose", "bq28-s24.png": "lâmina 24: isomerização G6P (aldose) → F6P (cetose)", "bq28-s28.png": "lâmina 28: aldolase cliva F1,6BP em DHAP (C1-3) e GAP (C4-6)", "bq28-s37.png": "lâmina 37: mecanismo da GAPDH (tio-hemiacetal, tioéster, NADH, Pi)", "bq28-s43.png": "lâmina 43 recortada sem crédito: geração de compostos de alta energia e fosforilação ao nível do substrato", "bq28-s44.png": "lâmina 44 recortada: regeneração do NAD+ por oxidação, fermentação lática e alcoólica", "bq28-s80.png": "lâmina 80: moduladores da PFK-1 (ATP e citrato inibem; AMP, ADP e F2,6BP ativam)", "bq28-s81.png": "lâmina 81: atividade da PFK-1 × F6P com ATP baixo e alto", "bq28-s85.png": "lâmina 85 recortada: PFK-2/FBPase-2, insulina e glucagon"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "glicólise: transporte, 10 reações em duas fases, GAPDH e fosforilação ao nível do substrato, NAD+ e fermentações, glicólise anaeróbia no músculo, regulação (hexocinase × glicocinase, PFK-1, F2,6BP, piruvato cinase)", "centrais": [["via", "estrategia", "equacao", "ak-2-4-atp", "ak-2-nadh", "fases", "passos-preparacao", "passos-pagamento", "ak-glicolise-def"], ["passos", "hk-mg", "pfk-c1", "aldolase", "gapdh", "nivel-substrato", "pk-tautomero"], ["nad", "nad-limitante", "destinos-piruvato", "pasteur", "hemacia-19"], ["glut", "glut"], ["regulacao", "pontos-controle", "hk-gk", "gk-esponja", "pfk-reg", "f26bp", "f26bp-duas", "glucagon-f26bp", "pk-feedforward"]], "exemplos": ["velocidade", "fibras", "acidose", "arseniato"], "outras_aulas": ["regulação hormonal detalhada: UC03", "gliconeogênese: aula 16", "piruvato desidrogenase e Krebs: aulas 17-18"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# F-20261113-CLAUDE-09 (14/11): conferência de fim de UC — redação sem fármaco nem doença, mecanismo igual
_F09 = {'hemacia-pep': ('A compound that degrades <b>phosphoenolpyruvate</b> wipes out the ATP made by {{c1::pyruvate kinase}}, and red blood cells, with no mitochondria, depend only on glycolysis', 'Pyruvate kinase makes half of the 4 ATP of glycolysis.<br>Without ATP the red cell cannot keep its membrane pumps working.')}
for _k, (_t, _e) in _F09.items():
    _c = next(c for c in CARDS if c['key'] == _k); _c['text'] = _t; _c['extra'] = _e

# ── Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01; revisao-bioquimica-uc01-2026-11-14/APLICAR.md e aplicado-bq28.json).
# Um card por fato: AnKing equivalente fica (o porquê do autoral vai ao Extra da cópia); AnKing com ângulo próprio (figura da
# reação para identificar a enzima) fica; os MCAT "requires ATP/produces ADP" que repetem a mesma figura saem. Quadro dos pontos
# de controle no lugar das listas soltas de moduladores (resumo de veterano P2, aula 14). Entre aulas: a BQ28 é dona da hemácia
# 19 glicoses, do efeito Pasteur e do lado glicolítico do F2,6BP (ativa a PFK-1); o lado da FBPase-1 mora na BQ16; escala de
# energia de hidrólise e NAD+/FAD na BQ27; niacina na BQ20; retroinibição e curva alostérica na BQ21.
BQR_ = "revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
BQR_RETIRAR = {
 "ak-tres-reguladoras": ("organizador-uc01", "MCAT só nomeia as três enzimas; o quadro bqr-pontos-controle dá as três com seus moduladores"),
 "pfk-reg": ("organizador-uc01", "mesmos moduladores do par AnKing associado 1791647347871/1791647347996 e da linha da PFK-1 do quadro"),
 "ak-pfk-inib-mcat": ("organizador-uc01", "repete a AnKing associada 1791647347871 (ATP e citrato inibem a PFK-1) e o quadro"),
 "ak-pfk-ativ-mcat": ("organizador-uc01", "repete a AnKing associada 1791647347996 (AMP e F2,6BP ativam a PFK-1) e o quadro"),
 "ak-pk-atp-mcat": ("organizador-uc01", "repete ak-pk-atp (ATP e alanina) e o quadro"),
 "ak-pk-f16-mcat": ("organizador-uc01", "repete ak-pk-f16 (frutose 1,6-bisfosfato) e o quadro"),
 "ak-hk-g6p-mcat": ("organizador-uc01", "repete ak-hk-g6p (G6P inibe a hexocinase) e o quadro"),
 "ak-1556597012755": ("repeticao-bq-uc01", "MCAT de imagem 'requires ATP' da hexocinase: mesma figura de ak-r-hk; o gasto de ATP está em ak-atp-passos"),
 "ak-1556597547054": ("repeticao-bq-uc01", "MCAT de imagem 'requires ATP' da PFK-1: mesma figura de ak-r-pfk; o gasto de ATP está em ak-atp-passos"),
 "ak-1556597569744": ("repeticao-bq-uc01", "MCAT de imagem 'produces ATP' da fosfoglicerato quinase: ak-atp-produzido e ak-pgk cobrem"),
 "ak-1556597641771": ("repeticao-bq-uc01", "MCAT de imagem 'produces ATP' da piruvato quinase: mesma figura de ak-r-pk; ak-atp-produzido cobre"),
 "ak-1556597863887": ("repeticao-bq-uc01", "MCAT de imagem 'requires Pi and NAD+' da GAPDH: mesma figura de ak-r-gapdh; ak-gapdh-nadh e gapdh cobrem"),
 "ak-c6-c3": ("repeticao-bq-uc01", "6 e 3 carbonos saem de 'uma glicose → dois piruvatos' (ak-glicolise-def)"),
 "trinta-reacoes": ("repeticao-bq-uc01", "trívia (10 × 30 reações) sem processo; as 10 reações estão nos quadros passos-preparacao e passos-pagamento"),
 "ak-citoplasma": ("repeticao-bq-uc01", "ak-citoplasma-mcat dá o compartimento de todas as vias (lista IV q1)"),
 "equacao": ("substituido-anking-uc01", "ak-equacao-mcat cobra a mesma equação; o porquê vai ao Extra da cópia"),
 "fases": ("substituido-anking-uc01", "ak-2-4-atp (2 gastos, 4 feitos) e os quadros das duas fases cobrem"),
 "lactato-equacao": ("substituido-anking-uc01", "ak-anaer-2atp e ak-anaer-0nadh cobram o saldo da glicólise anaeróbia"),
 "rev28-14": ("repeticao-bq-uc01", "mesma conta de rendimento em kcal; vai ao verso de rendimento"),
 "g6p-encruzilhada": ("substituido-anking-uc01", "ak-g6p-pentoses (AnKing) cobra a G6P como ponto de ramificação; o glicogênio vai ao Extra da cópia"),
 "quem-fermenta": ("repeticao-bq-uc01", "fibras, cerebro-glicose e as associadas da LDH ensinam onde há fermentação lática"),
 "ak-piruvato-tres": ("repeticao-bq-uc01", "o quadro destinos-piruvato dá os três destinos com a condição de cada um"),
 "ak-etanol": ("repeticao-bq-uc01", "fermentacao-alcoolica dá as duas etapas (descarboxilação e redução a etanol)"),
 "rev28-01": ("repeticao-bq-uc01", "produtos da digestão: AnKing da sacarase e lactase moram na BQ25; Extra com metatexto"),
 "ak-glut2": ("repeticao-bq-uc01", "repete a AnKing associada do GLUT2 (baixa afinidade, alta capacidade) e o quadro glut"),
 "ak-glut4": ("erro-uc01", "diz 'alta afinidade' para o GLUT4, que na tabela da aula tem Km intermediário; o quadro glut e a associada do GLUT4 cobrem"),
 "rev28-03": ("repeticao-bq-uc01", "Mg-ATP nas quinases: hk-mg (Extra) aqui e a BQ27 (dona) cobrem"),
 "pfk-c1": ("substituido-anking-uc01", "ak-pfk-comprometido cobra a etapa comprometida; o mecanismo vai ao Extra da cópia"),
 "rev28-04": ("repeticao-bq-uc01", "escala de energia de hidrólise mora na BQ27 (1794623081828), associada aqui"),
 "rev28-13": ("repeticao-bq-uc01", "niacina → NAD+: AnKing 1794621309437 (BQ20) associada aqui"),
 "nad-fad": ("repeticao-bq-uc01", "NAD+ recebe hidreto e FAD dois átomos de H: BQ27 (1794623086903) associada aqui"),
 "retroinibicao": ("repeticao-bq-uc01", "retroinibição da treonina desidratase mora na BQ21 (1794659932723), associada aqui"),
 "alosterica": ("repeticao-bq-uc01", "modulador positivo baixa o K0,5 mora na BQ21 (1794659933574), associada aqui"),
 "ak-hk-vmax": ("repeticao-bq-uc01", "espelho da associada 1794621331111 (glicocinase com Vmax alta): saber uma dá a outra"),
 "ak-1462128231420": ("repeticao-bq-uc01", "insulina ↑F2,6BP repete a AnKing associada 1791729318014; o Extra era clínico (resistência à insulina)"),
 "sh-1791647346871": (None, "bq10n-38 (hexocinase Km baixo): decisão fixa, só desassociar onde repete (espelho de 1791647346746)"),
 "sh-1791647347746": (None, "PFK-2 ↑ estimula a glicólise: f26bp-duas já diz que o mesmo sinal liga a glicólise e desliga a gliconeogênese"),
 "sh-1791729320461": (None, "glucagon ↑ gliconeogênese via ↓F2,6BP: lado da gliconeogênese; aqui glucagon-f26bp cobre a lâmina 84"),
 "sh-1791647348120": (None, "F2,6BP inibe a FBPase-1: lado da gliconeogênese (BQ16); aqui f26bp-duas cobre a q-0395"),
}
def _bqr_antes_da_figura(extra, linha):
    i = extra.find("<br><br><img")
    return (extra[:i] + "<br>" + linha + extra[i:]) if i >= 0 else (extra + ("<br>" if extra else "") + linha)
BQR_TEXTO = {
 "rendimento": [None, '2 ATP × 31 kJ = 62 kJ out of 196 kJ.<br>In kcal: 2 × 8 = 16 of 47 kcal, about 34%.'],
 "acidose": [None, 'Most of the H+ come from ATP hydrolysis; lactate formation itself consumes H+.'],
 "hemacia-pep": [None, 'Pyruvate kinase makes 2 of the 4 ATP, so phosphoglycerate kinase alone only repays the 2 spent: net zero.<br>Without ATP the red cell cannot keep its membrane pumps working.'],
}
BQR_VERSO_MAIS = {
 "pfk-atp-curva": 'So the rate against ATP first rises, while ATP acts as substrate, then falls as ATP fills the inhibitory site.',
 "destinos-piruvato": 'With O2, pyruvate dehydrogenase makes acetyl-CoA and is switched off by phosphorylation and by acetyl-CoA, NADH and ATP.',
}
BQR_EXTRA_ADD = {
 "ak-equacao-mcat": 'Net gain per glucose: 2 ATP and 2 NADH, and the NADH must be reoxidized for the pathway to continue.',
 "ak-g6p-pentoses": 'Glucose 6-phosphate is a branch point: it can also go to glycogen synthesis, depending on the tissue.',
 "ak-pfk-comprometido": 'It phosphorylates C1 of fructose 6-phosphate with Mg-ATP, like hexokinase, and is the main allosteric control point.',
}
BQR_ITENS = {"ak-equacao-mcat": ['Q0168', 'F48-1', 'F73-1', 'L1'], "ak-2-4-atp": ['L32', 'F44-1'], "ak-anaer-2atp": ['L48'],
             "rendimento": ['F44-4', 'F4-4'], "ak-g6p-pentoses": ['L7'], "fibras": ['L47'], "destinos-piruvato": ['L20'],
             "fermentacao-alcoolica": ['L51'], "glut": ['L11'], "hk-mg": ['L21', 'L22', 'L23'], "ak-pfk-comprometido": ['L26'],
             "ak-glicolise-def": ['L5'], "passos-preparacao": ['L8', 'L4'], "ak-citoplasma-mcat": ['L9', 'L13'], "ak-sigmoide": ['L65', 'L69', 'L70'],
             "ak-hk-g6p": ['L74'], "ak-pk-atp": ['L94'], "ak-pk-f16": ['L94'], "f26bp-duas": ['Q0395'], "glucagon-f26bp": ['L84']}
BQR_NOVOS = [
 au('bqr-pontos-controle', ORG('<b>Glycolysis control points</b> by their modulators:<br><br>- inhibited by its own product, glucose 6-phosphate: {{c1::hexokinase}}<br>- inhibited by ATP and citrate, activated by AMP and fructose 2,6-bisphosphate: {{c1::phosphofructokinase-1}}<br>- activated by fructose 1,6-bisphosphate, inhibited by ATP and alanine: {{c1::pyruvate kinase}}'),
    'V-pilar', A_, 'pontos de controle da glicólise e moduladores', 63, "resumo de veterano P2 (aula 14); lâminas 63, 74, 79-80 e 94; Exercícios IV q1 e q6; q-0279",
    extra='All three catalyze the irreversible steps, with large negative ΔG in the cell.<br>In the fasting liver, protein kinase A phosphorylation also turns pyruvate kinase off.<br><br>' + IMG(80),
    itens=['L63', 'L74', 'L80', 'L79', 'L93', 'L77', 'L94', 'Q0279'], organizador=True,
    lacuna="quadro de comparação pedido pela revisão (F-20261114-CLAUDE-01): o AnKing traz cada modulador em card solto (cinco cards só da PFK-1) e nenhum põe as três enzimas lado a lado como o resumo de veterano; " + LAC_,
    duplicacao_ok='ganho: quadro modulador → enzima das três etapas; as AnKing avulsas cobram enzima → modulador'),
 sh(1794623081828, 'azul', A_, 'escala de energia de hidrólise (BQ27)', 33, "lâmina 33 (NEBLI UC01 BQ27, dona)", itens=['L33']),
 sh(1794621309437, 'azul', A_, 'niacina → NAD+ (BQ20)', 34, "Fred seção Glicólise q3 (NEBLI UC01 BQ20)", itens=['L34']),
 sh(1794623086903, 'azul', A_, 'NAD+ recebe hidreto (BQ27)', 44, "resumo P2 (NEBLI UC01 BQ27, dona)", itens=['F44-2']),
 sh(1794659932723, 'azul', A_, 'retroinibição (BQ21)', 67, "lâmina 67 (NEBLI UC01 BQ21, dona)", itens=['L67']),
 sh(1794659933574, 'azul', A_, 'modulador positivo baixa K0,5 (BQ21)', 69, "lâminas 65 e 68-70 (NEBLI UC01 BQ21, dona)", itens=['L69', 'L65', 'L68', 'L70']),
 sh(1794626750549, 'azul', A_, 'glucagon fosforila e inativa a piruvato quinase (BQ16)', 94, "Exercícios IV q6 (NEBLI UC01 BQ16)", itens=['L94', 'L90']),
 sh(1794547306856, 'azul', A_, 'lançadeiras de NADH por tecido (BQ18)', 48, "caderno P2 q8 (NEBLI UC01 BQ18, dona)", itens=['Q0321']),
]
for _k in BQR_EXTRA_ADD: REESCRITA_MOTIVOS.setdefault(_k, {})["Extra"] = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): o porquê do autoral retirado acrescentado ao Extra, sem apagar o original"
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
    if _c["key"] in BQR_EXTRA_ADD:
        _c["extra_add"] = (_c["extra_add"] + "<br>" if _c.get("extra_add") else "") + BQR_EXTRA_ADD[_c["key"]]
    if _c["key"] in BQR_ITENS:
        _c["itens"] = list(dict.fromkeys(list(_c.get("itens", [])) + BQR_ITENS[_c["key"]]))
CARDS[:] = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
CARDS += finalizar(BQR_NOVOS, HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in BQR_RETIRAR]
ESCOPO["centrais"].append(["revisão Bioquímica UC01", "bqr-pontos-controle"])
for _c in BQR_NOVOS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"})

# Formatação final independente (gate 12, F-20261114-CLAUDE-01): correções de forma, uma por chave.
FORMATACAO_FINAL_15 = {
 "cerebro-glicose": [
  None,
  "Red blood cells have no mitochondria, and the brain stores almost no fuel."
 ],
 "destinos-piruvato": [
  None,
  "The fermentations exist to regenerate NAD+, and with O2 the respiratory chain does it.<br>With O2, pyruvate dehydrogenase makes acetyl-CoA and is switched off by phosphorylation and by acetyl-CoA, NADH and ATP.<br><br><img src=\"bq28-s44.png\" style=\"width:100%;max-width:700px;height:auto\">"
 ],
 "ligacoes": [
  None,
  "Both high-energy bonds phosphorylate ADP, but the ester does not.<br>ATP itself carries phosphoric anhydride bonds."
 ],
 "mutase-enolase": [
  None,
  "The mutase passes through 2,3-bisphosphoglycerate.<br>Fluoride inhibits enolase."
 ],
 "hemacia-19": [
  None,
  "38 / 2 = 19.<br>The liver uses the malate-aspartate shuttle."
 ],
 "acidose": [
  None,
  "Most of the H+ come from ATP hydrolysis.<br>Lactate formation itself consumes H+."
 ],
 "fermentacao-alcoolica": [
  None,
  "Yeast use it to make bread rise and drinks.<br>The decarboxylase uses thiamine pyrophosphate."
 ],
 "fibras": [
  None,
  "Chicken breast is white and explosive.<br>The flight muscle of migratory birds is dark and tireless."
 ],
 "rev28-12": [
  None,
  "At pH = pK, half of the group is deprotonated, and two pH units above, 99% is.<br>PFK-1 is stable from pH 2 to 9, so the curve rises like a sigmoid and stays on a plateau up to pH 9."
 ],
 "estrategias-reg": [
  None,
  "Changing enzyme amount is slow.<br>Changing activity is fast."
 ],
 "sglt": [
  None,
  "Secondary active transport: the Na+ gradient built by the Na+/K+ pump drives glucose uptake.<br>GLUT2 is a glucose transporter that carries glucose out by facilitated diffusion."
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
