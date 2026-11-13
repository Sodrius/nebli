# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"sh-1794532892110": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1790980912530": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791000305576": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791000306002": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794500220808": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794524869116": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794524869642": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794524870022": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794524870311": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794561779008": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791163033119": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq25-20261113a"
SHORT = "bq25c"
LESSON = "2026-uc01-bioquimica-25-carboidratos"
DECK = "NEBLI::UC01::P2::Bioquímica::25 Carboidratos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 + FEEDBACKS F-20261113-CLAUDE-01..07, 13/11/2026"
MEDIA = {f"bq25-s{n}.png": f"img/bq25-s{n}.png" for n in (16, 19, 37, 46, 47, 53, 59, 87, 89, 93, 95)}
IMG = lambda n: f'<img src="bq25-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (13/11/2026): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = [(1554214890834, "MCAT α-anômero trans ao CH2OH: a aula e a lista F66 cobram α para baixo/β para cima em Haworth; autoral anomeros-haworth"), (1554215156575, "MCAT β-anômero cis: idem"), (1554208103471, "MCAT hidratos de carbono: Marzzoco mostra que a fórmula não define carboidrato; autoral formula-nao-basta"), (1554216279288, "MCAT monossacarídeo = unidade: coberto pelo organizador classes"), (1556894367318, "enzima ramificadora: síntese de glicogênio é de outra aula"), (1556894343366, "glicogênio sintase: outra aula"), (1523303541462, "teste de redução do cobre na urina: clínica"), (1554214669574, "MCAT ciclização: definição vaga; autoral ciclizacao dá anel e carbonos"), (1554069658378, "L/D × R/S: lâmina 34 coberta por dl-nao-rotacao")]  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
A_ = "A-bq25"
LAC_ = ("busquei em AnKing, AnKing-MCAT e acervos externos (palavra: aldose, ketose, anomer, mutarotation, hemiacetal, epimer, pyranose, furanose, reducing sugar, glycosidic, sucrose, lactose, maltose, cellulose, amylose, amylopectin, chitin, glycogen branch, glycocalyx, glycosylation, Fischer, Haworth, starch, trehalose, deoxyribose, Tollens, Benedict, ABO, polysaccharide, disaccharide, glycoprotein, N-linked, O-linked, lignin, triose, glyceraldehyde, dihydroxyacetone, chiral carbon, enantiomer, glycogenin; significado: 18 consultas; seções Carbohydrate, Glycogen); "
        "nenhum card cobra a relação deste item como a aula pede")

