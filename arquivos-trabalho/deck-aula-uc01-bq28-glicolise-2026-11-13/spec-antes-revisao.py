# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"sh-1794500220808": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346620": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647351570": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647351746": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647344895": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621331111": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346871": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346746": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346994": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1792240368267": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347370": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347871": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347996": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1792241690195": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347495": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347621": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791729318014": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647347746": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791729320461": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647348120": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621331111": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, }  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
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
EXCLUIDOS = [(1556595908675, 'MCAT reação da PGK: figura externa (wikimedia) ausente na coleção; coberto por ak-pgk e passos-pagamento'), ]  # (nid, motivo) de candidatos lidos e recusados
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
 ak('ak-anaerobica-unica', 1474154340790, 'A-aula', A_, 'única via anaeróbia', 6, "lâmina 6", itens=['L6']),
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
]

finalizar(CARDS, HERE, BUSCA)

IMG_FLUIDO = True
for _c in CARDS:  # negrito de contexto no primeiro termo, fora da lacuna, quando faltar
    if _c["kind"] == "autoral" and "<b>" not in _re.sub(r"\{\{c\d+::.*?\}\}", "", _c["text"]):
        _t = _c["text"]; _pos = _t.find("{{")
        _m = next((m for m in _re.finditer(r"(?<![<\w/])([A-Za-z][A-Za-z+-]{3,})", _t) if m.start() < (_pos if _pos >= 0 else len(_t)) and not _t[:m.start()].endswith("<") and m.group(1).lower() not in ("with", "when", "from", "that", "this", "while", "into", "because", "only", "both")), None)
        if _m: _c["text"] = _t[:_m.start()] + "<b>" + _m.group(1) + "</b>" + _t[_m.end():]
