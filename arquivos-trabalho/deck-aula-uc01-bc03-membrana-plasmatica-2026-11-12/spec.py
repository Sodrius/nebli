# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"esfingomielina": {"Extra": "crédito da imagem retirado de baixo da figura (MODELOS C5: sem fonte embaixo); conteúdo igual"}, "ldl-clatrina": {"Extra": "crédito da imagem retirado de baixo da figura (C5) e acrescentada a lâmina 140 da aula com o destino do LDL no lisossomo"}, "sh-1794507381242": {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1794507380341": {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1790999272607": {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1791780361129": {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1791629596922": {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1794507375315": {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1791743339358": {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1791576672240": {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1791780357418": {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"}, "sh-1794507382365": {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bc03-20261112a"
SHORT = "bc03"
LESSON = "2026-uc01-biologia-celular-03-membrana-plasmatica"
DECK = "NEBLI::UC01::P1::Biologia Celular::03 Membrana plasmática"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
_FIGS = [13, 15, 40, 48, 49, 50, 54, 56, 57, 62, 65, 71, 76, 78, 85, 94, 99, 102, 126, 140, 141, 143, 150]
MEDIA = {f"bc03-s{n}.png": f"img/bc03-s{n}.png" for n in _FIGS}
MEDIA["bc03-colesterol-grafico.png"] = "img/bc03-colesterol-grafico.png"
IMG = lambda n: f'<img src="bc03-s{n}.png" style="width:100%;max-width:700px;height:auto">'
IMGC = '<img src="bc03-colesterol-grafico.png" style="width:100%;max-width:600px;height:auto">'
BUSCA = ("Palavra-chave (12/11/2026) em AnKing e Referências Externas, 65 consultas (busca/anking.txt, busca/anking2.txt); "
         "significado em todos os acervos (busca/semantica.jsonl); notas NEBLI vivas (anfipático, colesterol, selectina, transcitose, porina, PIP2, junções). ")
EXCLUIDOS = [
 (1556478998646, "junção comunicante troca íons: uma linha do organizador juncoes, que segue a classificação em quatro tipos da lâmina 22"),
 (1556479487688, "junção de ancoragem liga citoesqueletos: uma linha do organizador juncoes"),
 (1488502372834, "junção comunicante (pergunta de epitélio): dentro do organizador juncoes"),
 (1556477977793, "carboidratos formam capa protetora: o autoral glicocalice diz quem forma, em que face e para quê"),
 (1478994988572, "DAF/CD55 por âncora GPI: associação clínica (HPN), não o princípio da lâmina 90"),
 (1471999865945, "antiarrítmico classe I liga canal de Na+ aberto/inativado: farmacologia"),
 (1701507270370, "membrana da hemácia 40/10/50%: card AnKing-Master longo de histologia; a ideia de ~50% de proteína entra em bicamada-proteinas"),
 (1556476401025, "glicerofosfolipídeo como triacilglicerol com fosfato: repete glicerofosfolipideo"),
 (1556476445986, "colesterol contribui para fluidez e estabilidade: dica de número de respostas; dentro de colesterol-tampao"),
 (1475966816928, "LDL no lisossomo: figura AnKing com largura fixa de 418 px; o destino do LDL entrou no verso de ldl-clatrina, com a lâmina 140"),
 (1556476644918, "colesterol no frio aumenta a fluidez: dica 'increase or decrease' entrega por alternativa; o autoral colesterol-tampao cobra o tampão com o gráfico da aula"),
 (1556476890321, "colesterol no calor diminui a fluidez: mesma dica de alternativa; dentro de colesterol-tampao"),
 (1475982698531, "colesterol como regulador principal da fluidez: LowYield e repete colesterol-tampao"),
 (1475896627341, "configuração trans diminui fluidez: a aula fala de dupla cis, não trans"),
 (1554233272728, "cabeça hidrofílica e caudas hidrofóbicas: repete a nota NEBLI viva 1794507375315 (associada)"),
 (1554251037722, "glicoesfingolipídeo com dica de quatro lacunas: o gangliosídeo (1554251620923) já cobra glicolipídeo da lâmina 43"),
 (1556452183605, "lipídeos móveis e balsas com dica 'rigidly or freely': o autoral balsas cobra a composição da lâmina 60"),
 (1556477146218, "proteína transmembrana com dica 'part/entire': dentro do organizador modos-associacao"),
 (1556477369228, "proteína embebida com dica 'one/both': dentro do organizador modos-associacao"),
 (1701109438366, "junção ocludente como cerca: card AnKing-Master longo (parágrafo); o organizador mobilidade-restrita cobra a lâmina 102"),
 (1701507526682, "rede de espectrina: card longo de histologia da hemácia; a ideia do córtex entra no verso de mobilidade-restrita"),
 (1556498560153, "definição de exocitose sem o que a aula ensina (constitutiva × regulada); o autoral exocitose cobra"),
 (1555019749005, "membrana polarizada = diferença de potencial: não diz de onde vem o potencial (lâmina 15)"),
 (1554267941115, "micela dissolve lipossolúvel: digestão; a aula pede micela × bicamada pela forma"),
 (1556285511752, "micela solvatada: química de detergente, não a relação da aula"),
 (1701200962819, "endocitose em endotélio: card AnKing-Master longo; transcitose fica no autoral e na nota de IgA"),
]
FORA_DO_RECORTE = []
A_ = "A-bc03"
LAC_ = ("busquei em AnKing e Referências Externas por palavra (bilayer, amphipathic, cholesterol fluidity, unsaturated kink, flippase/scramblase, "
        "phosphatidylserine, micelle, liposome, glycocalyx, GPI, integral/peripheral, transmembrane helix, porin/beta barrel, tight junction, "
        "endocytosis, exocytosis, transcytosis) e por significado; nenhum card cobra esta relação do item")