CARDS = [
 au('definicao', '<b>Carbohydrates</b> are polyhydroxy aldehydes or polyhydroxy ketones, or substances that yield them on {{c1::hydrolysis}}', 'V-pilar', A_, 'definição de carboidrato', 6, "lâminas 4, 6 e 13; lista IQUSP",
    extra='Glucose is a polyhydroxy aldehyde, fructose a polyhydroxy ketone.<br>Carbohydrate, saccharide and sugar are used as synonyms.', itens=['L4', 'L6', 'L13', 'F4-1'], lacuna=LAC_),
 au('formula-nao-basta', 'The formula (CH2O)n does not define a <b>carbohydrate</b>: lactic acid fits it but is not a sugar, and glucosamine is a sugar that does not fit; what defines it is the polyhydroxy {{c1::aldehyde or ketone}}', 'A-aula', A_, 'fórmula não basta', 8, "lâmina 8; Marzzoco 6.1; lista IQUSP (C3(H2O)3)",
    extra='C3(H2O)3 is a carbohydrate only if it is glyceraldehyde or dihydroxyacetone.', itens=['L8', 'BL1', 'F4-2'], lacuna=LAC_),
 au('funcoes', ORG('<b>Carbohydrate roles</b>:<br><br>- energy store: starch and {{c1::glycogen}}<br>- structural support: {{c1::cellulose}} and chitin<br>- recognition at the cell surface: oligosaccharides of {{c1::glycoconjugates}}'), 'V-pilar', A_, 'funções', 5, "lâminas 2, 3, 5, 58 e 98",
    extra='The same glucose gives matter, energy or information depending on the bond and the branching.<br>Cellulose and starch hold more than half of the organic carbon on Earth.', itens=['L2', 'L3', 'L5', 'L58', 'L98'], organizador=True, lacuna=LAC_),
 au('agua-glicogenio', 'Each gram of <b>glycogen</b> holds 3-4 g of {{c1::water}} through hydrogen bonds with its OH groups, so storing energy as glycogen weighs far more than as fat', 'A-aula', A_, 'glicogênio carrega água', 7, "lâmina 7",
    extra='The same energy as 1 g of fat needs about 2.25 g of glycogen plus 7 g of water.', itens=['L7'], lacuna=LAC_),
 au('aldose-cetose', ORG('<b>Monosaccharides</b> by carbonyl group:<br><br>- aldehyde at C1: {{c1::aldose}}<br>- ketone, usually at C2: {{c1::ketose}}'), 'V-pilar', A_, 'aldose × cetose', 9, "lâminas 9, 10 e 14; lista IQUSP",
    extra='Monosaccharides are unbranched carbon chains with single C-C bonds, one carbonyl and an OH on every other carbon.', itens=['L9', 'L10', 'L14', 'F4-1'], organizador=True, lacuna=LAC_),
 au('nomes-carbonos', '<b>Monosaccharide names</b> join carbonyl and carbon number: glucose, an aldehyde with six carbons, is an {{c1::aldohexose}}; fructose, a ketone with six carbons, is a {{c2::ketohexose}}', 'A-aula', A_, 'aldo-hexose × ceto-hexose', 12, "lâminas 9 e 12; lista IQUSP",
    extra='Trioses 3 C, tetroses 4 C, pentoses 5 C, hexoses 6 C.', itens=['L9', 'L12', 'F66-2'], lacuna=LAC_),
 au('trioses', 'The simplest <b>monosaccharides</b> are the trioses: glyceraldehyde, an aldose, and {{c1::dihydroxyacetone}}, a ketose', 'A-aula', A_, 'trioses', 12, "lâminas 12, 14, 20 e 25",
    extra='Dihydroxyacetone has no chiral carbon; glyceraldehyde has one.', itens=['L12', 'L14', 'L20', 'L25'], lacuna=LAC_),
 au('classes', ORG('<b>Carbohydrates</b> by number of units:<br><br>- one unit, cannot be hydrolyzed: {{c1::monosaccharide}}<br>- two units: {{c1::disaccharide}}<br>- a few units: {{c1::oligosaccharide}}<br>- many units (more than 20): {{c1::polysaccharide}}'), 'V-pilar', A_, 'mono, di, oligo, poli', 11, "lâminas 11 e 13; lista IQUSP",
    extra='Starch, glycogen and cellulose all hydrolyze to glucose.', itens=['L11', 'L13', 'F4-1', 'F4-3'], organizador=True, lacuna=LAC_),
 ak('ak-2n', 1555375772881, 'A-aula', A_, '2^n estereoisômeros', 15, "lâminas 15, 19 e 35", origin='AnKing-MCAT', itens=['L15', 'L19', 'L35']),
 au('aldohexose-16', 'An <b>aldohexose</b> has {{c1::four}} chiral carbons (C2 to C5), so 2^4 = 16 stereoisomers, 8 D and 8 L', 'A-aula', A_, 'aldo-hexose: 16 isômeros', 15, "lâminas 15, 23 e 38",
    extra='A ketohexose has one chiral carbon fewer (C3 to C5): 2^3 = 8.', itens=['L15', 'L23', 'L38'], lacuna=LAC_),
 ak('ak-dl-sistema', 1554207918169, 'A-aula', A_, 'D/L em carboidratos', 32, "lâminas 29 e 32", origin='AnKing-MCAT', itens=['L29', 'L32']),
 au('dl-regra', 'In a <b>Fischer projection</b> with the carbonyl at the top, the sugar belongs to the D-series when the OH on the chiral carbon {{c1::farthest}} from the carbonyl points to the right', 'V-pilar', A_, 'regra D/L', 16, "lâminas 16 e 33; resumo P2",
    extra='For glucose that carbon is C5; for glyceraldehyde, C2.<br>D and L sugars are mirror images (enantiomers).<br><br>' + IMG(16), itens=['L16', 'L33', 'L32', 'F45-1'], lacuna=LAC_),
 ak('ak-fischer', 1555608746440, 'A-aula', A_, 'linhas de Fischer', 16, "lâminas 8 e 16", origin='AnKing-MCAT', itens=['L8', 'L16']),
 au('dl-nao-rotacao', 'The D-/L- prefixes give a sugar\'s <b>configuration</b> relative to glyceraldehyde, not the {{c1::direction}} in which it rotates polarized light', 'A-aula', A_, 'D/L não é rotação', 34, "lâminas 31 e 34",
    extra='Fischer named (+)-glyceraldehyde D by guess, and the guess proved right.<br>D-fructose rotates light to the left and is still D.', itens=['L31', 'L34'], lacuna=LAC_),
 au('l-fucose', '<b>L-sugars</b> are rare in living things but occur in glycoconjugates, e.g. {{c1::L-fucose}} in the ABO blood group antigens', 'R-detalhe', A_, 'L-açúcar: fucose', 30, "lâminas 29, 30 e 95",
    extra='Almost all biological sugars are D.', itens=['L29', 'L30', 'L95'], lacuna=LAC_),
 ak('ak-epimero', 1554209619398, 'A-aula', A_, 'epímeros', 36, "lâmina 36", origin='AnKing-MCAT', itens=['L36']),
 au('epimeros-exemplos', 'Glucose and mannose differ only at C2, and glucose and galactose only at {{c1::C4}}: each pair are <b>epimers</b>', 'A-aula', A_, 'epímeros C2 e C4', 37, "lâmina 37; P2 (enzimas distinguem glicose, frutose e galactose)",
    extra='One OH in another position is enough for an enzyme to tell them apart, so each sugar needs its own enzymes.<br><br>' + IMG(37), itens=['L37', 'F6-1', 'F11-1'], lacuna=LAC_),
 au('eritro-treo', 'An <b>aldotetrose</b> has two chiral carbons; with both OH on the same side of the Fischer projection it is {{c1::erythrose}}, with them on opposite sides, threose', 'R-detalhe', A_, 'eritro × treo', 35, "lâminas 21 e 35",
    extra='Erythro = like groups on the same side; threo = on opposite sides.', itens=['L21', 'L35'], lacuna=LAC_),
 au('serie-aldoses', ORG('<b>D-aldose series</b>, one chiral carbon added at each step:<br><br>- 3 C: {{c1::glyceraldehyde}}<br>- 4 C: erythrose and threose<br>- 5 C: {{c1::ribose}}, arabinose, xylose, lyxose<br>- 6 C: {{c1::glucose}}, mannose, galactose and five others'), 'A-aula', A_, 'série das aldoses', 19, "lâminas 18-23, 38 e 39",
    extra='Each new carbon doubles the number of D isomers: 1, 2, 4, 8.<br><br>' + IMG(19), itens=['L18', 'L19', 'L20', 'L21', 'L22', 'L23', 'L38', 'L39'], organizador=True, lacuna=LAC_),
 au('serie-cetoses', ORG('<b>D-ketose series</b>:<br><br>- 3 C, no chiral carbon: {{c1::dihydroxyacetone}}<br>- 4 C: erythrulose<br>- 5 C: ribulose and {{c1::xylulose}}<br>- 6 C: {{c1::fructose}}, psicose, sorbose, tagatose'), 'R-detalhe', A_, 'série das cetoses', 24, "lâminas 24-28 e 40",
    extra='Ketose names usually end in -ulose (ribulose, xylulose).', itens=['L24', 'L25', 'L26', 'L27', 'L28', 'L40'], organizador=True, lacuna=LAC_),
 ak('ak-desoxi', 1554218844220, 'A-aula', A_, 'desoxiaçúcar', 17, "lâmina 17; resumo P2", origin='AnKing-MCAT', itens=['L17', 'F45-3']),
 sh(1794532892110, 'azul', A_, 'desoxirribose sem OH em C2', 17, "nota NEBLI viva (Biomol): lâmina 17", itens=['L17', 'F45-3']),
 ak('ak-hemiacetal', 1556233016000, 'A-aula', A_, 'hemiacetal', 42, "lâminas 42 e 51", origin='AnKing-MCAT', itens=['L42', 'L51']),
 ak('ak-hemicetal', 1556233389362, 'A-aula', A_, 'hemicetal', 46, "lâmina 46 (frutose)", origin='AnKing-MCAT', itens=['L46']),
 au('ciclizacao', ORG('<b>Ring closure</b> in solution:<br><br>- glucose, C1 aldehyde + OH of C5: six-membered {{c1::pyranose}}<br>- fructose, C2 ketone + OH of C5: five-membered {{c1::furanose}}'), 'V-pilar', A_, 'piranose × furanose', 46, "lâminas 41, 42 e 46; resumo P2",
    extra='The ring forms because the molecule carries the aldehyde and the alcohol of a hemiacetal at once.<br>The names come from pyran and furan rings.<br><br>' + IMG(46), itens=['L46', 'L41', 'L42', 'F45-2'], organizador=True, lacuna=LAC_),
 ak('ak-carbono-anomerico', 1554212849878, 'A-aula', A_, 'carbono anomérico', 43, "lâminas 43 e 47", origin='AnKing-MCAT', itens=['L43', 'L47']),
 ak('ak-anomeros', 1554209652435, 'A-aula', A_, 'anômeros', 47, "lâmina 47", origin='AnKing-MCAT', itens=['L47', 'L36']),
 au('anomeros-haworth', 'In a <b>Haworth projection</b> of D-glucose, the OH on the anomeric carbon points down in the α anomer and {{c1::up}} in the β anomer', 'V-pilar', A_, 'α para baixo, β para cima', 47, "lâminas 41 e 47; lista de veteranos (a resposta deles inverte)",
    extra='In β the anomeric OH is on the same side as CH2OH.<br>The anomeric carbon is the only one bonded to two oxygens.<br><br>' + IMG(47), itens=['L47', 'L41', 'F66-1'], lacuna=LAC_),
 au('equilibrio-glicose', 'In water, <b>D-glucose</b> is mostly the {{c1::β}} anomer (about 64%), with 36% α and less than 1% open chain', 'A-aula', A_, 'equilíbrio α/β/aberta', 47, "lâmina 47; Marzzoco 6.1; P2 (glicose oxidase)",
    extra='β is more stable: all its large groups, including the anomeric OH, sit in the roomier equatorial position.', itens=['L47', 'L41', 'BL2', 'F31-2'], lacuna=LAC_),
 ak('ak-mutarrotacao', 1554215378369, 'A-aula', A_, 'mutarrotação', 45, "lâminas 44 e 45", origin='AnKing-MCAT', itens=['L45', 'L44']),
 au('rotacao-especifica', 'Pure <b>α-D-glucose</b> (+112°) and pure β (+19°) each drift to +52.7° in water, the rotation of the {{c1::equilibrium}} mixture', 'R-detalhe', A_, 'rotação específica', 43, "lâminas 43-45",
    extra='The polarimeter shows mutarotation as rotation changing with time.', itens=['L43', 'L44', 'L45'], lacuna=LAC_),
 au('mutarrotacao-enzima', 'An enzyme that acts only on <b>β-glucose</b> still consumes all the glucose in solution, because {{c1::mutarotation}} keeps turning α into β through the open chain', 'A-aula', A_, 'enzima β consome tudo', 45, "P2 (glicose oxidase); lâmina 48",
    extra='Removing β pulls the α ⇌ open ⇌ β equilibrium toward β.', itens=['F31-2', 'L45', 'L48'], lacuna=LAC_),
 ak('ak-redutor', 1554218065282, 'V-pilar', A_, 'açúcar redutor', 50, "lâmina 50; P2", origin='AnKing-MCAT', itens=['L50', 'F31-1']),
 au('redutor-por-que', 'A sugar with a free <b>anomeric carbon</b> is reducing because its ring can open to an {{c1::aldehyde}}, which is oxidized as it reduces the oxidant', 'V-pilar', A_, 'por que reduz', 48, "lâminas 48 e 50; resumo P2",
    extra='Ring and open forms are in equilibrium, so sugars react like aldehydes and ketones.', itens=['L48', 'L50', 'F45-2'], lacuna=LAC_),
 au('monossacarideos-redutores', 'All <b>monosaccharides</b>, aldoses and ketoses alike, are {{c1::reducing}} sugars in solution', 'A-aula', A_, 'todo monossacarídeo reduz', 50, "P2 (foto: quais são redutores); resumo P2",
    extra='Ketoses reduce too: in basic solution they isomerize to aldoses.', itens=['F31-1', 'F45-2'], lacuna=LAC_),
 au('bromo', '<b>Bromine water</b> oxidizes the aldehyde of an aldose and loses its color, but a ketose leaves it {{c1::colored}}: a test for aldose versus ketose', 'R-detalhe', A_, 'teste do bromo', 49, "lâmina 49",
    extra='Bromine is a mild oxidant: it attacks the aldehyde but not the ketone.', itens=['L49'], lacuna=LAC_),
 ak('ak-glicosideo', 1554220541747, 'A-aula', A_, 'ligação glicosídica usa o C anomérico', 52, "lâminas 51 e 52", origin='AnKing-MCAT', itens=['L51', 'L52']),
 ak('ak-dissacarideo', 1554232237757, 'A-aula', A_, 'dissacarídeo', 52, "lâmina 52", origin='AnKing-MCAT', itens=['L52', 'F10-1']),
 au('glicosidica-agua', 'A <b>glycosidic bond</b> forms between the anomeric carbon of one sugar and an OH of another with release of {{c1::water}}; hydrolysis reverses it', 'V-pilar', A_, 'condensação e hidrólise', 52, "lâminas 51 e 52; resumo P1",
    extra='The hemiacetal reacts with a second alcohol and becomes an acetal, which no longer opens.', itens=['F10-1', 'L51', 'L52'], lacuna=LAC_),
 au('dissacarideos', ORG('<b>Disaccharides</b> by bond:<br><br>- galactose β1→4 glucose: {{c1::lactose}}<br>- glucose α1→β2 fructose: {{c1::sucrose}}<br>- glucose α1→α1 glucose: {{c1::trehalose}}<br>- glucose α1→4 glucose: {{c1::maltose}}'), 'V-pilar', A_, 'dissacarídeos', 53, "lâminas 53 e 55; resumo P2",
    extra='Lactose is in milk, sucrose only in plants, trehalose in insects and fungi.<br><br>' + IMG(53), itens=['L53', 'L55', 'F45-4'], organizador=True, lacuna=LAC_),
 au('nome-dissacarideo', 'In a <b>disaccharide</b> name, the residue that gives its anomeric carbon ends in {{c1::-osyl}}, and (1→4) gives the joined carbons: β-D-galactopyranosyl-(1→4)-D-glucopyranose is lactose', 'R-detalhe', A_, 'nomenclatura', 53, "lâmina 53; resumo P2",
    extra='The residue whose anomeric carbon stays free is named last and keeps -ose.', itens=['F45-4', 'L53'], lacuna=LAC_),
 ak('ak-alfa-maltose', 1555780239466, 'A-aula', A_, 'ligação α (maltose)', 53, "lâmina 53", origin='AnKing-MCAT', itens=['L53']),
 ak('ak-beta-lactose', 1555780257685, 'A-aula', A_, 'ligação β (lactose)', 55, "lâminas 53 e 55", origin='AnKing-MCAT', itens=['L55', 'L53']),
 au('sacarose-nao-redutora', '<b>Sucrose</b> is non-reducing because both {{c1::anomeric carbons}} are in the glycosidic bond, while lactose keeps the C1 of glucose free and is reducing', 'V-pilar', A_, 'sacarose não reduz, lactose sim', 54, "lâminas 54 e 56; Marzzoco 6.1",
    extra='Trehalose (α1→α1) is non-reducing for the same reason.<br>Being unreactive suits sucrose as the form in which plants transport sugar.', itens=['L54', 'L56', 'BL3'], lacuna=LAC_),
 sh(1790980912530, 'azul', A_, 'lactase', 55, "nota NEBLI viva: lâmina 55 (β-galactosidase)", itens=['L55']),
 ak('ak-trealose', 1482115437677, 'R-detalhe', A_, 'trealose = glicose + glicose', 54, "lâminas 53 e 54", itens=['L54', 'L53']),
 au('sacarose-equilibrio', '<b>Sucrose</b> hydrolysis to glucose + fructose has an equilibrium constant (K) ≈ 140 000, so the reaction is strongly {{c1::favorable}} (ΔG° < 0), even though it is slow without an enzyme', 'A-aula', A_, 'hidrólise da sacarose favorável', 56, "P2 (K = 140 000, duas provas)",
    extra='A large K means at equilibrium almost no sucrose is left.<br>Thermodynamics says where it ends, the enzyme says how fast.', itens=['F12-1', 'F14-1'], lacuna=LAC_),
 sh(1791000305576, 'azul', A_, 'só monossacarídeo é absorvido', 56, "nota NEBLI viva: P2 (monossacarídeo não precisa ser hidrolisado)", itens=['F13-2', 'F44-1']),
 sh(1791000306002, 'azul', A_, 'sacarase', 56, "nota NEBLI viva: P2 (dissacarídeo precisa de hidrólise)", itens=['F13-2']),
 au('beta-reto-alfa-curvo', ORG('<b>Glucose polymers</b> by bond:<br><br>- β(1→4), each residue flipped, straight chains that stack: {{c1::cellulose}}<br>- α(1→4), each residue turned, a coiled helix: {{c1::amylose}}'), 'V-pilar', A_, 'β reto × α hélice', 59, "lâminas 58, 59, 73 e 78; lista de veteranos",
    extra='Same monomer, same carbons joined: only the anomeric configuration changes, and with it the shape and the function.<br><br>' + IMG(59), itens=['L59', 'L73', 'L78', 'L58', 'F66-2'], organizador=True, lacuna=LAC_),
 ak('ak-celulose', 1559146782371, 'A-aula', A_, 'celulose estrutural', 61, "lâminas 61 e 62", origin='AnKing-MCAT', itens=['L61', 'L62']),
 au('celulose-pontes', 'Parallel <b>cellulose</b> chains, about 40 per fibril, are held together by {{c1::hydrogen bonds}} into fibers that withstand about 20 atm in the plant wall', 'A-aula', A_, 'fibras por pontes de H', 60, "lâminas 60, 62 e 63",
    extra='A cellulose chain has up to 15 000 glucoses, all β(1→4).', itens=['L60', 'L62', 'L63'], lacuna=LAC_),
 au('celulose-indigerivel', 'Humans digest starch but not <b>cellulose</b>, because they lack an enzyme that hydrolyzes {{c1::β(1→4)}} bonds', 'V-pilar', A_, 'não digerimos celulose', 67, "lâminas 66 e 67; lista IQUSP",
    extra='Undigested cellulose is dietary fiber, which helps intestinal motility.', itens=['L66', 'L67', 'F4-3'], lacuna=LAC_),
 au('herbivoros', '<b>Ruminants</b> and termites digest cellulose only because microorganisms in their gut make {{c1::cellulases}}', 'A-aula', A_, 'celulases dos simbiontes', 66, "lâmina 66",
    extra='No vertebrate makes its own cellulase.', itens=['L66'], lacuna=LAC_),
 au('quitina', '<b>Chitin</b>, the exoskeleton of arthropods, is a linear β(1→4) polymer of {{c1::N-acetylglucosamine}}', 'A-aula', A_, 'quitina', 61, "lâmina 61; Marzzoco 6.1",
    extra='Like cellulose: β bonds, straight chains, structural role.', itens=['L61'], lacuna=LAC_),
 au('lignina', '<b>Lignin</b>, which stiffens wood around cellulose, is not a carbohydrate but an {{c1::aromatic}} polymer of phenylpropane units', 'R-detalhe', A_, 'lignina', 64, "lâminas 63-65",
    extra='Its precursors are the coumaryl, coniferyl and sinapyl alcohols.', itens=['L63', 'L64', 'L65'], lacuna=LAC_),
 au('homo-hetero', ORG('<b>Polysaccharides</b> by monomer:<br><br>- one kind of monomer: {{c1::homopolysaccharide}}<br>- two or more kinds: {{c1::heteropolysaccharide}}<br><br>Either kind can be linear or branched.'), 'A-aula', A_, 'homo × hétero', 69, "lâmina 69; resumo P2",
    extra='Starch, glycogen and cellulose are homopolysaccharides of glucose.', itens=['L69'], organizador=True, lacuna=LAC_),
 ak('ak-amido', 1559146913373, 'A-aula', A_, 'amido nas plantas', 70, "lâminas 68, 70 e 71", origin='AnKing-MCAT', itens=['L70', 'L68', 'L71']),
 ak('ak-glicogenio-animal', 1556854709564, 'A-aula', A_, 'glicogênio nos animais', 82, "lâminas 68 e 82", origin='AnKing-MCAT', itens=['L82', 'L68']),
 au('amido-composicao', ORG('<b>Starch</b>, the plant energy store:<br><br>- linear α(1→4) chains, about 20%: {{c1::amylose}}<br>- α(1→4) chains with α(1→6) branches, about 80%: {{c1::amylopectin}}'), 'V-pilar', A_, 'amilose × amilopectina', 72, "lâminas 72, 74, 76, 79 e 80; Marzzoco 6.1",
    extra='Starch is packed in granules and is the main carbohydrate of the diet (grains, tubers).<br>Both polymers hydrolyze to glucose.', itens=['L72', 'L74', 'L76', 'L79', 'L80', 'BL4', 'L71'], organizador=True, lacuna=LAC_),
 sh(1794500220808, 'azul', A_, 'α-amilase quebra 1,4 do amido', 71, "nota NEBLI viva: lâmina 71 e resumo (dieta: amido)", itens=['L71', 'F44-1']),
 au('amilose-extremidades', 'An <b>amylose</b> chain has one reducing end, with a free anomeric C1, and one {{c1::non-reducing}} end', 'A-aula', A_, 'extremidades da amilose', 77, "lâmina 77",
    extra='The reducing end is the residue whose C1 is not in a glycosidic bond.', itens=['L77'], lacuna=LAC_),
 au('amilose-amilopectina-propriedades', 'In food, <b>amylose</b> forms gels and acts as a prebiotic, while amylopectin gives {{c1::viscosity}} and softness', 'R-detalhe', A_, 'propriedades no alimento', 75, "lâmina 75",
    extra='Branched molecules do not pack, so they swell and thicken.', itens=['L75'], lacuna=LAC_),
 au('planta-alfa', 'To store glucose, <b>plants</b> join it by α bonds, which coil into compact helices packed into {{c1::granules}}, rather than by the β bonds of cellulose', 'A-aula', A_, 'α para guardar', 81, "lâminas 70 e 81",
    extra='The granules sit in plastids (amyloplasts).', itens=['L81', 'L70'], lacuna=LAC_),
 au('glicogenio-estrutura', '<b>Glycogen</b> is α(1→4) glucose chains with α(1→6) branches about every 8-12 residues: like amylopectin but {{c1::more branched}}', 'V-pilar', A_, 'estrutura do glicogênio', 83, "lâminas 83-85 e 87; q-0290; P2 discursiva",
    extra='Amylopectin branches every 24-30 residues.<br><br>' + IMG(87), itens=['L83', 'L84', 'L85', 'L87', 'Q0290', 'F46-1', 'F48-1', 'F66-2'], lacuna=LAC_),
 au('glicogenio-vantagem', 'Its many branches give <b>glycogen</b> many {{c1::non-reducing}} ends, where enzymes add or remove glucose at the same time, so glucose is released fast', 'V-pilar', A_, 'vantagem das ramificações', 89, "lâmina 89; q-0290; P2 discursiva; resumo P2",
    extra='Amylose, a single chain, has one non-reducing end and releases glucose slowly.<br><br>' + IMG(89), itens=['L89', 'Q0290', 'F46-1', 'F48-1', 'F45-5'], lacuna=LAC_),
 au('glicogenio-uma-redutora', 'However many branches it has, a <b>glycogen</b> molecule has only {{c1::one}} reducing end, bound to the protein glycogenin', 'A-aula', A_, 'uma só extremidade redutora', 87, "P2 (falso: várias redutoras); resumo P2; Marzzoco 6.1",
    extra='Glycogenin starts the synthesis, so the first glucose (the reducing end) stays attached to it.<br>The molecule grows in up to 12 concentric layers.', itens=['F13-1', 'F45-5', 'F45-6', 'BL4'], lacuna=LAC_),
 au('glicogenio-local', '<b>Glycogen</b> is stored as granules in the cytosol, mostly in {{c1::liver}} and muscle', 'A-aula', A_, 'onde fica', 88, "lâminas 83 e 88",
    extra='Liver stores run out in about a day of fasting and must be refilled daily.', itens=['L83', 'L88'], lacuna=LAC_),
 au('glicogenio-osmose', 'Storing glucose as <b>glycogen</b> keeps the cell\'s {{c1::osmotic}} pressure low, because thousands of residues count as a single particle', 'A-aula', A_, 'por que polímero', 82, "lâmina 82; resumo P2 (muita glicose em pouco volume)",
    extra='The same glucose free in the hepatocyte would draw in water until the cell burst.', itens=['L82', 'F45-5'], lacuna=LAC_),
 au('glicosilacao', ORG('<b>Protein glycosylation</b> by the amino acid that carries the sugar:<br><br>- amide nitrogen of asparagine: {{c1::N-linked}}<br>- OH of serine or threonine: {{c1::O-linked}}'), 'V-pilar', A_, 'N- × O-glicosídica', 90, "lâminas 86, 90 e 91",
    extra='Almost all secreted and membrane proteins are glycosylated.<br>N-acetylglucosamine is a common first sugar.', itens=['L86', 'L90', 'L91'], organizador=True, lacuna=LAC_),
 sh(1794524869116, 'azul', A_, 'N-glicosilação no RE', 90, "nota NEBLI viva (Bio Cel): lâmina 90", itens=['L90']),
 ak('ak-o-glicosilacao', 1468180496024, 'A-aula', A_, 'O-glicosilação no Golgi', 90, "lâminas 90 e 91", itens=['L90', 'L91']),
 au('acucar-proteina', '<b>Sugars</b> attached to a protein are hydrophilic and {{c1::restrict}} its possible conformations, besides labeling it for recognition', 'A-aula', A_, 'o que o açúcar faz na proteína', 92, "lâmina 92",
    extra='Oligosaccharides mediate recognition events, e.g. sperm binding the egg.', itens=['L92', 'L5'], lacuna=LAC_),
 sh(1794524869642, 'azul', A_, 'glicocálix', 92, "nota NEBLI viva (Bio Cel): lâminas 92 e 94; P2", itens=['L92', 'L94', 'F15-1']),
 sh(1794524870022, 'azul', A_, 'oligossacarídeos informam', 92, "nota NEBLI viva (Bio Cel): lâminas 2 e 92", itens=['L92', 'L2']),
 au('glicocalix-figura', IMG(93) + '<br>The fuzzy coat over this <b>red blood cell</b> surface, made of sugars of glycoproteins and glycolipids, is the {{c1::glycocalyx}}', 'A-aula', A_, 'glicocálix na micrografia', 93, "lâminas 93 e 94",
    extra='It can be up to 1400 Å thick and faces the outside of the cell.', itens=['L93', 'L94'], lacuna=LAC_),
 sh(1794524870311, 'azul', A_, 'ABO = oligossacarídeos', 95, "nota NEBLI viva (Bio Cel): lâmina 95", itens=['L95']),
 sh(1794561779008, 'azul', A_, 'glicoesfingolipídeos e grupos sanguíneos', 95, "nota NEBLI viva (Bioquímica 05): lâmina 95", itens=['L95']),
 au('abo-transfusao', ORG('<b>ABO</b> by terminal sugar:<br><br>- no extra terminal sugar: type {{c1::O}}, universal donor<br>- both extra terminal sugars: type {{c1::AB}}, universal recipient') + '<br>' + IMG(95), 'A-aula', A_, 'O doador, AB receptor', 96, "lâminas 95 e 96",
    extra='Type A adds N-acetylgalactosamine and type B adds galactose to the same base chain (H antigen).', itens=['L96', 'L95'], organizador=True, lacuna=LAC_),
 sh(1791163033119, 'azul', A_, 'antígeno O do LPS', 97, "nota NEBLI viva: lâmina 97", itens=['L97']),
]