_FIX = {'ak-glicolise-def': '{{c1::Glycolysis}} is the process in which {{c2::one glucose}} <b>molecule</b> is broken down into {{c2::two pyruvate}} molecules', 'ak-glut2': '<b>GLUT-2</b> is found in the {{c1::liver}} and has a {{c2::low}} affinity for glucose', 'ak-glut4': '<b>GLUT-4</b> is found in {{c1::adipose tissue}} and {{c1::muscle}} and has a {{c2::high}} affinity for glucose', 'ak-citoplasma-mcat': 'Glycolysis, glycogenolysis and fatty acid synthesis occur in the {{c1::cytoplasm}}; the citric acid cycle, oxidative phosphorylation, β-oxidation and pyruvate oxidation occur in the {{c1::mitochondria}} of the <b>cell</b>', 'ak-equacao-mcat': 'Net reaction of <b>glycolysis</b>: glucose + 2 NAD+ + 2 ADP + 2 Pi → 2 {{c1::pyruvate}} + 2 {{c1::ATP}} + 2 {{c1::NADH}} + 2 H2O', 'ak-atp-passos': 'The steps of <b>glycolysis</b> that require ATP are glucose → {{c1::glucose 6-phosphate}} and fructose 6-phosphate → {{c1::fructose 1,6-bisphosphate}}', 'ak-hk': '<b>Glucose</b> is converted to {{c2::glucose 6-phosphate}} by the enzyme {{c1::hexokinase}} in most tissues', 'ak-isomerase': '{{c1::Glucose 6-phosphate}} is converted to {{c2::fructose 6-phosphate}} via an <b>isomerase</b>', 'ak-pfk1-passo': '{{c1::Fructose 6-phosphate}} is converted to {{c2::fructose 1,6-bisphosphate}} via the <b>enzyme</b> {{c3::phosphofructokinase-1}}', 'ak-pfk-comprometido': '{{c1::Phosphofructokinase-1}} is the enzyme that catalyzes the {{c2::committed}} step of <b>glycolysis</b>', 'ak-aldolase': '<b>Fructose 1,6-bisphosphate</b> is converted into {{c1::glyceraldehyde 3-phosphate}} and dihydroxyacetone phosphate by aldolase', 'ak-gapdh': '<b>Glyceraldehyde 3-phosphate</b> is converted into {{c1::1,3-bisphosphoglycerate}} by glyceraldehyde 3-phosphate dehydrogenase', 'ak-pgk': '<b>1,3-Bisphosphoglycerate</b> is converted into {{c1::3-phosphoglycerate}} by phosphoglycerate kinase', 'ak-atp-produzido': 'The steps of <b>glycolysis</b> that produce ATP are 1,3-bisphosphoglycerate → {{c1::3-phosphoglycerate}} and phosphoenolpyruvate → {{c1::pyruvate}}', 'ak-mutase': '<b>3-Phosphoglycerate</b> is converted into {{c1::2-phosphoglycerate}} by phosphoglycerate mutase', 'ak-enolase': '<b>2-Phosphoglycerate</b> is converted into {{c1::phosphoenolpyruvate}} by enolase', 'ak-pk': '{{c1::Phosphoenolpyruvate}} is converted into {{c2::pyruvate}} by the <b>enzyme</b> {{c3::pyruvate kinase}}', 'ak-sigmoide': 'While most enzymatic reactions follow a hyperbolic curve (Michaelis-Menten), {{c2::allosteric}} <b>kinetics</b> follow a {{c1::sigmoidal}} curve', 'ak-hk-g6p-mcat': '{{c2::Hexokinase}} is <b>inhibited</b> by {{c1::glucose 6-phosphate}}', 'ak-hk-vmax': '<b>Hexokinase</b> has a {{c1::low}} maximal velocity (Vmax) relative to glucokinase', 'ak-pfk-inib-mcat': '<b>Phosphofructokinase-1</b> is {{c2::inhibited}} by {{c1::ATP}} and {{c1::citrate}}', 'ak-pfk-ativ-mcat': '<b>Phosphofructokinase-1</b> is {{c2::activated}} by {{c1::AMP}} and {{c1::fructose 2,6-bisphosphate}}', 'ak-pk-atp-mcat': '<b>Pyruvate kinase</b> is {{c2::inhibited}} by {{c1::ATP}}', 'ak-pk-f16-mcat': '<b>Pyruvate kinase</b> is {{c2::activated}} by {{c1::fructose 1,6-bisphosphate}}'}
_FINAL = {}
for _k, _v in list(_FIX.items()) + list(_FINAL.items()):
    _c = next(c for c in CARDS if c["key"] == _k); _c["text"] = _v
    _f = next(iter(_c["flags"].values()))
    _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _v))}
    if _k in _FIX: REESCRITA_MOTIVOS.setdefault(_k, {})["Text"] = "formatação tirada de dentro das lacunas e lacuna encurtada para até 3 palavras (MODELOS B3 e C1); sentido igual"

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"aldolase": "ganho: mecanismo aldólico e carbonos de cada triose; ak-aldolase é o produto", "pontos-controle": "ganho: três passos irreversíveis como pontos de controle; hk-mg é a hexocinase", "ak-hk-g6p-mcat": "ganho: inibição pelo produto; ak-hk é a reação", "aldoses-via": "ganho: G6P é aldose; ak-g6p-pentoses é o destino da G6P", "ak-gapdh-nadh": "ganho: NADH sai da GAPDH; equacao é a soma da via", "arseniato": "ganho: arseniato zera o ATP da etapa; equacao-nao-reacao é o ATP para iniciar", "ak-anaer-2atp": "ganho: saldo anaeróbio de ATP; ak-2-nadh é o NADH"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq28-s18.png": "lâmina 18: fase preparatória com as 5 reações e os 2 ATP gastos", "bq28-s19.png": "lâmina 19: fase de pagamento com NADH e os 2 ATP por triose", "bq28-s24.png": "lâmina 24: isomerização G6P (aldose) → F6P (cetose)", "bq28-s28.png": "lâmina 28: aldolase cliva F1,6BP em DHAP (C1-3) e GAP (C4-6)", "bq28-s37.png": "lâmina 37: mecanismo da GAPDH (tio-hemiacetal, tioéster, NADH, Pi)", "bq28-s43.png": "lâmina 43 recortada sem crédito: geração de compostos de alta energia e fosforilação ao nível do substrato", "bq28-s44.png": "lâmina 44 recortada: regeneração do NAD+ por oxidação, fermentação lática e alcoólica", "bq28-s80.png": "lâmina 80: moduladores da PFK-1 (ATP e citrato inibem; AMP, ADP e F2,6BP ativam)", "bq28-s81.png": "lâmina 81: atividade da PFK-1 × F6P com ATP baixo e alto", "bq28-s85.png": "lâmina 85 recortada: PFK-2/FBPase-2, insulina e glucagon"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "glicólise: transporte, 10 reações em duas fases, GAPDH e fosforilação ao nível do substrato, NAD+ e fermentações, glicólise anaeróbia no músculo, regulação (hexocinase × glicocinase, PFK-1, F2,6BP, piruvato cinase)", "centrais": [["via", "estrategia", "equacao", "ak-2-4-atp", "ak-2-nadh", "fases", "passos-preparacao", "passos-pagamento", "ak-glicolise-def"], ["passos", "hk-mg", "pfk-c1", "aldolase", "gapdh", "nivel-substrato", "pk-tautomero"], ["nad", "nad-limitante", "destinos-piruvato", "pasteur", "hemacia-19"], ["glut", "glut"], ["regulacao", "pontos-controle", "hk-gk", "gk-esponja", "pfk-reg", "f26bp", "f26bp-duas", "glucagon-f26bp", "pk-feedforward"]], "exemplos": ["velocidade", "fibras", "acidose", "arseniato"], "outras_aulas": ["regulação hormonal detalhada: UC03", "gliconeogênese: aula 16", "piruvato desidrogenase e Krebs: aulas 17-18"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