CARDS = [
 # ── B1 importância (lâminas 4–23)
 au('funcoes-membrana', ORG('<b>Cell membranes</b> are crucial for the cell by:<br><br>- separating intracellular from extracellular fluid: {{c1::delimitation}}<br>- enclosing organelles with their own chemistry: {{c1::compartmentalization}}<br>- storing energy used for ATP synthesis and membrane potentials: {{c2::ion gradients}}<br>- carrying antigens, receptors and enzymes: {{c2::anchoring and signaling}}'),
    'R-org', A_, 'quatro funções da membrana na classificação do professor', 5, "a aula abre com essa lista e volta a ela nas lâminas 7, 12, 16 e 23",
    extra='Internal membranes let each organelle keep its own microenvironment and functions.<br>The plasma membrane also directs solute flow across epithelia.', itens=['L5', 'L8', 'L9'], organizador=True, lacuna=LAC_),
 au('bicamada-proteinas', 'In every cell membrane the <b>lipid bilayer</b> gives the basic structure and the barrier, while {{c1::proteins}} carry out most specific functions', 'V-pilar', A_, 'bicamada = estrutura; proteínas = funções', 4, "lâminas 4, 25, 28 e 77 e Alberts p. 372",
    extra='So membranes differ mainly by their proteins.<br>Proteins are about half the mass of the plasma membrane, yet lipids outnumber them about 50 to 1.', itens=['L4', 'L25', 'L28', 'L77', 'LV6'], lacuna=LAC_),
 sh(1794507381242, 'verde', A_, 'Na+ é o cátion de fora', 6, "nota NEBLI viva (Fisiologia 02): composição das lâminas 6 e 108", itens=['L6', 'L108']),
 sh(1794507380341, 'verde', A_, 'K+ e Mg2+ dentro', 6, "nota NEBLI viva (Fisiologia 02): composição das lâminas 6 e 108", itens=['L6', 'L108']),
 ak('atp-sintase', 1556681289426, 'A-aula', A_, 'ATP sintase usa gradiente de H+', 13, "o gradiente iônico como energia (lâminas 13, 14 e 104)", origin='AnKing-MCAT', itens=['L13', 'L14', 'L104'], extra_add=IMG(13)),
 au('potencial-membrana', 'When a few <b>positive ions</b> cross a membrane and leave the charges unbalanced right at its two faces, a {{c1::membrane potential}} appears, though both bulk solutions stay neutral', 'A-aula', A_, 'potencial de membrana por poucas cargas', 15, "lâminas 15 e 149",
    extra='The lipid bilayer keeps the separated charges apart.<br>The Na+/K+ pump and K+ leak channels build this potential (Physiology lessons).' + '<br><br>' + IMG(15), itens=['L15', 'L149'], lacuna=LAC_),
 au('proteinas-funcao', ORG('<b>Membrane proteins</b> by function:<br><br>- pumping Na+ out and K+ in: {{c1::transporter}}<br>- linking actin filaments to matrix proteins: {{c1::anchor}}<br>- binding a growth factor outside and signaling inside: {{c2::receptor}}<br>- making cAMP inside the cell: {{c2::enzyme}}'),
    'R-org', A_, 'quatro classes funcionais (Alberts, tabela 11-1)', 18, "lâminas 18 e 103; classificação do Alberts",
    extra='Examples: Na+/K+ pump, integrin, PDGF receptor, adenylyl cyclase.<br>Channels, identity markers and adhesion molecules are further roles in the lesson.', itens=['L18', 'L103'], organizador=True, lacuna=LAC_),
 sh(1791743339358, 'rosa', A_, 'CD14 + TLR4 reconhecem LPS', 19, "exemplo da lâmina 19 (receptor de membrana que recebe sinal externo)", itens=['L19']),
 sh(1790999272607, 'rosa', A_, 'PLC: PIP2 → IP3 libera Ca2+', 20, "exemplo de lipídeo de membrana na sinalização (lâminas 20 e 70)", itens=['L20', 'L70']),
 au('juncoes', ORG('<b>Cell junctions</b> by what they do:<br><br>- tie cytoskeletons of neighboring cells or cell to matrix: {{c1::anchoring}}<br>- seal neighboring cells so solutes cannot pass between them: {{c1::occluding}}<br>- let small molecules pass directly from cell to cell: {{c2::channel-forming}}<br>- relay signals across the contact: {{c2::signal-relaying}}'),
    'R-org', A_, 'quatro tipos de junção da lâmina 22', 22, "classificação da lâmina 22 (Alberts)",
    extra='Occluding junctions are tight junctions; channel-forming ones are gap junctions.<br>Desmosomes and adherens junctions are anchoring.', itens=['L22'], organizador=True, lacuna=LAC_),
 # ── B2 composição
 au('proteina-lipidio', 'Among cell membranes, the highest <b>protein-to-lipid ratio</b> is in the {{c1::inner mitochondrial}} membrane, which holds the respiratory chain and ATP synthase', 'A-aula', A_, 'razão proteína:lipídeo varia com a função', 29, "lâminas 29 e 61",
    extra='Myelin is the opposite: mostly lipid, an electrical insulator.<br>Lipid makeup also varies: mitochondrial membranes have almost no cholesterol.', itens=['L29', 'L61', 'F8-1'], lacuna=LAC_),
 # ── B3 lipídeos anfipáticos
 sh(1794507375315, 'verde', A_, 'fosfolipídeo anfipático', 32, "nota NEBLI viva (Fisiologia 02) que diz o item das lâminas 32 e 106", itens=['L32']),
 au('classes-lipidios', ORG('<b>Membrane lipids</b>, all amphipathic, fall into three classes:<br><br>- glycerol or sphingosine backbone with a phosphate head: {{c1::phospholipids}}<br>- rigid four-ring steroid with a small OH head: {{c1::cholesterol}}<br>- sugar head on a sphingosine backbone: {{c1::glycolipids}}'),
    'V-pilar', A_, 'três classes de lipídeos de membrana', 33, "lâminas 27 e 33 e Alberts p. 365",
    extra='Phospholipids are the most abundant.<br>Cholesterol is a sterol, about a fifth of plasma membrane lipid by weight in animal cells.', itens=['L27', 'L33', 'L38'], organizador=True, lacuna=LAC_),
 ak('glicerofosfolipideo', 1554249649148, 'A-aula', A_, 'fosfoglicerídeo tem esqueleto de glicerol', 34, "estrutura do fosfoglicerídeo da lâmina 34", origin='AnKing-MCAT', itens=['L34'],
    extra_add='Glycerol carries two fatty acid tails and a phosphate linked to an alcohol such as choline.<br>Tails have 14 to 24 carbons, usually one saturated and one with a cis double bond.'),
 ak('esfingomielina', 1476154238256, 'R-detalhe', A_, 'esfingomielina = ceramida + fosfocolina', 34, "fosfoesfingolipídeo da lâmina 34 e resumo de veteranos", itens=['F8-1', 'L34']),
 au('fosfatidilcolina', 'The most abundant <b>phospholipid</b> in most cell membranes is {{c1::phosphatidylcholine}}', 'A-aula', A_, 'fosfatidilcolina é a mais comum', 35, "lâmina 35 e Alberts p. 365",
    extra='Its small choline head sits on phosphate and glycerol, with two fatty acid tails.<br>Also called lecithin; it is concentrated in the outer leaflet.', itens=['L35'], lacuna=LAC_),
 ak('gangliosideo', 1554251620923, 'R-detalhe', A_, 'gangliosídeo = glicoesfingolipídeo com ácido siálico', 43, "glicolipídeos da lâmina 43", origin='AnKing-MCAT', itens=['L43', 'L92'],
    extra_add='The ganglioside GM1 on intestinal cells is the receptor that cholera toxin binds.'),
 # ── B4 formação espontânea
 au('efeito-hidrofobico', 'The tendency of <b>nonpolar molecules</b> to cluster in water, driven by freeing the <u>ordered water cage</u> around them, is the {{c1::hydrophobic effect}}', 'A-aula', A_, 'efeito hidrofóbico', 45, "lâmina 45 e Alberts p. 365",
    extra='No attraction between the tails is needed.<br>It drives micelle and bilayer formation.', itens=['L45'], lacuna=LAC_),
 au('micela-bicamada', 'In water, <b>cone-shaped</b> lipids with one tail, like detergents, form {{c1::micelles}}, while <b>cylinder-shaped</b> phospholipids with two tails form {{c1::bilayers}}', 'V-pilar', A_, 'forma da molécula decide micela × bicamada', 48, "lâminas 31, 46–48; P1 composta Q3a; Alberts p. 375",
    extra='A closed bilayer with water inside is a liposome; a micelle has no water core.' + '<br><br>' + IMG(48), itens=['L31', 'L46', 'L47', 'L48', 'F14-2', 'F4-1'], lacuna=LAC_),
 au('autosselamento', 'A flat <b>bilayer</b> closes into a sealed {{c1::compartment}} because hydrophobic edges exposed to water are energetically unfavorable', 'V-pilar', A_, 'bicamada se fecha e se autossela', 49, "lâmina 49 e Alberts p. 367–368",
    extra='The same force reseals small tears.<br>So amphipathic lipids always form closed compartments, the basis of the cell.' + '<br><br>' + IMG(49), itens=['L49', 'LV1'], lacuna=LAC_),
 # ── B5 fluidez
 au('flip-flop', 'In a <b>bilayer</b>, phospholipids diffuse laterally and rotate constantly, but moving to the other monolayer, called {{c1::flip-flop}}, is rare without enzymes', 'V-pilar', A_, 'movimentos dos fosfolipídeos; flip-flop raro', 50, "lâmina 50; P1 2024 Biocel Q2A",
    extra='Without help it happens less than once a month per lipid.<br>Flippases and translocators speed it up.' + '<br><br>' + IMG(50), itens=['L50', 'F13-2'], lacuna=LAC_),
 ak('mosaico-fluido', 1556428875225, 'A-aula', A_, 'modelo do mosaico fluido', 51, "lâmina 51 e P1 composta 2021", origin='AnKing-MCAT', itens=['L51', 'F12-1'],
    extra_add='Fluid: molecules move in the plane.<br>Mosaic: different components lie side by side.'),
 au('insaturacao-fluidez', '<b>Cis double bonds</b> kink fatty acid tails and keep them from packing, so unsaturated and {{c2::shorter}} tails make a bilayer more {{c1::fluid}}', 'V-prova', A_, 'insaturação e cauda curta aumentam fluidez', 54, "lâminas 36, 53–55; prova P1 2024 Biocel Q1; caderno P1 Q12 e Q15; composta Q5b",
    extra='Tight packing adds van der Waals contacts and raises the melting point, so saturated tails are viscous.<br>Heating also turns a gel bilayer fluid.' + '<br><br>' + IMG(54), itens=['L36', 'L53', 'L54', 'L55', 'F13-1', 'F10-1', 'F10-2', 'F14-1', 'F15-1'], lacuna=LAC_),
 au('homeoviscosa', '<i>E. coli</i> grown at <b>lower temperature</b> raises the share of {{c1::unsaturated}} fatty acids in its membrane, keeping fluidity constant', 'A-aula', A_, 'bactéria ajusta caudas à temperatura', 56, "lâmina 56 e P1 composta Q4",
    extra='Fluidity must stay in range so proteins diffuse and meet, membranes fuse and divide.<br>In the heat it makes more saturated, longer tails.' + '<br><br>' + IMG(56), itens=['L56', 'L52', 'F14-3', 'LV3'], lacuna=LAC_),
 au('colesterol-posicao', '<b>Cholesterol</b> inserts with its {{c1::hydroxyl}} group beside the phospholipid heads, so its rigid steroid rings stiffen the tail region nearest the surface', 'A-aula', A_, 'onde o colesterol fica e o que enrijece', 57, "lâminas 38, 39 e 57",
    extra='The deeper tail region stays more fluid.<br>The OH is the only polar part of cholesterol.' + '<br><br>' + IMG(57), itens=['L38', 'L39', 'L57'], lacuna=LAC_),
 au('colesterol-tampao', '<b>Cholesterol</b> makes a membrane less fluid in the heat and keeps it from freezing into a gel in the cold, so it acts as a fluidity {{c1::buffer}}', 'V-prova', A_, 'colesterol tampona a fluidez', 58, "lâmina 58, gráfico da bibliografia complementar; prova P1 2024 Bioq Q1",
    extra='Its rings fill gaps between tails: more packing, more rigidity, lower permeability.<br>Without it the bilayer changes abruptly from gel to fluid.' + '<br><br>' + IMGC, itens=['L58', 'F60-1', 'F13-3'], lacuna=LAC_),
 # ── B6 domínios
 au('balsas', '<b>Lipid rafts</b> are transient membrane domains enriched in cholesterol and {{c1::sphingolipids}} that gather GPI-anchored proteins', 'A-aula', A_, 'balsas lipídicas', 60, "lâminas 59, 60 e 101",
    extra='Their long saturated tails pack tightly with cholesterol, so the patch is thicker and more ordered.<br>Caveolin marks one kind of raft.', itens=['L59', 'L60', 'L101'], lacuna=LAC_),
 # ── B7 assimetria
 au('assimetria', ORG('<b>Plasma membrane</b> leaflets differ:<br><br>- <b>outer</b>: phosphatidylcholine, {{c1::sphingomyelin}} and glycolipids<br>- <b>cytosolic</b>: phosphatidylethanolamine, {{c2::phosphatidylserine}} and phosphatidylinositol'),
    'V-pilar', A_, 'que lipídeo fica em cada face', 62, "lâminas 40, 62, 63, 66; P1 2024 Biocel Q2A (não é simétrica)",
    extra='Cholesterol is spread almost evenly between the two leaflets.<br>Each face does a different job, so asymmetry matters.' + '<br><br>' + IMG(62), itens=['L40', 'L62', 'L63', 'L66', 'F13-2'], organizador=True, lacuna=LAC_),
 au('sintese-re-flipase', 'New <b>phospholipids</b> are added to the {{c1::cytosolic}} half of the <b>ER membrane</b>, and {{c2::flippases}} move some to the other half so both halves grow', 'A-aula', A_, 'síntese no RE e flipases', 64, "lâminas 64–65 e Alberts p. 371",
    extra='In the ER this transfer needs no ATP, so these flippases act like scramblases.<br>The ATP-driven flippases of the plasma membrane are different: they move specific lipids inward.' + '<br><br>' + IMG(65), itens=['L64', 'L65'], lacuna=LAC_),
 au('fosfoinositideos', '<b>Phosphatidylinositol</b> sits in the cytosolic leaflet, where kinases such as PI3K phosphorylate it into phosphoinositides that act as {{c1::docking sites}} for signaling proteins', 'A-aula', A_, 'PI citosólico vira sítio de ancoragem', 67, "lâminas 21, 67–69",
    extra='Phospholipase C also cleaves PI(4,5)P2 into IP3 and DAG.<br>This only works because PI faces the cytosol.', itens=['L67', 'L68', 'L69', 'L21'], lacuna=LAC_),
 ak('flipase', 1556452598362, 'A-aula', A_, 'flipase move lipídeo para a face citosólica', 71, "flipase da lâmina 71 (mantém a fosfatidilserina dentro)", origin='AnKing-MCAT', itens=['L71', 'F13-2']),
 au('ps-apoptose', 'In <b>apoptosis</b>, flippase shuts off and scramblase turns on, so {{c1::phosphatidylserine}} appears on the outer leaflet as an eat-me signal', 'A-aula', A_, 'fosfatidilserina exposta marca apoptose', 71, "exemplo das lâminas 71–72: perder a assimetria vira sinal",
    extra='Macrophages engulf the cell without releasing cytokines, so there is no inflammation.<br>In healthy cells it stays only in the cytosolic leaflet.' + '<br><br>' + IMG(71), itens=['L71', 'L72'], lacuna=LAC_),
 au('glicolipideo-externo', '<b>Glycolipids</b> get their sugars in the Golgi lumen and no flippase moves them, so in the plasma membrane they lie only in the {{c1::outer}} leaflet', 'V-pilar', A_, 'glicolipídeo só na face externa e por quê', 74, "lâminas 44, 74 e 75; Alberts p. 371–372",
    extra='Their sugars join those of glycoproteins in the glycocalyx.', itens=['L44', 'L74', 'L75'], lacuna=LAC_),
 au('orientacao-vesicula', 'When <b>vesicles</b> carry membrane between compartments, the <u>cytosolic face keeps facing the cytosol</u>, so the face that lined an organelle lumen becomes the {{c1::extracellular}} face', 'V-pilar', A_, 'membrana mantém orientação; lúmen vira exterior', 76, "lâmina 76; explica a topologia da glicosilação (lâmina 93)",
    extra='That is why sugars added in the ER and Golgi lumen end up outside the cell.' + '<br><br>' + IMG(76), itens=['L76', 'L93'], lacuna=LAC_),
 # ── B8 proteínas
 au('modos-associacao', ORG('<b>Membrane proteins</b> attach to the bilayer by:<br><br>- crossing it with hydrophobic segments: {{c1::transmembrane}}<br>- one amphipathic helix lying in the cytosolic leaflet: {{c1::monolayer-associated}}<br>- a covalently attached lipid group: {{c2::lipid-anchored}}<br>- weak bonds to other membrane proteins only: {{c2::peripheral}}'),
    'V-pilar', A_, 'quatro modos de associação (Alberts fig. 11-21)', 78, "lâminas 78, 80, 86–91; classificação do Alberts",
    extra='The first three are integral proteins.' + '<br><br>' + IMG(78), itens=['L78', 'L86', 'L87', 'L88', 'L91'], organizador=True, lacuna=LAC_),
 au('integral-periferica', '<b>Integral</b> proteins leave the membrane only with {{c1::detergents}}, while peripheral proteins are released by gentle salt or pH changes that keep the bilayer intact', 'V-prova', A_, 'como extrair integral × periférica', 79, "lâmina 79; prova (banco q-0005 (D); P1 2024 Biocel Q2A; Alberts p. 373–375",
    extra='Detergents have one tail, form micelles and coat hydrophobic segments, making them water-soluble.', itens=['L79', 'Q0005', 'F13-2', 'LV2'], lacuna=LAC_),
 ak('integral-nucleo', 1556477897058, 'A-aula', A_, 'integral toca o núcleo hidrofóbico', 80, "porções hidrofóbicas da lâmina 80", origin='AnKing-MCAT', itens=['L80']),
 au('alfa-helice-tm', 'A <b>polypeptide</b> crosses the bilayer as an {{c1::α-helix}} because there its <u>polar backbone groups</u> hydrogen-bond with each other, away from the lipids', 'V-prova', A_, 'por que o segmento transmembrana é α-hélice', 81, "lâminas 81 e 83; prova (banco q-0005 (A é falsa); composta Q5c; veteranos",
    extra='About 20 hydrophobic residues span the bilayer, side chains facing the tails.<br>Transmembrane β-sheets exist only as barrels (porins).', itens=['L81', 'L83', 'Q0005', 'F8-2', 'F14-1', 'F10-3'], lacuna=LAC_),
 au('helices-poro', 'In <b>multipass channels</b> and transporters, {{c1::amphipathic}} α-helices cluster with their <u>polar sides inward</u>, lining a water-filled pore', 'A-aula', A_, 'hélices anfipáticas formam o poro', 82, "lâmina 82 e Alberts p. 374",
    extra='Their hydrophobic sides face the lipid tails.<br>A single hydrophobic helix cannot form a channel.', itens=['L82'], lacuna=LAC_),
 au('barril-beta', 'Transmembrane <b>β-barrels</b> form large, rigid pores and are found only in the outer membranes of bacteria, {{c1::mitochondria}} and chloroplasts', 'A-aula', A_, 'barril β: onde e como', 85, "lâminas 84 e 85; banco q-0005",
    extra='Porins are the classic example.<br>α-helix bundles are more versatile and can change shape.' + '<br><br>' + IMG(85), itens=['L84', 'L85'], lacuna=LAC_),
 sh(1791576672240, 'rosa', A_, 'porinas', 85, "exemplo de barril β (lâmina 85)", itens=['L85']),
 au('ancora-lipidica-gpi', 'A <b>fatty acyl or prenyl</b> group holds a protein made in the cytosol on the {{c1::cytosolic}} face, while a {{c2::GPI}} anchor holds a protein on the outer face', 'A-aula', A_, 'âncora lipídica × GPI', 89, "lâminas 89 e 90",
    extra='GPI is glycosylphosphatidylinositol, added in the ER lumen.<br>Both proteins are integral, though outside the bilayer core.', itens=['L89', 'L90'], lacuna=LAC_),
 # ── B8b glicosilação e glicocálice
 ak('n-glicosilacao', 1468180493048, 'A-aula', A_, 'N-glicosilação no RE em asparagina', 93, "glicosilação da lâmina 93 (topologia)", itens=['L93', 'Q0005', 'F8-2']),
 au('glicocalice', '<b>Sugars</b> of glycoproteins, proteoglycans and glycolipids form the {{c1::glycocalyx}} on the <u>noncytosolic face</u>, which protects the cell and keeps blood cells from sticking', 'V-pilar', A_, 'glicocálice: o que é e para que serve', 94, "lâminas 94 e 95; Alberts p. 381",
    extra='It absorbs water and lubricates the surface.<br>Secreted molecules adsorb to it, so it blends into the extracellular matrix.' + '<br><br>' + IMG(94), itens=['L94', 'L95', 'L27', 'LV5'], lacuna=LAC_),
 au('reconhecimento', '<b>Cell-surface oligosaccharides</b> are branched and highly varied, so they carry information for cell–cell {{c1::recognition}}', 'V-prova', A_, 'açúcares de superfície no reconhecimento', 96, "lâmina 96; prova P1 2024 Biocel Q2A (não só proteção)",
    extra='Lectins bind specific sugars, as endothelial selectins do on leukocytes.<br>ABO blood groups differ by one terminal sugar on red cells.', itens=['L96', 'L97', 'F13-2', 'LV5'], lacuna=LAC_),
 au('abo', '<b>ABO blood group</b> antigens are oligosaccharides on red cells: type A ends in {{c1::N-acetylgalactosamine}} and type B in {{c2::galactose}}', 'R-detalhe', A_, 'açúcar terminal de A e B', 97, "exemplo da lâmina 97: um açúcar muda o reconhecimento",
    extra='Type O keeps only the shared core (H antigen).<br>One sugar is enough to change recognition by antibodies.', itens=['L97'], lacuna=LAC_),
 sh(1791780357418, 'rosa', A_, 'selectinas ligam sialil-Lewis X', 98, "exemplo da lâmina 98 (adesão transitória por carboidrato)", itens=['L98']),
 # ── B8c mobilidade e domínios
 au('fusao-celular', 'Fusing a <b>human</b> and a <b>mouse</b> cell and watching their labeled surface proteins mix within about 40 minutes showed that membrane proteins move by {{c1::lateral diffusion}}', 'A-aula', A_, 'experimento de fusão celular', 99, "lâmina 99 e Alberts p. 379",
    extra='At first each set stays on its own half of the hybrid cell.' + '<br><br>' + IMG(99), itens=['L99'], lacuna=LAC_),
 au('mobilidade-restrita', ORG('<b>Lateral mobility</b> of a membrane protein is restricted by tethering to:<br><br>- the cell cortex under the membrane: {{c1::cytoskeleton}}<br>- fibers outside the cell: {{c1::extracellular matrix}}<br>- proteins on a neighboring cell<br><br>or by diffusion barriers such as {{c2::tight junctions}}'),
    'V-pilar', A_, 'quatro modos de restringir a mobilidade', 102, "lâminas 100 e 102; banco q-0005 (C); Alberts p. 380",
    extra='Tight junctions keep apical and basolateral proteins apart; a sperm cell has three domains.<br>In red cells the cortex is a spectrin network.' + '<br><br>' + IMG(102), itens=['L100', 'L102', 'Q0005', 'LV4'], organizador=True, lacuna=LAC_),
 # ── B9 transporte (panorama; detalhes na Fisiologia 07, associados)
 sh(1794523242542, 'azul', A_, 'SGLT1 apical no enterócito', 11, "nota NEBLI viva (Fisiologia 07): glicose transcelular das lâminas 10, 11 e 134", itens=['L10', 'L11', 'L134']),
 sh(1794523167195, 'verde', A_, 'o que a bicamada barra', 106, "nota NEBLI viva (Fisiologia 07): lâminas 106–107 e P1 2024 Bioq Q3", itens=['L106', 'L107', 'F13-4']),
 sh(1794523230714, 'azul', A_, 'polares grandes não cruzam', 107, "nota NEBLI viva (Fisiologia 07): lâmina 107", itens=['L107', 'F13-4']),
 sh(1794523228921, 'azul', A_, 'gases por difusão simples', 110, "nota NEBLI viva (Fisiologia 07): lâminas 110 e 113", itens=['L110', 'L113']),
 sh(1794523237915, 'azul', A_, 'gradiente eletroquímico', 111, "nota NEBLI viva (Fisiologia 07): lâmina 111", itens=['L111']),
 sh(1794523230395, 'verde', A_, 'coeficiente de partição', 113, "nota NEBLI viva (Fisiologia 07): lâmina 113; banco q-0006 e q-0034", itens=['L113', 'Q0006', 'Q0034']),
 sh(1794523231816, 'azul', A_, 'difusão facilitada é passiva', 114, "nota NEBLI viva (Fisiologia 07): lâminas 114, 118, 119 e 122", itens=['L114', 'L118', 'L119', 'L122']),
 sh(1794523235310, 'rosa', A_, 'canal sem comporta', 115, "nota NEBLI viva (Fisiologia 07): lâmina 115", itens=['L115']),
 sh(1794523236226, 'azul', A_, 'comportas', 116, "nota NEBLI viva (Fisiologia 07): lâminas 116 e 147", itens=['L116', 'L147', 'L152']),
 sh(1794523235789, 'verde', A_, 'canal × transportador', 120, "nota NEBLI viva (Fisiologia 07): lâminas 117 e 120", itens=['L117', 'L120']),
 sh(1794523233466, 'verde', A_, 'simples × mediado satura', 123, "nota NEBLI viva (Fisiologia 07): gráfico da lâmina 123", itens=['L123']),
 sh(1794523231042, 'azul', A_, 'ativo primário = ATP direto', 127, "nota NEBLI viva (Fisiologia 07): lâmina 127", itens=['L127']),
 sh(1794523242097, 'azul', A_, 'simporte', 128, "nota NEBLI viva (Fisiologia 07): lâmina 128", itens=['L128']),
 sh(1794523242865, 'azul', A_, 'antiporte', 128, "nota NEBLI viva (Fisiologia 07): lâmina 128", itens=['L128']),
 sh(1794523240221, 'verde', A_, 'bomba: 3 Na+ fora', 129, "nota NEBLI viva (Fisiologia 07): lâminas 129, 130 e 148", itens=['L129', 'L130', 'L148']),
 sh(1794523240562, 'verde', A_, 'bomba: 2 K+ dentro', 129, "nota NEBLI viva (Fisiologia 07): lâminas 129, 130 e 148", itens=['L129', 'L130', 'L148']),
 sh(1794523241618, 'azul', A_, 'Na+/glicose = secundário', 132, "nota NEBLI viva (Fisiologia 07): lâminas 132–134 e P1 2024 Bioq Q4", itens=['L132', 'L133', 'L134', 'F13-5']),
 au('tipos-transporte', ORG('<b>Transport across membranes</b>:<br><br>- down the gradient, with no energy input: {{c1::passive}} (simple, facilitated, osmosis)<br>- against the gradient, using ATP or an ion gradient: {{c1::active}} (primary, secondary)<br>- cargo wrapped in membrane: {{c2::vesicular}} (endocytosis, exocytosis, transcytosis)'),
    'V-pilar', A_, 'três grandes tipos de transporte', 109, "lâmina 109 (repetida em 111, 112, 121, 124, 135)", extra='Channels and carriers do facilitated diffusion; only carriers can do active transport.', itens=['L109'], organizador=True, lacuna=LAC_),
 au('modos-ativo', ORG('<b>Active transport</b> is driven by:<br><br>- ATP hydrolyzed by the carrier itself: {{c1::primary}} active transport<br>- another solute moving down its gradient: {{c1::secondary}} active transport<br>- light absorbed by the pump, as in bacteriorhodopsin: light-driven pump'),
    'A-aula', A_, 'três modos de dirigir o transporte ativo', 126, "lâminas 125, 126 e 131", extra='All move solutes against their electrochemical gradient.' + '<br><br>' + IMG(126), itens=['L125', 'L126', 'L131'], organizador=True, lacuna=LAC_),
 sh(1794507382365, 'azul', A_, 'gradiente de Na+ move o secundário', 132, "nota NEBLI viva (Fisiologia 02): lâminas 132–133 e P1 2024 Bioq Q4", itens=['L132', 'L133', 'F13-5']),
 ak('pinocitose', 1556498358016, 'A-aula', A_, 'pinocitose = líquido', 137, "tipos de endocitose (lâminas 137–138)", origin='AnKing-MCAT', itens=['L137', 'L138']),
 ak('fagocitose', 1556498375740, 'A-aula', A_, 'fagocitose = partículas grandes', 137, "tipos de endocitose (lâmina 137)", origin='AnKing-MCAT', itens=['L137']),
 sh(1791780361129, 'azul', A_, 'fagossomo funde com lisossomo', 139, "nota NEBLI viva (UC03): sequência da fagocitose da lâmina 139", itens=['L139']),
 ak('ldl-clatrina', 1475966811586, 'A-aula', A_, 'LDL entra por fosseta de clatrina', 140, "endocitose mediada por receptor (lâminas 137 e 140; veteranos P2)", itens=['L140', 'L137', 'F42-1'], extra_add='The vesicle loses its coat and fuses with an endosome; receptors recycle and LDL goes to the lysosome, which frees cholesterol.<br><br>' + IMG(140)),
 au('exocitose', '<b>Exocytosis</b> is {{c1::constitutive}} when vesicles fuse with the plasma membrane <u>continuously</u>, and {{c1::regulated}} when they wait for a signal such as a rise in Ca2+', 'A-aula', A_, 'exocitose constitutiva × regulada', 142, "lâminas 109, 141 e 142",
    extra='In both, the vesicle docks and its membrane fuses, releasing the contents outside.' + '<br><br>' + IMG(141), itens=['L142'], lacuna=LAC_),
 au('transcitose', 'In {{c1::transcytosis}}, a <b>vesicle</b> taken up on one side of an epithelial or endothelial cell crosses it and is released on the opposite side', 'A-aula', A_, 'transcitose', 144, "lâminas 143–144",
    extra='It moves macromolecules across a cell layer, for example across capillary endothelium.' + '<br><br>' + IMG(143), itens=['L144'], lacuna=LAC_),
 sh(1791629596922, 'rosa', A_, 'IgA atravessa por transcitose', 144, "exemplo de transcitose", itens=['L144']),
 # ── B10 propriedades elétricas (panorama)
 au('canal-na-estados', 'A voltage-gated <b>Na+ channel</b> goes from closed to open when the membrane depolarizes, then becomes {{c1::inactivated}} and cannot reopen until the membrane repolarizes', 'A-aula', A_, 'fechado → aberto → inativado', 150, "lâminas 150–151 (panorama; o potencial de ação é aprofundado na Fisiologia 19)",
    extra='Inactivation ends Na+ entry and keeps the action potential moving forward only.' + '<br><br>' + IMG(150), itens=['L150', 'L151'], lacuna=LAC_),
]

# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05, 13/11): achados de auditoria-completude.json; NEBLI vivo e AnKing do tema antes de autoral (busca/semantica.jsonl, chaves rev-*).
RPE_ = "revisão pós-entrega: " + LAC_ + ". Busca de 13/11 por significado em todos os acervos (rev-primary, rev-pump, rev-rme, rev-chan, rev-diff, rev-fenestr, rev-tmres, rev-cortex, rev-tight, rev-uniport, rev-fluid, rev-gel, rev-bacterio, rev-synapse) e seções OME/First Aid de membrana: nenhum card diz esta relação."
CARDS += [
 au('rpe-funcoes-proteinas', ORG('<b>Membrane proteins</b> by role:<br><br>- glycans that label the cell: {{c1::identity markers}}<br>- binding another cell or the matrix: {{c1::adhesion molecules}}<br>- a pore that lets ions through: {{c1::channels}}'), 'A-aula', A_, 'marcador, adesão e canal', 103, "lâmina 103", extra='Receptors, enzymes, anchors and transporters complete the list.<br>ABO antigens are identity markers and selectins are adhesion molecules.', itens=['L103'], lacuna=RPE_, organizador=True),
 sh(1794533400411, 'azul', A_, 'glicerofosfolipídeo: ácido fosfatídico + álcool', 34, "nota NEBLI viva (Bioquímica 05): a estrutura do fosfoglicerídeo da lâmina 34", itens=['L34']),
 sh(1794534419008, 'azul', A_, 'DAG fica na membrana e ativa PKC', 20, "nota NEBLI viva (Fisiologia 23/24): o destino do DAG da PLC (lâminas 20 e 70)", itens=['L20', 'L70']),
 au('rpe-por-que-fluida', '<b>Membrane fluidity</b> is kept in range so membrane proteins can {{c1::diffuse}} and meet, membranes can fuse, and new lipids spread from where they are made', 'A-aula', A_, 'por que a fluidez é regulada', 52, "lâmina 52; Alberts p. 369-370; P1 Q4a e caderno q112a", extra='It also lets membrane be shared between the two daughter cells.<br>Signaling depends on receptors and enzymes meeting in the plane.', itens=['L52', 'LV3', 'F14-3'], lacuna=RPE_),
 au('rpe-gel', 'Cooling slows the lipid tails until a fluid <b>bilayer</b> turns into an ordered {{c1::gel}}, and warming melts it back', 'A-aula', A_, 'temperatura: fluido × gel', 53, "lâmina 53; P1 Biocel Q1", extra='In the gel the tails pack in an orderly, crystal-like array.<br>The transition comes at a higher temperature for longer, more saturated tails.', itens=['L53'], lacuna=RPE_),
 sh(1794533397009, 'azul', A_, 'saturação e ponto de fusão', 55, "nota NEBLI viva (Bioquímica 05): gordura saturada sólida, insaturada líquida (lâmina 55)", itens=['L55']),
 au('rpe-residuos-tm', 'The side chains of a <b>transmembrane α-helix</b> face the lipid tails, so they are mostly {{c1::nonpolar}}', 'A-aula', A_, 'aminoácidos do domínio transmembrana', 78, "lâmina 78; P1 Q5c e caderno q105c (discursiva)", extra='The domains on either side of the membrane sit in water and carry more polar and charged residues.<br>About 20 residues are enough to span the bilayer.', itens=['L78', 'F14-1'], lacuna=RPE_),
 au('rpe-dominios', 'In an <b>epithelium</b>, a belt of {{c1::tight junctions}} keeps membrane proteins from diffusing between the apical and basolateral surfaces', 'A-aula', A_, 'domínios apical e basolateral', 100, "lâmina 100; Alberts p. 379-380", extra='Uptake carriers stay on the lumen side and release carriers on the blood side, so solutes cross the cell in one direction.', itens=['L100'], lacuna=RPE_),
 au('rpe-cortex', 'Under the plasma membrane, the <b>cell cortex</b>, a mesh of fibrous proteins, gives the membrane {{c1::mechanical}} strength and shape', 'A-aula', A_, 'córtex celular dá força', 102, "lâmina 102; Alberts p. 377-379", extra='In red blood cells the mesh is built on spectrin and holds the flat disc shape.<br>It also tethers membrane proteins and so limits their lateral diffusion.', itens=['L102', 'LV4'], lacuna=RPE_),
 sh(1794523230059, 'azul', A_, 'fluxo líquido a favor do gradiente', 110, "nota NEBLI viva (Fisiologia 07): a definição de difusão das lâminas 110-111", itens=['L110', 'L111']),
 sh(1794523229290, 'azul', A_, 'difusão vem da agitação térmica', 110, "nota NEBLI viva (Fisiologia 07): a origem térmica da difusão (lâminas 110-111)", itens=['L110', 'L111']),
 au('rpe-seletividade', 'A <b>channel</b> selects ions by the {{c1::diameter}}, shape and charge of its pore, without binding them as a carrier does', 'A-aula', A_, 'seletividade do canal', 117, "lâmina 117; caderno q56-65", extra='A gate decides when the channel opens; the pore decides which ion passes.<br>Because nothing is bound, ions flow through as soon as the gate is open.', itens=['L117'], lacuna=RPE_),
 au('rpe-bacteriorrodopsina', 'In <b>bacteriorhodopsin</b>, light changes the shape of the bound {{c1::retinal}}, and the protein pumps protons out of the cell', 'R-detalhe', A_, 'bomba dirigida por luz', 126, "lâmina 126; Alberts p. 375-376", extra='The proton gradient stores the energy, like water behind a dam, and ATP synthase can use it to make ATP.', itens=['L126'], lacuna=RPE_),
 au('rpe-ativo-primario', 'In <b>primary active transport</b>, ATP hydrolysis changes the {{c1::conformation}} of the pump, so its bound solute is released on the side where it is more concentrated', 'A-aula', A_, 'etapas do transporte ativo primário', 127, "lâmina 127; resumo de veterano P1 aula 6", extra='The pump itself receives the energy, often as a phosphate from ATP.<br>Without that input a carrier could only move solute down its gradient.', itens=['L127'], lacuna=RPE_),
 au('rpe-uniporte', ORG('<b>Carriers</b> by the solutes they move:<br><br>- one solute: {{c1::uniport}}<br>- two solutes, same direction: {{c1::symport}}<br>- two solutes, opposite directions: {{c1::antiport}}'), 'A-aula', A_, 'uniporte, simporte, antiporte', 128, "lâmina 128", extra='Symports and antiports are coupled transporters: in secondary active transport, one solute going down its gradient drives the other uphill.', itens=['L128'], lacuna=RPE_, organizador=True),
 sh(1794523240890, 'azul', A_, 'fosforilação vira os sítios para fora', 129, "nota NEBLI viva (Fisiologia 07): a etapa do ciclo da bomba (lâminas 129 e 148)", itens=['L129', 'L148']),
 sh(1794523241269, 'azul', A_, 'bomba eletrogênica', 129, "nota NEBLI viva (Fisiologia 07/15): 3 Na+ por 2 K+ move carga (lâminas 129 e 148)", itens=['L129', 'L148']),
 sh(1794534369633, 'rosa', A_, 'rotas ao lisossomo: endocitose × fagocitose', 137, "nota NEBLI viva (Biologia Celular 16): compara as endocitoses da lâmina 137", itens=['L137']),
 sh(1794534369134, 'azul', A_, 'pH do endossomo solta o ligante, receptor volta', 140, "nota NEBLI viva (Biologia Celular 16): a etapa que faltava na endocitose mediada por receptor (lâmina 140)", itens=['L140']),
 au('rpe-capilar-fenestrado', 'In a <b>fenestrated capillary</b>, pores in the endothelium let water, ions and small solutes through but hold back {{c1::plasma proteins}}', 'A-aula', A_, 'capilar fenestrado', 144, "lâmina 144; P1 Fisio Q13; resumo de veterano P1 aula 2", extra='So plasma and interstitial fluid have the same ion composition, while the cytosol, behind a selective plasma membrane, differs.', itens=['L144'], lacuna=RPE_),
 au('rpe-potencial-k', 'At rest, K+ leaves the cell through open {{c1::leak channels}} while its anions stay behind, which makes the <b>cell interior</b> negative', 'A-aula', A_, 'K+ sai por canais de escape', 148, "lâminas 148-149", extra='The Na+/K+ pump builds the K+ gradient that drives this exit.<br>Charge piles up until the voltage opposes further K+ exit.', itens=['L148', 'L149', 'L15'], lacuna=RPE_),
 au('rpe-sinapse', 'At a <b>chemical synapse</b>, the neurotransmitter opens {{c1::ligand-gated}} channels on the target cell, turning a chemical signal into an electrical one', 'A-aula', A_, 'sinapse química', 152, "lâmina 152", extra='Ions then flow through the open channels down their gradients and change the membrane potential.', itens=['L152'], lacuna=RPE_),
]