finalizar(CARDS, HERE, BUSCA)
_FIX = {'ak-2n': 'For <b>n chiral carbons</b>, there are {{c1::2<sup>n</sup>}} possible {{c2::stereoisomers}}', 'ak-fischer': '<img src="bdaf7f2cbdc39d1a13e7f51ba5a0fd9e.webp" style="width:100%;max-width:700px;height:auto"><br><br>In <b>Fischer projections</b>, {{c2::vertical}} lines go {{c1::behind}} the page and {{c2::horizontal}} lines come {{c1::out of}} the page', 'ak-desoxi': '{{c1::Deoxy sugars}} are <b>sugars</b> in which a {{c2::hydroxyl}} group is replaced by a {{c2::hydrogen atom}}', 'ak-dl-sistema': 'The {{c1::D/L}} <b>system</b> designates the configuration of {{c2::chiral carbons}} only in {{c3::sugars}} and amino acids', 'ak-epimero': '{{c1::Epimers}} are <b>diastereomers</b> that differ at {{c2::one chiral carbon}} only', 'ak-hemiacetal': 'When {{c2::one alcohol molecule}} reacts with an <b>aldehyde</b>, a {{c1::hemiacetal}} is formed', 'ak-hemicetal': 'When {{c2::one alcohol molecule}} reacts with a <b>ketone</b>, a {{c1::hemiketal}} is formed', 'ak-carbono-anomerico': 'The {{c1::anomeric carbon}} is not a <b>stereocenter</b> in the {{c2::open-chain}} form but becomes one when the sugar takes the {{c2::cyclic}} form', 'ak-mutarrotacao': '{{c1::Mutarotation}} is the {{c2::spontaneous}} interconversion of the two {{c3::anomeric}} forms of a <b>sugar</b> in solution', 'ak-anomeros': '{{c1::Anomers}} are <b>cyclic sugar</b> {{c2::epimers}} that differ only at the {{c3::anomeric carbon}}', 'ak-redutor': '{{c2::Reducing}} <b>sugars</b> have a free {{c1::hydroxyl}} group on the {{c1::anomeric carbon}}', 'ak-glicosideo': '{{c1::Glycoside formation}}, the basis of <b>complex carbohydrates</b>, requires the {{c2::anomeric carbon}} to bond to another sugar', 'ak-dissacarideo': '{{c1::Disaccharides}} form when a {{c2::glycosidic}} <b>bond</b> joins two monosaccharide units', 'ak-celulose': '{{c1::Cellulose}} is the main {{c2::structural}} component of <b>plant cell walls</b>', 'ak-o-glicosilacao': 'In the {{c3::Golgi apparatus}}, post-translational {{c1::O-glycosylation}} adds <b>sugars</b> onto the amino acids {{c2::serine}} and {{c2::threonine}}'}
for _k, _v in _FIX.items():
    next(c for c in CARDS if c["key"] == _k)["text"] = _v
    REESCRITA_MOTIVOS.setdefault(_k, {})["Text"] = "formatação tirada de dentro das lacunas, lacuna encurtada para até 3 palavras e figura fluida (MODELOS B3 e C1); sentido igual"

