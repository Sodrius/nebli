# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20
_MOT = ("Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); "
        "quando há extra_add, uma linha da aula acrescentada sem apagar o original")
_SH = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bm24-20261113a"
SHORT = "bm24"
LESSON = "2026-uc01-biologia-molecular-24-regulacao-expressao"
DECK = "NEBLI::UC01::P3::Biologia Molecular::24 Regulação da expressão gênica"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 13/11/2026"
MEDIA = {f"bm24-s{n}.png": f"img/bm24-s{n}.png" for n in (10, 12, 14, 18, 21)}
IMG = lambda n: f'<img src="bm24-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (13/11/2026): palavra-chave em AnKing e Referências Externas (busca/anking.txt); palavra no NEBLI vivo (UC03 Óperon 29, Expressão 46 e 52, RNAs não codificadores 54). ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-bm24"
LAC_ = ("busquei em AnKing e AnKing-MCAT (palavra: operon, lac, trp, repressor, inducer, catabolite activator, cAMP, housekeeping, constitutive, histone acetylation, HDAC, coactivator, ferritin, iron-responsive, enhancer) "
        "e no NEBLI vivo por palavra; nenhum card cobra esta relação do item")

CARDS = [
 # B1
 au('temporal-espacial', '<div data-nebli-organizacao="true"><b>Gene expression control</b>:<br><br>- on only at a certain stage, as in the embryo: {{c1::temporal}}<br>- on only in a certain cell type, as myelin proteins in glia: {{c1::spatial}}</div>', 'V-pilar', A_, 'temporal × espacial', 2, "lâminas 1 e 2",
    extra='Regulating when and where each gene is on is what lets cells with the same DNA become different.', itens=['L1', 'L2'], organizador=True, contraste_complementar=True, lacuna=LAC_),
 sh(1791627546427, 'verde', A_, 'genes housekeeping', 3, "lâmina 3 (NEBLI UC03 46)", itens=['L3']),
 au('regulado', 'A gene expressed only in one specialized tissue, such as <b>β-globin</b> in red blood cell precursors, is a {{c1::regulated}} gene, not a housekeeping one', 'A-aula', A_, 'gene regulado', 3, "lâmina 3",
    extra='Regulated genes can also be limited to a few tissues, or to one cell and its clone, as antibody genes in a B cell.', itens=['L3'], lacuna=LAC_),
 sh(1791627546300, 'azul', A_, 'regulação leva à diferenciação', 2, "lâmina 2 (NEBLI UC03 46)", itens=['L2']),
 au('niveis', '<div data-nebli-organizacao="true"><b>Levels of control</b> of a eukaryotic protein\'s amount:<br><br>- unpacking DNA: {{c1::chromatin}}<br>- making RNA: transcription<br>- cap, tail and splicing: {{c1::processing}}<br>- leaving the nucleus: {{c1::export}}<br>- then translation and post-translation</div>', 'V-pilar', A_, 'níveis de controle', 17, "lâminas 4 e 17; q-0309",
    extra='Bacteria regulate mostly at transcription, since they have no nucleus to separate the steps.', itens=['L4', 'L17', 'Q0309'], organizador=True, lacuna=LAC_),
 sh(1791664578043, 'azul', A_, 'controle negativo × positivo', 5, "lâmina 5 (NEBLI UC03 29)", itens=['L5']),
 # B2
 sh(1791664580157, 'verde', A_, 'óperon = genes de uma via', 6, "lâmina 6 (NEBLI UC03 29)", itens=['L6']),
 sh(1791664580289, 'azul', A_, 'mRNA policistrônico', 6, "lâmina 6 (NEBLI UC01 20)", itens=['L6']),
 sh(1791664581801, 'verde', A_, 'operador', 7, "lâmina 7 (NEBLI UC03 29)", itens=['L7']),
 sh(1791664581049, 'azul', A_, 'lacI codifica o repressor', 7, "lâmina 7 (NEBLI UC03 29)", itens=['L7']),
 sh(1791664580657, 'azul', A_, 'lacZ', 9, "lâminas 7 e 9 (NEBLI UC03 29)", itens=['L9', 'L7']),
 sh(1791664580774, 'azul', A_, 'lacY', 9, "lâmina 9 (NEBLI UC03 29)", itens=['L9']),
 sh(1791664580900, 'rosa', A_, 'lacA', 9, "lâmina 9 (NEBLI UC03 29)", itens=['L9']),
 sh(1791665306364, 'verde', A_, 'alolactose solta o repressor', 9, "lâmina 9; prova P3 (gabarito) (NEBLI UC03 29)", itens=['L9', 'R1']),
 sh(1791664582271, 'azul', A_, 'lactose alta tira o repressor', 8, "lâminas 8–10 (NEBLI UC03 29)", itens=['L8', 'L10']),
 sh(1791664581670, 'verde', A_, 'lac é induzível', 14, "lâmina 14; q-0318 (NEBLI UC03 29)", itens=['L14', 'Q0318']),
 sh(1791664579655, 'azul', A_, 'CAP com cAMP', 14, "q-0109; Alberts (NEBLI UC03 29)", itens=['Q0109', 'BL1']),
 sh(1791664585721, 'azul', A_, 'glicose baixa + lactose: alto', 14, "q-0109 (NEBLI UC03 29)", itens=['Q0109', 'Q0305']),
 sh(1791664585845, 'azul', A_, 'glicose baixa sem lactose: baixo', 14, "q-0109 (NEBLI UC03 29)", itens=['Q0109', 'Q0305']),
 sh(1791664586096, 'azul', A_, 'duas condições para o lac', 14, "q-0109 (NEBLI UC03 29)", itens=['Q0109', 'Q0305']),
 au('glicose-lactose', 'With both glucose and lactose, the lac repressor leaves the operator but <b>cAMP</b> is low, so lac transcription stays {{c1::low}}', 'A-aula', A_, 'glicose + lactose', 14, "q-0109, q-0305",
    extra='Glucose keeps cAMP low, so CAP cannot help RNA polymerase.<br>The cell uses glucose first and lactose only when glucose runs out.', itens=['Q0109', 'Q0305'], lacuna=LAC_),
 sh(1791664579525, 'azul', A_, 'correpressor', 13, "lâmina 13 (NEBLI UC03 29)", itens=['L13']),
 sh(1791664579355, 'azul', A_, 'óperon repressível normalmente ligado', 12, "lâminas 11 e 12 (NEBLI UC03 29)", itens=['L11', 'L12']),
 au('trp-alto', 'When <b>tryptophan</b> is plentiful, it binds the trp repressor, which then sits on the operator and turns the operon {{c1::off}}', 'A-aula', A_, 'trp alto desliga', 12, "lâminas 11–13",
    extra='The trp operon encodes the enzymes that make tryptophan, so the cell stops making what it already has.<br><br>' + IMG(12), itens=['L12', 'L11', 'L13', 'L14', 'R1', 'R2', 'Q0318'], lacuna=LAC_),
 au('lac-figura', 'Without lactose the <b>lac repressor</b> blocks the operator; with lactose, its isomer allolactose binds the repressor, which lets go, and the {{c1::polycistronic}} mRNA is made', 'A-aula', A_, 'lac OFF × ON', 10, "lâminas 8–10",
    extra='The single mRNA carries lacZ, lacY and lacA, so the three enzymes are made together.<br><br>' + IMG(10), itens=['L10', 'L8', 'L9'], lacuna=LAC_),
 sh(1791664583721, 'rosa', A_, 'IPTG induz', 15, "P2 2008 q5 c; caderno P1 (NEBLI UC03 29)", itens=['P1', 'P3']),
 au('principios-proc', 'In <b>bacteria</b> most genes are kept off by inhibitor proteins and turned on by a small {{c1::inducer}} molecule that signals a change in the environment', 'A-aula', A_, 'princípios em procariotos', 15, "lâmina 15",
    extra='This lets bacteria adapt fast, and genes that work together share one operon.', itens=['L15', 'AP1'], lacuna=LAC_),
 # B3
 au('iniciacao-critica', '<b>Eukaryotic genes</b> are not grouped in {{c1::operons}}, so genes that work together share regulatory sites near each promoter instead', 'A-aula', A_, 'eucariotos sem óperons', 16, "lâmina 16; q-0309",
    extra='Chromatin also limits access to each promoter, so it must be opened first.', itens=['L16', 'Q0309'], lacuna=LAC_),
 sh(1791631342791, 'azul', A_, 'nucleossomos cobrem promotores', 16, "lâminas 16 e 19 (NEBLI UC03 52)", itens=['L16', 'L19']),
 sh(1791627547302, 'verde', A_, 'acetilação ativa', 18, "lâmina 18 (NEBLI UC01 BC38)", itens=['L18']),
 sh(1791631344366, 'azul', A_, 'acetilação neutraliza a lisina', 18, "lâmina 18 (NEBLI UC03 52)", itens=['L18']),
 sh(1791631345367, 'azul', A_, 'repressores recrutam HDAC', 19, "lâmina 19 (NEBLI UC03 52)", itens=['L19']),
 au('acetilacao-figura', 'Acetylating histone tails makes chromatin less compact, exposing promoters to <b>transcription factors</b>; {{c1::HDACs}} reverse it', 'A-aula', A_, 'acetilação e HDAC', 18, "lâmina 18",
    extra='HDAC = histone deacetylase; HAT = histone acetyltransferase.<br><br>' + IMG(18), itens=['L18'], lacuna=LAC_),
 sh(1792788315775, 'azul', A_, 'coativador sem ligar DNA', 20, "lâmina 20; Alberts (NEBLI UC03 46)", itens=['L20', 'BL2']),
 sh(1792240377418, 'azul', A_, 'receptor de esteroide como fator de transcrição', 20, "lâmina 20 (NEBLI UC03 46)", itens=['L20']),
 au('ferritina', 'When iron is low, the <b>IRE-binding protein</b> sits on the ferritin mRNA and blocks its {{c1::translation}}', 'V-pilar', A_, 'controle da tradução da ferritina', 21, "lâmina 21; Alberts",
    extra='IRE = iron-responsive element.<br>Iron binds the protein and makes it let go, so ferritin, which stores iron, is made when iron is high.<br><br>' + IMG(21), itens=['L21', 'BL3'], lacuna=LAC_),
]
REESCRITA_MOTIVOS = {**{c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"}}

CARDS += [
 au('lac-partes', '<div data-nebli-organizacao="true"><b>lac operon</b> parts:<br><br>- where RNA polymerase binds: {{c1::promoter}}<br>- where the repressor binds: {{c1::operator}}<br>- genes for the three lactose enzymes: {{c1::structural genes}}<br>- gene that encodes the repressor: {{c1::regulatory gene}}</div>', 'V-pilar', A_, 'partes do óperon lac', 7, 'lâmina 7; q-0109, q-0305', extra="The operator works as a switch for the structural genes.<br>Transcription runs 5' to 3' from the promoter through lacZ, lacY and lacA as one mRNA.", itens=['L7', 'Q0109', 'Q0305'], organizador=True, lacuna=LAC_, duplicacao_ok='ganho: organizador das quatro partes que a q-0109 pede; as associadas trazem operador e lacI isolados'),
 au('iniciacao', 'In <b>eukaryotes</b>, the most critical point of gene control is the {{c1::initiation}} of transcription, which is why genes carry many regulatory sites upstream', 'V-pilar', A_, 'iniciação é o ponto crítico', 16, 'lâmina 16; q-0309', extra='Chromatin limits access to the promoter and eukaryotic genes are not grouped in operons, so control concentrates on starting transcription.', itens=['L16', 'Q0309'], lacuna=LAC_),
]
CORRECOES = {"regulado": ["A gene such as <b>β-globin</b>, switched on <u>only in red blood cell precursors</u>, is a {{c1::regulated}} gene", "Housekeeping genes are on in every cell for basic functions.<br>Regulated genes can also be limited to a few tissues, or to one cell and its clone, as antibody genes in a B cell.<br><br>"], "lac-figura": ["Without lactose the <b>active repressor</b> sits on the operator and no mRNA is made; with allolactose it becomes {{c1::inactive}} and RNA polymerase reads lacZ, lacY and lacA", "One polycistronic mRNA carries all three genes, so the three enzymes are made together.<br><br><img src=\"bm24-s10.png\" style=\"width:100%;max-width:700px;height:auto\">"], "glicose-lactose": ["With <b>glucose and lactose</b> together, the lac repressor is released and lac transcription is {{c1::low}}", "Glucose keeps cyclic AMP (cAMP) low, so CAP (catabolite activator protein) cannot help RNA polymerase.<br>The cell uses glucose first and lactose only when glucose runs out.<br><br>"], "principios-proc": ["In <b>bacteria</b>, most genes are kept off by <u>inhibitor proteins</u> until a small molecule called an {{c1::inducer}} releases them", "The inducer signals a change in the environment, so bacteria adapt fast.<br>Genes that work together share regulation, often in one operon.<br><br>"], "acetilacao-figura": ["<b>Acetylating</b> histone tails makes chromatin <u>less compact</u> and exposes promoters. The enzymes that remove the acetyl groups are {{c1::HDACs}}", "HDAC = histone deacetylase; HAT = histone acetyltransferase.<br><br><img src=\"bm24-s18.png\" style=\"width:100%;max-width:700px;height:auto\">"], "ferritina": ["When iron is low, the <b>IRE-binding protein</b> sits on the ferritin mRNA and blocks its {{c1::translation}}", "IRE = iron-responsive element.<br>Iron binds the protein and makes it let go, so ferritin, which stores iron, is made when iron is high.<br><br><img src=\"bm24-s21.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c["key"] in CORRECOES:
        _c["text"], _c["extra"] = CORRECOES[_c["key"]]
        _c["cores"] = {}

# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05): auditoria de completude independente
RPE_ = "revisão pós-entrega: " + LAC_
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
CARDS += [
 sh(1791664585971, 'azul', A_, 'glicose alta sem lactose: nada', 14, "revisão pós-entrega: q-0305 e q-0109, situação só glicose (NEBLI UC03 29, AnKing 1467772044746)", itens=['Q0109', 'Q0305']),
 sh(1791664585345, 'azul', A_, 'expressão basal deixa entrar a primeira lactose', 9, "revisão pós-entrega: lâmina 9; q-0305 (NEBLI UC03 29)", itens=['L9', 'Q0305']),
 sh(1791664588070, 'azul', A_, 'CAP recruta a RNA polimerase ao promotor fraco', 14, "revisão pós-entrega: Alberts cap. 7; q-0305 (NEBLI UC03 29)", itens=['BL1', 'Q0109']),
 au('rpe-diauxia', 'In a medium with <b>glucose and lactose</b>, E. coli uses the glucose first and switches on the lac operon only after it runs out, a two-phase growth called {{c1::diauxic}} growth', 'A-aula', A_, 'crescimento diáuxico', 14, "q-0305 (explicação); lâminas 14 e 15",
    extra='While glucose lasts, cAMP stays low and CAP cannot help RNA polymerase.<br>When glucose runs out, cAMP rises and lac turns on after a short lag.', itens=['Q0305', 'Q0109'], lacuna=RPE_),
 au('rpe-ordem-lac', ORGD('<b>lac operon</b> in the order RNA polymerase reads it, 5\'→3\':<br><br>- after the promoter: the operator<br>- first structural gene: {{c1::lacZ}}<br>- second structural gene: {{c1::lacY}}<br>- third structural gene: {{c1::lacA}}'), 'A-aula', A_, 'ordem e sentido do óperon lac', 7, "lâmina 7; q-0305",
    extra='The operator overlaps the promoter, so a bound repressor stops the polymerase before lacZ.<br>lacI lies upstream, outside the operon, with its own promoter.', itens=['L7', 'Q0305'], organizador=True, lacuna=RPE_,
    duplicacao_ok='ganho: a q-0305 pede a ordem e o sentido; os cards de lacZ, lacY e lacA cobram o produto de cada gene'),
 au('rpe-lac-trp', ORGD('<b>Lac × trp</b>, what the small molecule does to its repressor:<br><br>- allolactose on the lac repressor: {{c1::inactivates}}<br>- tryptophan on the trp repressor: {{c1::activates}}'), 'V-pilar', A_, 'lógica oposta lac × trp', 14, "gabarito P3 bioquímica v2 p3; q-0318; lâmina 14",
    extra='Lac is inducible: its enzymes break down lactose, so the sugar turns them on.<br>Trp is repressible: its enzymes make tryptophan, so the product turns them off.', itens=['R1', 'Q0318', 'L14', 'R2'], organizador=True, lacuna=RPE_,
    duplicacao_ok='ganho: comparação lado a lado que o gabarito da P3 cobra; os avulsos tratam lac e trp separados'),
 au('rpe-trp-baixo', 'When <b>tryptophan</b> is scarce, the trp repressor protein alone, called the {{c1::aporepressor}}, cannot bind the operator, so the synthesis enzymes are made', 'A-aula', A_, 'triptofano baixo: aporrepressor', 13, "lâminas 12 e 13",
    extra='Tryptophan is the co-repressor: only the repressor carrying it fits the operator.<br><br>' + IMG(12), itens=['L12', 'L13'], lacuna=RPE_),
 au('rpe-ferro-alto', 'When cellular <b>iron</b> rises, iron binds the IRE-binding protein, which lets go of its target mRNA, and translation of {{c1::ferritin}} increases', 'A-aula', A_, 'ferro alto: ferritina traduzida', 21, "lâmina 21; Alberts cap. 7",
    extra='Ferritin stores iron, so the cell makes more of it when iron is plentiful.<br>IRE = iron-responsive element, a hairpin near the 5\' end of the mRNA.', itens=['L21', 'BL3'], lacuna=RPE_),
 au('rpe-iptg-clone', 'Bacteria carrying a <b>human gene</b> cloned after the lac promoter and operator are switched on by adding lactose or the analog {{c1::IPTG}}', 'A-aula', A_, 'induzir gene clonado sob a região lac', 15, "P2 2008 q5 c; caderno P1 p51",
    extra='Both inactivate the lac repressor, so RNA polymerase reads the cloned gene.<br>IPTG (isopropyl thiogalactoside) is not broken down by β-galactosidase, so the inducer level stays constant.', itens=['P1', 'P3'], lacuna=RPE_),
 sh(1791664577626, 'azul', A_, 'estabilidade do mRNA como nível', 4, "revisão pós-entrega: lâmina 4; q-0309 (NEBLI UC03 29)", itens=['L4', 'Q0309']),
 au('rpe-estado-estavel', 'A protein is made and destroyed all the time, so its <b>concentration</b> is a {{c1::steady state}} that the cell can shift by changing how long the mRNA or the protein lasts', 'A-aula', A_, 'concentração em equilíbrio: síntese × degradação', 4, "lâmina 4; q-0309",
    extra='So mRNA stability and protein degradation are control levels too, not only transcription.<br>Faster degradation lowers the level even if synthesis does not change.', itens=['L4', 'Q0309'], lacuna=RPE_),
 sh(1791664577501, 'azul', A_, 'bactérias regulam na iniciação da transcrição', 15, "revisão pós-entrega: q-0309, comparação com procariotos; lâmina 15 (NEBLI UC03 29)", itens=['Q0309', 'L15']),
 au('rpe-sem-nucleo', 'Bacteria can rely almost only on <b>transcription</b> control because, lacking a {{c1::nucleus}}, their ribosomes translate the mRNA while it is still being made', 'A-aula', A_, 'procariotos regulam na transcrição: sem núcleo', 15, "q-0309; lâminas 15 e 17",
    extra='Eukaryotes gain extra control points, such as processing and export, because the nuclear envelope separates the two steps.', itens=['Q0309', 'L15', 'L17'], lacuna=RPE_),
 sh(1792240377169, 'azul', A_, 'hormônio ligado ao receptor: dímero', 20, "revisão pós-entrega: lâmina 20, receptor nuclear com ligante (NEBLI UC03 Bioquímica 10, AnKing 1461867864150)", itens=['L20']),
 au('rpe-receptor-coativador', 'Once a <b>steroid hormone</b> binds its nuclear receptor, the receptor sits on DNA and recruits {{c1::coactivators}}, which switch the target gene on', 'A-aula', A_, 'receptor com ligante recruta coativadores', 20, "lâmina 20; Alberts cap. 7",
    extra='Without the hormone the receptor stays inactive, so the gene responds only while the hormone is present.<br>Coactivators do not bind DNA themselves but loosen chromatin and help assemble the machinery.', itens=['L20', 'BL2'], lacuna=RPE_),
 sh(1792786395783, 'rosa', A_, 'atenuação do trp (um card, pelo gabarito q-0318)', 13, "revisão pós-entrega: gabarito q-0318 (atenuação como segundo nível do trp; não está nas lâminas) (NEBLI UC03 54)", itens=['Q0318']),
]
REESCRITA_MOTIVOS.update({c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado" and c["key"] not in REESCRITA_MOTIVOS})

finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "como a célula controla quando e onde cada gene é expresso", "centrais": [["princípio","temporal-espacial","niveis","iniciacao"],["óperons","lac-partes"],["tradução","ferritina"],["revisão pós-entrega","rpe-lac-trp"]], "exemplos": [], "outras_aulas": ["DNA recombinante (P2 2008 q5 a, b, d)", "22 Transcrição (Exercícios 7 q5)"]}
FORMATACAO_FINAL_14 = {"rpe-trp-baixo": ["When <b>tryptophan</b> is scarce, the trp repressor protein alone, called the {{c1::aporepressor}}, cannot bind the operator, so the synthesis enzymes are made", "Tryptophan is the co-repressor: only the repressor carrying it fits the operator.<br><br>"], "rpe-diauxia": ["In a medium with <b>glucose and lactose</b>, E. coli uses the glucose first and switches on the lac operon only after it runs out, a two-phase growth called {{c1::diauxic}} growth", "While glucose lasts, cyclic AMP stays low and the catabolite activator protein (CAP) cannot help RNA polymerase.<br>When glucose runs out, cyclic AMP rises and lac turns on after a short lag.<br><br>"], "rpe-lac-trp": ["<div data-nebli-organizacao=\"true\"><b>Lac × trp</b>, role of the small molecule:<br><br>- allolactose on the lac repressor: {{c1::inducer}}<br>- tryptophan on the trp repressor: {{c1::co-repressor}}</div>", "Allolactose inactivates the lac repressor, so the enzymes that break down lactose are made.<br>Tryptophan activates the trp repressor, so the enzymes that make tryptophan are shut off.<br><br>"]}
for _c in CARDS:  # formatação final independente (14/11) prevalece
    if _c["key"] in FORMATACAO_FINAL_14:
        _c["text"], _c["extra"] = FORMATACAO_FINAL_14[_c["key"]]

for _c in CARDS:  # figura retirada pela formatação final: itens visuais ficam com o card trp-alto (figura da lâmina 12)
    if _c['key'] == 'rpe-trp-baixo': _c['itens'] = [x for x in _c.get('itens', []) if x not in ('L12', 'L13')] or ['Q0318']

CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