CORRECOES = {
"bicamada-proteinas": [
"The <b>lipid bilayer</b> gives a membrane its structure and barrier, while <b>proteins</b> do most specific functions and make up about {{c1::half}} of the plasma membrane mass",
"Yet lipid molecules outnumber protein molecules about 50 to 1, because lipids are much smaller.<br>The bilayer itself is only about 5 nm thick.<br>So membranes differ mainly by their proteins."
],
"funcoes-membrana": [
"<b>Cell membranes</b> serve the cell by:<br><br>- separating intracellular from extracellular fluid: {{c1::delimitation}}<br>- enclosing organelles with their own chemistry: {{c1::compartmentalization}}<br>- storing energy used for ATP synthesis and membrane potentials: {{c2::ion gradients}}<br>- carrying antigens, receptors and enzymes: {{c2::anchoring and signaling}}",
"Internal membranes let each organelle keep its own microenvironment and functions.<br>The plasma membrane also directs solute flow across epithelia."
],
"juncoes": [
"<b>Cell junctions</b> by what they do:<br><br>- tie cytoskeletons of neighboring cells, or a cell to the matrix: {{c1::anchoring}}<br>- seal neighboring cells so solutes cannot pass between them: {{c1::occluding}}<br>- let small molecules pass directly from cell to cell: {{c2::channel-forming}}<br>- pass a message to the next cell, as at synapses: {{c2::signal-relaying}}",
"Occluding junctions are tight junctions, and channel-forming ones are gap junctions.<br>Desmosomes and adherens junctions are anchoring."
],
"proteina-lipidio": [
"Among common cell membranes, the highest <b>protein-to-lipid ratio</b> is in the {{c1::inner mitochondrial}} membrane, which holds the respiratory chain and ATP synthase",
"Myelin is the opposite.<br>It is mostly lipid, rich in sphingomyelin, and acts as an electrical insulator."
],
"fosfatidilcolina": [
"The most abundant <b>phospholipid</b> in most cell membranes is {{c1::phosphatidylcholine}}",
"Its small choline head sits on phosphate and glycerol, with two fatty acid tails.<br>Also called lecithin, it is concentrated in the outer leaflet."
],
"micela-bicamada": [
"In water, <b>cone-shaped</b> lipids with one tail, like detergents, form {{c1::micelles}}, while <b>cylinder-shaped</b> phospholipids with two tails form {{c1::bilayers}}",
"A closed bilayer with water inside is a liposome, while a micelle has no water core.<br><br><img src=\"bc03-s48.png\" style=\"width:100%;max-width:700px;height:auto\">"
],
"autosselamento": [
"A flat <b>bilayer</b> closes into a sealed compartment, and reseals when torn, because its hydrophobic {{c1::edges}} would be exposed to water",
"Exposed edges are energetically unfavorable, so a closed sphere is the stable form.<br>Amphipathic lipids therefore always form closed compartments, the basis of the cell.<br><br><img src=\"bc03-s49.png\" style=\"width:100%;max-width:700px;height:auto\">"
],
"assimetria": [
"<b>Plasma membrane</b> leaflets differ:<br><br>- <b>outer</b>: {{c1::phosphatidylcholine}}, {{c1::sphingomyelin}} and glycolipids<br>- <b>cytosolic</b>: {{c2::phosphatidylethanolamine}}, {{c2::phosphatidylserine}} and phosphatidylinositol",
"Cholesterol is spread almost evenly between the two leaflets.<br>Phosphatidylinositol on the cytosolic face is used for signaling, and glycolipid sugars on the outer face for recognition.<br><br><img src=\"bc03-s62.png\" style=\"width:100%;max-width:700px;height:auto\">"
],
"modos-associacao": [
"<b>Membrane proteins</b> attach to the bilayer by:<br><br>- crossing it with hydrophobic segments: {{c1::transmembrane}}<br>- one amphipathic helix lying in the cytosolic leaflet: {{c1::monolayer-associated}}<br>- a covalently attached fatty acid, prenyl or GPI group: {{c2::lipid-anchored}}<br>- weak bonds to other membrane proteins only: {{c2::peripheral}}",
"The first three are integral proteins.<br><br><img src=\"bc03-s78.png\" style=\"width:100%;max-width:700px;height:auto\">"
],
"barril-beta": [
"Transmembrane <b>β-barrels</b> form large, rigid pores and are restricted to the {{c1::outer}} membranes of bacteria, mitochondria and chloroplasts",
"Porins are the classic example.<br>α-helix bundles are more versatile and can change shape.<br><br><img src=\"bc03-s85.png\" style=\"width:100%;max-width:700px;height:auto\">"
],
"ancora-lipidica-gpi": [
"A covalently attached {{c1::lipid}} group addresses a protein made in the cytosol to the <b>cytosolic face</b> of the membrane, while a {{c2::GPI}} anchor holds a protein on the <b>outer face</b>",
"GPI stands for glycosylphosphatidylinositol.<br>Both anchored kinds are integral proteins, freed only by detergents, even though the protein itself lies outside the bilayer."
],
"reconhecimento": [
"<b>Cell-surface oligosaccharides</b> are branched and highly varied, so they carry information for cell-to-cell {{c1::recognition}}",
"Lectins bind specific sugars, as selectins on endothelium do with sugars on leukocytes.<br>ABO blood groups differ by one terminal sugar on red cells."
],
"fusao-celular": [
"Fusing a <b>human</b> and a <b>mouse</b> cell and watching their labeled surface proteins mix within about 40 minutes showed that membrane proteins move by {{c1::lateral diffusion}}",
"At first each set stays on its own half of the hybrid cell.<br><br><img src=\"bc03-s99.png\" style=\"width:100%;max-width:700px;height:auto\">"
],
"mobilidade-restrita": [
"<b>Lateral mobility</b> of a membrane protein is restricted by tethering to:<br><br>- the cell cortex under the membrane: {{c1::cytoskeleton}}<br>- fibers outside the cell: {{c1::extracellular matrix}}<br>- proteins on a neighboring cell<br><br>or by diffusion barriers such as {{c2::tight junctions}}",
"Tight junctions keep apical and basolateral proteins apart, and a sperm cell has three membrane domains.<br>In red cells the cortex is a spectrin network.<br><br><img src=\"bc03-s102.png\" style=\"width:100%;max-width:700px;height:auto\">"
],
"tipos-transporte": [
"<b>Transport across membranes</b>:<br><br>- down the gradient, with no energy input: {{c1::passive}} (simple, facilitated, osmosis)<br>- against the gradient, using ATP or an ion gradient: {{c1::active}} (primary, secondary)<br>- cargo wrapped in membrane: {{c2::vesicular}} (endocytosis, exocytosis, transcytosis)",
"Channels and carriers both do facilitated diffusion, but only carriers can do active transport."
],
"transcitose": [
"In {{c1::transcytosis}}, a <b>vesicle</b> taken up on one side of an epithelial or endothelial cell crosses it and is released on the opposite side",
"It moves macromolecules across a cell layer, for example across capillary endothelium.<br><br><img src=\"bc03-s143.png\" style=\"width:100%;max-width:700px;height:auto\">"
],
"canal-na-estados": [
"A voltage-gated <b>Na+ channel</b> goes from closed to open when the membrane depolarizes, and then enters the {{c1::inactivated}} state",
"An inactivated channel cannot reopen until the membrane repolarizes.<br>This ends Na+ entry and keeps the action potential moving forward only.<br><br><img src=\"bc03-s150.png\" style=\"width:100%;max-width:700px;height:auto\">"
]
}  # revisor único (revisao.json), aplicadas pelo executor
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _c['text'], _c['extra'] = CORRECOES[_c['key']]
        if '<br><br>-' in _c['text']:
            _c['text'] = ORG(_c['text']); _c['organizador'] = True