IMG_FLUIDO = True  # build.py: figura de nota do acervo com largura fixa vira fluida; motivo registrado em REESCRITA_MOTIVOS


VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"glicosidica-agua": "ganho: a água sai na condensação glicosídica; no agua-glicogenio é a água de hidratação do glicogênio", "glicogenio-vantagem": "ganho: muitas extremidades não redutoras do glicogênio e a liberação rápida; no amilose-extremidades é a cadeia única da amilose", "amilose-extremidades": "ganho: a amilose tem uma só extremidade não redutora; no glicogenio-vantagem são muitas"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq25-s16.png": "lâmina 16: resumo D/L com gliceraldeído, glicose e alanina, OH do último C quiral à direita = D", "bq25-s19.png": "lâmina 19 recortada sem crédito: árvore das D-aldoses de 3 a 6 C", "bq25-s37.png": "lâmina 37: manose, glicose e galactose em Fischer, C2 e C4 marcados (epímeros)", "bq25-s46.png": "lâmina 46 recortada: glicose fechando em piranose (C1 + OH C5) e frutose em furanose (C2 + OH C5), Haworth", "bq25-s47.png": "lâmina 47: α (36%) ⇌ aberta (0,02%) ⇌ β (64%) da D-glicose, carbono anomérico destacado", "bq25-s53.png": "lâmina 53: lactose β1→4, sacarose α1→β2 e trealose α1→α1 em Haworth", "bq25-s59.png": "lâmina 59 sem marca d'água: β(1→4) reta e empilhável (celulose) × α(1→4) em hélice (amido)", "bq25-s87.png": "lâmina 87 sem marca d'água: amilopectina com ramos esparsos × glicogênio hiper-ramificado com α1→4 e α1→6", "bq25-s89.png": "lâmina 89 sem marca d'água: poucas pontas, liberação lenta × muitas pontas, enzimas atacando ao mesmo tempo", "bq25-s93.png": "lâmina 93 recortada sem título e crédito: micrografia eletrônica do glicocálix felpudo sobre o eritrócito", "bq25-s95.png": "lâmina 95 sem marca d'água: cadeias A (GalNAc), B (galactose) e O (sem açúcar extra), com L-fucose"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "estrutura de carboidratos: aldose/cetose, quiralidade e D/L, epímeros, ciclização e anômeros, mutarrotação, açúcar redutor, ligação glicosídica e dissacarídeos, celulose × amido × glicogênio, glicoconjugados e ABO", "centrais": [["classificacao", "definicao", "funcoes", "aldose-cetose", "classes"], ["estereo", "dl-regra", "epimeros-exemplos"], ["ciclo", "ciclizacao", "anomeros-haworth", "ak-redutor", "redutor-por-que"], ["ligacao", "glicosidica-agua", "dissacarideos", "sacarose-nao-redutora"], ["polimeros", "beta-reto-alfa-curvo", "celulose-indigerivel", "amido-composicao", "glicogenio-estrutura", "glicogenio-vantagem"], ["glicoconjugados", "glicosilacao", "abo-transfusao"]], "exemplos": ["lignina", "bromo", "herbivoros"], "outras_aulas": ["metabolismo do glicogênio (enzimas): outra aula", "glicose-6-fosfatase (q-0324): 16 Gliconeogênese"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