for _c in CARDS:  # organizador: conjunto no mesmo índice (gate de indução, v8+)
    if _c.get('organizador'):
        _c['text'] = _re.sub(r'\{\{c\d+::', '{{c1::', _c['text'])
finalizar(CARDS, HERE, BUSCA)

# Forma (gate 7): negrito/itálico/sublinhado sai de dentro da lacuna nas cópias de acervo; lacuna longa do gangliosídeo encurtada
from nebli.spec_lib import _call as _ac
_srcs = {c["src"]: c for c in CARDS if c["kind"] == "text"}
for _n in _ac("notesInfo", notes=list(_srcs)):
    _t = _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|strong|em)>", "", m.group(2)) + "}}", _t, flags=_re.S)
    _novo = _re.sub(r"\{\{c2::\s*one or more sialic acids\s*\}\}", "one or more {{c2::sialic acids}}", _novo)
    if _novo != _t:
        _c = _srcs[_n["noteId"]]
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "formatação tirada de dentro da lacuna (e, no gangliosídeo, lacuna encurtada para 'sialic acids'); texto igual"
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"})

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"rpe-uniporte": "ganho: o critério que compara os três modos e o uniporte, que não tinha card (lâmina 128)", "barril-beta": "ganho: relações diferentes; aqui a membrana externa de bactéria, mitocôndria e cloroplasto onde há barris β, lá a face da membrana plasmática onde ficam os glicolipídeos"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "como a membrana é construída (bicamada anfipática, fluida e assimétrica, proteínas, glicocálice) e o panorama do transporte", "centrais": [["núcleo da membrana", "classes-lipidios", "assimetria", "modos-associacao", "mobilidade-restrita", "tipos-transporte", "bicamada-proteinas", "micela-bicamada", "autosselamento", "flip-flop", "insaturacao-fluidez", "colesterol-tampao", "glicolipideo-externo", "orientacao-vesicula", "integral-periferica", "alfa-helice-tm", "glicocalice", "reconhecimento"]], "exemplos": ["ps-apoptose", "abo", "sh-1791780357418", "sh-1791743339358", "sh-1790999272607", "sh-1791629596922", "sh-1791576672240"], "outras_aulas": ["transporte detalhado (Fisiologia 07, associado)", "potencial de repouso e de ação (Fisiologia 15 e 19)", "tráfego vesicular RE-Golgi (Compartimentos II e III)", "estrutura secundária pela sequência (Bioquímica 08)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
