# Especificação — 82 Angiogênese e metástases (UC03 P4, Patologia; 43 lâminas + transcrição de 87 páginas).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, _call


def _sem_destaque_na_lacuna(nid):
    """Gate de forma (MODELOS-AUTORAL C1): tira negrito, itálico e sublinhado de dentro das lacunas."""
    v = _call("notesInfo", notes=[nid])[0]["fields"]["Text"]["value"]
    def limpa(m):
        return "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|em|strong)>", "", m.group(2)) + "}}"
    return _re.sub(r"\{\{c(\d+)::(.*?)\}\}", limpa, v, flags=_re.S)


PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = ("Seções do tema percorridas e decididas card a card em busca/varredura-anking.json (49 notas: 7 entram, 42 fora com motivo): "
                 "FirstAid Hallmarks_of_cancer *Sustained_Angiogenesis, FirstAid Neoplasia 05_Metastasis, FirstAid e Pixorize *Bevacizumab "
                 "(a farmacologia do bevacizumabe fora do mecanismo fica para a aula 76).")
SECOES_DA_AULA = ["#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::04_Hallmarks_of_cancer::*Sustained_Angiogenesis",
                  "#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::01_Neoplasia_and_neoplastic_progression::05_Metastasis"]
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt82-20261120a"
SHORT = "pt82"
LESSON = "2026-uc03-patologia-82-angiogenese-metastases"
DECK = "NEBLI::UC03::P4::Patologia::82 Angiogênese e metástases"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (Partes A-G) + GUIA-4 + pipeline v20, 20/11/2026"
MEDIA = {n: f"img/{n}" for n in (
 "pt82-normal-x-tumor.png", "pt82-cd34.png", "pt82-equilibrio.png", "pt82-vegf-inicial.png",
 "pt82-leito-anormal.png", "pt82-normalizacao.png", "pt82-bevacizumabe.png", "pt82-necrose-pos.png",
 "pt82-cascata.png", "pt82-invasao-esquema.png", "pt82-homing.png", "pt82-angiostatina.png")}
BUSCA = ("Três caminhos (20/11/2026): seções de recurso do AnKing (5 seções do tema, decisão card a card em busca/varredura-anking.json); "
         "palavra-chave em AnKing e Referências Externas; cruzamento com as notas NEBLI vivas, em especial a UC02 Histologia 05, "
         "cujos cards de metástase entram associados a este deck por decisão de Davi em 20/11 (F-20261120-CLAUDE-03). ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'

B1, B2, B3, B4, B5, B6 = "B1", "B2", "B3", "B4", "B5", "B6"
L = lambda t: ("busquei no AnKing (seções Sustained_Angiogenesis, 05_Metastasis e Bevacizumab), nas Referências Externas e nas notas "
               "NEBLI vivas, com atenção à UC02 Histologia 05: " + t)

CARDS = [
 # ──────────────── B1 · por que a angiogênese é obrigatória (lâminas 2-5; transcrição p. 8-14) ────────────────
 au('limite-2mm', 'Without new vessels a neoplasm stops at about <b>2 mm</b> and its cells die by {{c1::apoptosis}}, so making vessels is not a luxury but a <u>condition to grow</u>',
    'V-pilar', B1, 'o limite físico que obriga o tumor a fazer vaso', 2, 'lâmina 2 e transcrição p. 8: o número e a razão',
    extra='<b>Em português</b><br>apoptosis = apoptose<br><br>Beyond that thickness, diffusion no longer reaches the centre of the mass',
    itens=['L2'],
    lacuna=L('o acervo tem o hallmark da angiogênese; nenhum card dá o limite que o torna obrigatório')),
 au('gargalo-nutriente', 'What really limits the 2 mm mass is the <b>nutrient</b>, not the oxygen: the neoplastic cell can shift to {{c1::anaerobic}} metabolism, but it still needs material to build organelles and nucleotides',
    'A-aula', B1, 'por que o gargalo é nutriente e não oxigênio', 2, 'transcrição p. 8: o professor corrige a leitura intuitiva',
    extra='Energy it can improvise; <b>building material</b> it cannot<br>Replicating DNA and making organelles both demand substrate',
    itens=['F3p8'],
    lacuna=L('nenhum card separa oxigênio de nutriente como limites diferentes do crescimento tumoral')),
 au('mesma-maquinaria', 'The tumor does not invent angiogenesis: it runs the <u>same programme</u> of <b>wound healing</b>, uterus and placenta, so no gene is {{c1::exclusive}} to tumor vessels',
    'V-pilar', B1, 'por que não há alvo exclusivo do vaso tumoral', 3, 'lâmina 3 e transcrição p. 10: a angiogênese como processo normal',
    extra='In healing, IL-10, TGF and <b>VEGF</b> of the late inflammatory phase build the granulation tissue<br>Every antiangiogenic drug also hits normal repair',
    itens=['L3', 'F3p10'],
    lacuna=L('o acervo tem angiogênese do reparo e do tumor em seções separadas, sem o princípio que as une')),
 au('arquitetura-do-vaso', 'A new vessel <u>follows the architecture</u> around it, and in a <b>neoplasm</b> that architecture is already lost, so the vessels grow {{c1::tangled}} and heavily anastomosed',
    'V-pilar', B1, 'por que o vaso tumoral é desorganizado', 4, 'transcrição p. 12: a arquitetura é a causa, não o vaso',
    extra='The vessel is not abnormal by nature: it <b>follows a tissue</b> that lost its order<br>Early on it is fragile, and it may mature later' + IMG('pt82-normal-x-tumor.png'),
    itens=['L4', 'F3p12'],
    lacuna=L('nenhum card do acervo explica por que o vaso tumoral é irregular; tratam a irregularidade como dado')),
 au('cd34-densidade', 'Stained for <b>CD34</b>, tumor vessels appear irregular in size and direction, some cut lengthwise and others across, and that <u>density</u> predicts how the tumor will {{c1::behave}}',
    'A-aula', B1, 'como a vascularização se vê e se usa', 5, 'transcrição p. 14: a imuno-histoquímica e o prognóstico',
    extra='CD34 marks the endothelial cell, so it draws the whole vascular network<br>Vessels appear <b>irregular</b> in size and direction' + IMG('pt82-cd34.png'),
    itens=['F3p14'],
    lacuna=L('o acervo tem CD34 como marcador hematopoético; falta o uso dele para medir vaso em tumor')),
 # ──────────────── B2 · o equilíbrio de moduladores (lâminas 6-12, 25-27; transcrição p. 16-26, 48-52) ────────────────
 au('saldo-pro-anti', 'Angiogenesis is not switched on or off but decided by a <b>balance</b>: with the antiangiogenic side ahead the vessel {{c1::matures}}, and with the pro side ahead many immature vessels are made',
    'V-pilar', B2, 'o princípio que organiza o bloco', 7, 'lâminas 7 a 9 e transcrição p. 18: o equilíbrio',
    extra='The tumor does not create the pro side: it <b>tips the balance</b><br>Excess pro gives fenestrated, permeable, anastomosed vessels' + IMG('pt82-equilibrio.png'),
    itens=['L7', 'F3p18'],
    lacuna=L('o acervo lista fatores pró e anti; nenhum card trata a angiogênese como saldo entre os dois')),
 au('moduladores-conhecidos', 'The <b>modulators</b> of angiogenesis are the <u>same mediators</u> of inflammation and repair: PDGF from platelets, TGF from the {{c1::M2}} macrophage, COX-2, endothelin and nitric oxide',
    'A-aula', B2, 'de onde vêm os moduladores', 6, 'lâmina 6 e transcrição p. 16: a lista e a origem',
    extra='Nothing here is <b>exclusive</b> to the tumor: integrins, plasminogen activators and MMP are on the list too<br>VEGF is the most important, not the only one',
    itens=['L6', 'F3p16'],
    lacuna=L('o acervo tem cada mediador na sua via; falta vê-los como um só conjunto que modula vaso')),
 au('inibidores-endogenos', ORG('<b>Endogenous inhibitors</b>, each at its own point:<br><br>'
    '<u>Kills the endothelial cell</u>: {{c1::endostatin}}<br>'
    '<u>Blocks protein synthesis</u>: {{c1::angiostatin}}<br>'
    '<u>Blocks migration and adhesion</u>: {{c2::thrombospondin}}'),
    'A-aula', B2, 'os três modos de frear a angiogênese', 26, 'transcrição p. 26: cada inibidor num ponto diferente',
    extra='<b>Em português</b><br>endostatin = endostatina<br><br>Three different ways to stop the <b>same sprout</b>, which is what makes the group worth knowing',
    itens=['F3p26', 'F3p20'],
    lacuna=L('o AnKing cita os inibidores como nomes; nenhum card separa o ponto de ação de cada um')),
 au('vegf-evento-inicial', 'The <b>VEGF</b> is the <u>first</u> angiogenic mechanism the neoplasm turns on and stays through the whole tumor cycle, which is why the drugs aim at it and not at {{c1::FGF}}',
    'V-pilar', B2, 'por que o VEGF é o alvo e não os outros', 23, 'transcrição p. 22 e p. 28: o evento inicial',
    extra='FGF and TGF come later, when the growing tumor <b>destroys</b> the neighbouring tissue and induces fibrosis<br>Hitting the first step reaches every stage' + IMG('pt82-vegf-inicial.png'),
    itens=['F3p22', 'F3p28'],
    lacuna=L('o acervo tem VEGF como fator; falta a razão temporal que o torna o alvo escolhido')),
 au('hif-hipoxia', 'Hypoxia alone induces angiogenesis: the <b>HIF-1</b> accumulates, goes to the nucleus and drives the transcription of {{c1::VEGF}}',
    'A-aula', B2, 'o elo entre crescer demais e mandar fazer vaso', 25, 'transcrição p. 50: o mecanismo da hipóxia',
    extra='The mass that outgrows its supply <b>signals for more supply</b><br>The same HIF also shifts the cell to a non-oxidative metabolism',
    itens=['F3p50'],
    lacuna=L('o AnKing tem HIF-1α na doença de von Hippel-Lindau; falta o uso dele no gatilho angiogênico comum')),
 au('gatilho-angiogenico', 'In <u>small</u> tumors the <b>antiangiogenic</b> side prevails, and the switch that raises VEGF may come from a mutation in {{c1::p53}} or in the VEGF gene itself',
    'A-aula', B2, 'quando e como a virada acontece', 26, 'transcrição p. 48: o gatilho e o que se sabe dele',
    extra='The angiogenic switch is an event <b>of progression</b>, not something present from the start<br>What exactly triggers it is still unknown',
    itens=['F3p48', 'F65rob'],
    lacuna=L('nenhum card do acervo trata o switch angiogênico nem liga p53 ao VEGF')),
 au('etapas-angiogenese', ORG('<b>Angiogenesis</b>, step by step:<br><br>'
    '<u>Widens the vessel</u>: {{c1::vasodilation}}<br>'
    '<u>Lets the sprout out</u>: {{c1::pericyte}} detachment<br>'
    '<u>Moves and multiplies</u>: {{c2::endothelial}} cells<br>'
    '<u>Closes the process</u>: {{c2::suppression}}'),
    'A-aula', B2, 'a sequência que transforma fazer vaso num processo', 6, 'apostila guia de Patologia, aula 18: as etapas nomeadas',
    extra='Nitric oxide widens and VEGF raises permeability<br>The last step is <b>suppression</b> of proliferation, which is the maturation',
    itens=['F29p69'],
    lacuna=L('o acervo não traz a sequência das etapas; sem ela a angiogênese vira um evento só')),
 au('vasos-e-sobrevida', 'In several tumors the <u>number of vessels</u> runs <b>inversely</b> with how long the person lives, which is what made vessel density worth {{c1::blocking}}',
    'A-aula', B2, 'a consequência clínica do bloco', 27, 'lâmina 27 e transcrição p. 52: a correlação inversa',
    extra='More angiogenesis means more growth, so less survival<br>It is the argument that justified the <b>antiangiogenic</b> trials',
    itens=['L27'],
    lacuna=L('nenhum card do acervo liga densidade vascular a sobrevida')),
 # ──────────────── B3 · o vaso tumoral e a normalização (lâminas 21-24, 40-43; transcrição p. 40-46) ────────────────
 au('vaso-nasce-imaturo', 'Making the vessel is only the <b>first step</b>: it is born <u>fenestrated and immature</u>, and what matures it is the recruitment of {{c1::pericytes}}',
    'V-pilar', B3, 'por que proliferar não basta', 21, 'transcrição p. 40: proliferação e depois maturação',
    extra='<b>Em português</b><br>pericytes = pericitos<br><br>PDGF-B and nitric oxide recruit them; high ANG2 holds the vessel immature' + IMG('pt82-normalizacao.png'),
    itens=['F3p40'],
    lacuna=L('o acervo trata angiogênese como proliferação; falta a maturação, que é o que define a qualidade do leito')),
 au('leito-defeituoso', 'The <b>tumor bed</b> has dilated vessels, <u>blind endings</u>, excess branching and incomplete lining, so it perfuses badly and leaves areas of {{c1::hypoxia}}',
    'V-pilar', B3, 'como é o leito que o excesso de pró produz', 22, 'transcrição p. 42 e lâmina 22: os defeitos nomeados',
    extra='Any vessel beats no vessel for the tumor<br>But the same defects make it <b>fragile</b>' + IMG('pt82-leito-anormal.png'),
    itens=['F3p42'],
    lacuna=L('o acervo diz que o vaso tumoral é anormal; nenhum card lista em que ele é anormal')),
 au('vaso-ruim-ajuda', 'The <b>incomplete endothelial lining</b> is what makes a bad vessel useful to the tumor: it is easier for a cell to leave the tissue and {{c1::enter}} the vessel',
    'V-pilar', B3, 'o elo entre os dois eixos da aula', 22, 'transcrição p. 42: o defeito que vira vantagem',
    extra='The defect that <b>starves</b> the tumor is the same that lets it spread<br>That is why angiogenesis favours metastasis',
    itens=['F3p42'],
    lacuna=L('nenhum card liga a qualidade do vaso à chance de metástase, que é a articulação da aula')),
 au('normalizacao-vascular', 'Vascular <b>normalization</b> is the maturation of the network — complete lining, homogeneous distribution, fewer anastomoses — which gives a more {{c1::adequate}} flow',
    'A-aula', B3, 'o que significa normalizar o vaso', 21, 'transcrição p. 44: a definição',
    extra='<b>Em português</b><br>normalization = normalização<br><br>For the tumor it means oxygen arriving evenly, with less hypoxia',
    itens=['F3p44'],
    lacuna=L('o acervo não tem normalização vascular; é o conceito que explica a estratégia terapêutica')),
 au('nao-destruir-o-vaso', 'The <b>antiangiogenic</b> drug aims at <u>normalizing</u> the vessel, not destroying it, because a destroyed vessel no longer <b>carries</b> the other drugs to the {{c1::tumor}}',
    'V-pilar', B3, 'por que o antiangiogênico nunca vai sozinho', 21, 'mega-resumo p. 593 e 596, e apostila de Patologia',
    extra='Used alone it can also <b>lose control</b> of the mass, so it always goes with chemotherapy',
    itens=['F25p593', 'F29p70'],
    lacuna=L('o AnKing tem os antiangiogênicos como fármacos; falta o princípio que governa o uso deles')),
 au('vaso-de-onde-vem', 'The <b>new endothelium</b> may come from the <u>neighbouring vessel</u> or from {{c1::bone marrow}} progenitors that VEGF recruits',
    'A-aula', B3, 'as duas origens do endotélio novo', 24, 'transcrição p. 46 e mega-resumo p. 595',
    extra='The VEGFR-2, a tyrosine kinase on endothelial cells and their precursors, is the <b>main receptor</b> in angiogenesis',
    itens=['F3p46', 'F25p595', 'L24'],
    lacuna=L('o acervo trata brotamento apenas; falta a vasculogênese a partir de progenitoras da medula')),
 # ──────────────── B4 · a terapia antiangiogênica (lâminas 13-20; transcrição p. 28-38) ────────────────
 au('bevacizumabe-mecanismo', 'The <b>bevacizumab</b> is an antibody against the VEGF itself: it binds the free factor so that it never reaches the {{c1::receptor}}',
    'V-prova', B4, 'o mecanismo do fármaco que a aula detalha', 18, 'transcrição p. 32: o mecanismo e os tumores',
    extra='Used in colon, lung, glioblastoma and renal tumors<br>It blocks the <b>signal</b>, not the cell' + IMG('pt82-bevacizumabe.png'),
    itens=['L14', 'F3p32'],
    lacuna=L('o AnKing tem o bevacizumabe como anticorpo antitumoral; falta o contraste de alvo que a aula constrói')),
 au('sorafenibe-alvo', 'Sorafenib and sunitinib do <u>not</u> touch the VEGF: they block the <b>VEGF receptor</b>, so the factor is there but cannot {{c1::bind}}',
    'A-aula', B4, 'o outro ponto da mesma via', 18, 'transcrição p. 36: o contraste com o bevacizumabe',
    extra='Same pathway, <b>different side</b> of the interaction<br>One takes the key away, the other closes the lock',
    itens=['F3p36'],
    lacuna=L('o acervo tem os inibidores de tirosina-cinase por classe; falta o contraste ligante × receptor desta aula')),
 au('necrose-pos-tratamento', 'Under <b>bevacizumab</b> the mass keeps growing but without new vessels, so what appears on imaging is tumor {{c1::necrosis}}, a cavitated lesion in the centre',
    'A-aula', B4, 'como se enxerga que o mecanismo funcionou', 19, 'transcrição p. 34: o achado de imagem',
    extra='<b>Em português</b><br>necrosis = necrose<br><br>The tumor outgrows a supply it can no longer build' + IMG('pt82-necrose-pos.png'),
    itens=['F3p34'],
    lacuna=L('nenhum card liga o bloqueio da angiogênese ao achado de imagem que o confirma')),
 au('alvo-ainda-sem-droga', 'Making the cell produce its own <u>endogenous inhibitors</u>, such as <b>angiostatin</b>, would be another target, but there is still no {{c1::drug}} good enough for it',
    'A-aula', B4, 'como o mecanismo gera hipótese terapêutica', 20, 'transcrição p. 38: a elucubração do professor',
    extra='Knowing the mechanism is what <b>opens</b> the target<br>No area ties molecular mechanism to therapy as tightly as oncology',
    itens=['F3p38'],
    lacuna=L('o acervo só tem fármacos existentes; falta o raciocínio que liga mecanismo a alvo possível')),
 # ──────────────── B5 · invasão local (lâminas 28-35; transcrição p. 54-72) ────────────────
 au('porque-invadir', 'What pushes a <b>growing tumor</b> outward is <u>running out of space</u>: it compresses the tissue and, to keep growing, has to {{c1::invade}}',
    'V-pilar', B5, 'o motivo da invasão', 28, 'transcrição p. 54: a falta de espaço como motor',
    extra='The same logic returns later for metastasis, when the <b>connective tissue</b> also runs out',
    itens=['F3p54'],
    lacuna=L('o acervo tem invasão como critério de malignidade; falta o porquê, que é a pressão por espaço')),
 au('ressecabilidade', 'A neoplasm that has <u>not invaded</u> is <b>cured</b> by excision alone, which is why invasion is what decides {{c1::resectability}}',
    'V-prova', B5, 'a importância clínica da invasão', 28, 'lâmina 28 e transcrição p. 54: a consequência prática',
    extra='<b>Em português</b><br>resectability = ressecabilidade<br><br>Invasion is also a <b>criterion of malignancy</b> in itself',
    itens=['L28'],
    lacuna=L('o acervo tem a invasão como achado histológico; falta a consequência cirúrgica que a aula destaca')),
 au('invasao-x-metastase', 'Invading the local tissue is <u>already</u> malignant; what defines metastasis is being an <b>implant</b> that is {{c1::discontinuous}} with the primary',
    'V-prova', B5, 'o que separa os dois conceitos', 29, 'transcrição p. 56: a distinção que a prova cobra',
    extra='From the invaded tissue the cell may enter a vessel and spread<br>The mechanism is the same; what changes is <b>the distance</b>',
    itens=['F3p56'],
    lacuna=L('o acervo usa os dois termos; nenhum card os separa pelo critério da continuidade')),
 au('duas-mutacoes-invadir', 'To invade, a clone needs <b>two changes</b>: one that <u>lowers the adhesion molecule</u> and another that raises the {{c1::metalloproteinase}} to break the basement membrane',
    'V-prova', B5, 'o que uma célula precisa para invadir', 33, 'transcrição p. 63: a resposta direta da prova',
    extra='<b>Em português</b><br>metalloproteinase = metaloproteinase<br><br>In normal epithelium the basement membrane has <b>no gaps</b>: the cell has to make one',
    itens=['F3p63'],
    lacuna=L('o acervo tem E-caderina e MMP separadas; a prova cobra as duas como o par que dá a capacidade')),
 au('caderina-e-polaridade', 'Losing <b>E-cadherin</b> gives invasion but also costs differentiation, because the junction is what keeps apical and basolateral membranes {{c1::separate}}',
    'V-pilar', B5, 'por que invadir e desdiferenciar andam juntos', 33, 'transcrição p. 67: o mecanismo que liga os dois efeitos',
    extra='Without the junction there is no <b>polarity</b>, and without polarity no differentiated function<br>That is why loss of E-cadherin tracks with reduced survival',
    itens=['L33', 'F3p67'],
    lacuna=L('o acervo tem a perda de E-caderina como passo da invasão; falta a explicação da perda de diferenciação junto')),
 au('proteases-prognostico', 'Tumor cells secrete proteases and induce <u>stromal cells</u> to make more <b>MMP-2</b> and cathepsin (the lysosomal protease), and how much protease there is tracks with how far it {{c1::invades}}',
    'A-aula', B5, 'as enzimas e o que elas predizem', 34, 'lâmina 34 e transcrição p. 69: as enzimas nomeadas',
    extra='MMP-2 is collagenase IV, which attacks the <b>type IV collagen</b> of the basement membrane<br>Measuring it raised the idea of anti-metalloproteinase drugs',
    itens=['L34'],
    lacuna=L('o AnKing tem as MMP na remodelação; falta a correlação com prognóstico que a aula cobra')),
 au('migracao-destrutiva', '<b>Migration</b> uses the <u>same</u> stop-and-go of the inflammatory cell on adhesion molecules, but the neoplastic cell also {{c1::destroys}} the matrix to open its own way',
    'A-aula', B5, 'o que a migração tumoral tem de diferente', 35, 'transcrição p. 65: a comparação com o leucócito',
    extra='The novelty is not the movement: it is the <b>demolition</b> that goes with it<br>It needs the space as much as the path',
    itens=['L35', 'F3p65'],
    lacuna=L('o acervo tem a diapedese do leucócito; falta o contraste com a migração tumoral')),
 au('etapas-invasao', ORG('<b>Invasion</b>, step by step:<br><br>'
    '<u>From each other</u>: {{c1::detachment}}<br>'
    '<u>To the matrix</u>: {{c1::attachment}}<br>'
    '<u>Through the matrix</u>: {{c2::degradation}}<br>'
    '<u>Across it</u>: {{c2::migration}}'),
    'V-pilar', B5, 'a espinha do bloco da invasão', 32, 'lâmina 32: as quatro etapas da aula',
    extra='Each step has its molecule: E-cadherin, metalloproteinase, laminin and fibronectin, integrin<br>The Robbins splits the cascade the <b>same way</b>' + IMG('pt82-invasao-esquema.png'),
    itens=['L32', 'F65rob2'],
    lacuna=L('o acervo tem as etapas espalhadas; o organizador da aula é o que as torna recuperáveis')),
 # ──────────────── B6 · a cascata metastática (lâminas 29, 36-43; transcrição p. 72-87) ────────────────
 au('metastase-ineficiente', 'Thousands of tumor cells reach the circulation <u>every day</u> and only a few form metastases: the <b>bottleneck</b> is not leaving the tumor but {{c1::settling}} elsewhere',
    'V-pilar', B6, 'a ineficiência da metástase', 36, 'lâmina 36: o dado dos estudos animais',
    extra='What makes the difference is the <b>heterogeneity</b> of the cells that leave<br>Most die before reaching anywhere',
    itens=['L36'],
    lacuna=L('o acervo trata metástase como etapa; nenhum card diz que ela é rara por célula que sai')),
 au('conjunto-de-celulas', 'A <b>single cell</b> does not found a metastasis: the tumor sends a <u>group</u> with different jobs — vessel, replication, matrix, immune escape — so the colony can {{c1::protect itself}}',
    'A-aula', B6, 'por que a metástase depende de heterogeneidade', 36, 'transcrição p. 77: o raciocínio do professor',
    extra='It is the <b>subclone diversity</b> of the primary that travels<br>That is also why a metastasis can respond differently to the drug',
    itens=['F3p77'],
    lacuna=L('nenhum card explica por que o êmbolo tumoral precisa ser heterogêneo')),
 au('vias-de-disseminacao', ORG('<b>Metastasis</b> spreads by:<br><br>'
    '<u>Carcinoma</u>: {{c1::lymphatic}}<br>'
    '<u>Sarcoma</u>: {{c1::hematogenous}}<br>'
    '<u>Pleura or peritoneum</u>: {{c2::direct}} seeding'),
    'V-pilar', B6, 'as três vias que a prova cobra', 29, 'lâmina 29 e transcrição p. 87: as três vias com o exemplo da cavidade',
    extra='Agressiveness, growth speed and size predict <b>whether</b> it spreads<br>The peritoneal cavity is the most commonly seeded',
    itens=['L29', 'F3p87'],
    lacuna=L('o acervo tem as vias em cards separados; falta o quadro com as três e o que cada uma caracteriza')),
 au('sitios-preferenciais', 'Melanoma goes to the <u>lung</u>, colon to the liver and prostate to the <b>bone</b>, and only the colon is explained by {{c1::anatomy}}, through the portal drainage',
    'V-pilar', B6, 'o que torna o organotropismo uma pergunta', 39, 'transcrição p. 79: a pergunta que abre o homing',
    extra='There is no venous drainage from prostate to bone<br>So the <b>route</b> cannot be the whole answer',
    itens=['F3p79'],
    lacuna=L('o acervo decora os sítios preferenciais; nenhum card mostra que eles exigem explicação molecular')),
 au('homing-territorio', 'The <b>homing</b> answers it: each vascular {{c1::territory}} expresses its own adhesion molecules, and the tumor cell stops where its integrins find a match',
    'V-pilar', B6, 'o mecanismo que substitui a anatomia', 39, 'transcrição p. 83: o conceito de homing',
    extra='<b>Em português</b><br>homing = endereçamento<br><br>In the circulation the cells clump with <b>platelets</b>, which hides them from the immune system' + IMG('pt82-homing.png'),
    itens=['F3p83'],
    lacuna=L('o AnKing tem o seed and soil; falta o mecanismo das moléculas de adesão por território')),
 au('quimiocina-cxcr4', 'Tumor cells that express the chemokine receptors <b>CCR7 and CXCR4</b> metastasize to organs that make the matching chemokine, and blocking CXCR4 reduces breast cancer spread to {{c1::lung}} and lymph nodes',
    'A-aula', B6, 'o exemplo molecular do homing', 39, 'transcrição p. 85: o receptor e a consequência terapêutica',
    extra='The receptor is on the <b>tumor cell</b> and the chemokine in the target organ<br>Knowing the pair turns organotropism into a target',
    itens=['F3p85'],
    lacuna=L('nenhum card do acervo traz CCR7 e CXCR4 como explicação do sítio da metástase')),
 au('organotropismo-tres', ORG('<b>Organotropism</b> depends on:<br><br>'
    '<u>Endothelium of the organ</u>: {{c1::adhesion}} molecules<br>'
    '<u>Signal from the organ</u>: {{c1::chemoattractants}}<br>'
    '<u>Organ that refuses</u>: {{c2::protease}} inhibitors'),
    'A-aula', B6, 'os três mecanismos do organotropismo', 39, 'mega-resumo p. 597: a organização em três',
    extra='The third is the one usually forgotten: some tissues are <b>non-permissive</b><br>It explains why not every organ receives metastasis',
    itens=['F25p597'],
    lacuna=L('o acervo dá exemplos de organotropismo; falta a classificação dos mecanismos')),
 au('anoikis', 'In the <b>circulation</b> the tumor cell faces shear stress, immune defence and the apoptosis triggered by <u>losing matrix contact</u>, called {{c1::anoikis}}',
    'A-aula', B6, 'o que mata a célula na circulação', 38, 'mega-resumo p. 598: os três riscos',
    extra='<b>Em português</b><br>anoikis = anoikis, morte por desancoragem<br><br>Clumping with platelets is what the cell does to survive all three',
    itens=['F25p598b'],
    lacuna=L('o acervo tem anoikis como conceito de biologia celular; falta o papel dela no gargalo da metástase')),
 au('angiostatina-metastase', 'In animals, <b>angiostatin</b> given after the primary tumor is removed reduces metastases, which shows that the abnormal vessel of angiogenesis is what {{c1::facilitates}} the spread',
    'A-aula', B6, 'a evidência que liga os dois eixos da aula', 40, 'transcrição p. 81: o experimento',
    extra='A tumor with little metastatic capacity gains it when it gains <b>vessels</b><br>It closes the loop between the two halves of the lecture' + IMG('pt82-angiostatina.png'),
    itens=['F3p81'],
    lacuna=L('nenhum card liga tratamento antiangiogênico à redução de metástase')),
 au('assinatura-metastatica', 'The <b>metastatic signature</b> is the hypothesis that the predisposition to spread is already in <u>most cells</u> of the primary, and {{c1::early}}, rather than in a rare late subclone',
    'V-prova', B6, 'a hipótese que a cruzada e a prova cobram', 38, 'mega-resumo p. 599 e cruzadas da aula',
    extra='It may involve the <b>microenvironment</b> too: stroma, immune infiltrate and angiogenesis<br>It is why a molecular profile can predict spread before it happens',
    itens=['F25p599', 'CR1', 'CR0'],
    lacuna=L('o acervo não tem assinatura metastática, que a cruzada cobra pelo nome')),
 au('supressor-de-metastase', 'A <b>metastasis suppressor</b> gene is one whose loss promotes metastasis <u>without</u> affecting the {{c1::primary}} tumor, and such genes are rare',
    'A-aula', B6, 'o que define um supressor de metástase', 38, 'mega-resumo p. 599: a definição exata',
    extra='Unlike p53 and RB, no small set of genes governs metastasis<br>That is why the <b>profile</b>, not one gene, is what gets measured',
    itens=['F25p599'],
    lacuna=L('o acervo tem supressores de tumor; falta a definição específica do supressor de metástase')),
 au('perfil-invasao-prova', 'Asked for three elements that make invasion and metastasis possible, the expected answer pairs each molecule with its <u>direction</u>: VEGF and VEGFR <b>raised</b>, metalloproteinases raised, E-cadherin {{c1::lowered}}',
    'V-prova', B6, 'o formato exato da cobrança de prova', 38, 'prova P4 2024 Q1.4, com o gabarito comentado',
    extra='The exam wants <b>molecule, direction and effect</b>, not a list of names<br>Angiogenesis and invasion are also two of the hallmarks it asks to fill in',
    itens=['P59q14', 'P56q41'],
    lacuna=L('o acervo tem as moléculas; falta o formato de resposta que a prova cobra')),
 au('transicao-emt', 'A carcinoma cell that lowers <b>E-cadherin</b> and takes on markers of another lineage, gaining motility and resistance to death, went through the {{c1::epithelial-mesenchymal}} transition',
    'A-aula', B5, 'o nome do programa que reúne perda de adesão e ganho de migração', 33, 'Robbins, capítulo de Neoplasia: a transição epitélio-mesenquimal',
    extra='<b>Em português</b><br>transição epitélio-mesenquimal<br><br>It gathers in one programme what the lecture presents as <b>separate</b> steps',
    itens=['F65rob3'],
    lacuna=L('o acervo tem a EMT no desenvolvimento embrionário; falta a versão tumoral que o livro descreve')),
 au('excecoes-metastase', 'Benign neoplasms never metastasize, and among the malignant the exceptions that essentially do not are the <b>gliomas</b> and the {{c1::basal cell}} carcinomas of the skin',
    'A-aula', B6, 'as duas exceções que a prova usa', 29, 'apostila guia de Patologia, aula 18, cap. 4',
    extra='Metastasis is <b>proof</b> of malignancy, but its absence proves nothing<br>Both exceptions are locally destructive instead',
    itens=['F29p70'],
    lacuna=L('o acervo tem a regra; faltam as duas exceções nomeadas')),
 # ──────────────── AnKing e cópias NEBLI vivas (UC02 Histologia 05 entra associada; F-20261120-CLAUDE-03) ────────────────
 sh(1794420137031, 'azul', B6, 'a primeira disseminação linfática é para o linfonodo de drenagem regional', 29,
    'cópia NEBLI viva da UC02 Histologia 05: a primeira estação da via linfática', itens=['L29']),
 sh(1794420138029, 'azul', B6, 'a cavidade mais comumente semeada por tumor é a peritoneal', 29,
    'cópia NEBLI viva da UC03 Patologia 75: a via direta para cavidades', itens=['F3p87']),
 sh(1795221305899, 'azul', B4, 'o bevacizumabe é o anticorpo antitumoral que mira o VEGF', 18,
    'cópia NEBLI viva da UC19 Farmacologia 06: o alvo que a aula detalha', itens=['F3p32']),
 ak('ak-bevacizumabe-risco', 1509302061375, 'A-aula', B4, 'o bevacizumabe aumenta o risco de sangramento e de eventos trombóticos', 18,
    'AnKing HY da seção do tema: a consequência de mexer no vaso, que a aula explica pelo endotélio', itens=['F3p32']),
 sh(1794420129778, 'azul', B1, 'o tumor produz FGF e VEGF, necessários à sua sobrevivência e crescimento', 2,
    'cópia NEBLI viva da UC02 Histologia 05: é o princípio que abre a aula', itens=['L2']),
 sh(1795138023464, 'azul', B2, 'o VEGF é o principal fator liberado para induzir vaso, ajudado por FGF e PDGF', 23,
    'cópia NEBLI viva da UC02 Histologia 05: nomeia o fator central do bloco', itens=['F3p22']),
 sh(1795115396796, 'azul', B3, 'o VEGF do tumor move a angiogênese, e esses vasos alimentam a massa e deixam a célula entrar no sangue', 22,
    'cópia NEBLI viva da UC02 Histologia 05: é exatamente o elo entre os dois eixos da aula', itens=['F3p42']),
 sh(1794420118303, 'azul', B5, 'diferenciação, crescimento, invasão e metástase separam benigno de maligno', 28,
    'cópia NEBLI viva da UC02 Histologia 05: põe a invasão no quadro dos critérios', itens=['L28']),
 sh(1794420119603, 'azul', B5, 'no benigno não há invasão da membrana basal; no maligno há', 28,
    'cópia NEBLI viva da UC02 Histologia 05: o critério histológico da invasão', itens=['L28']),
 sh(1794420125127, 'azul', B5, 'a displasia grave e o carcinoma in situ não atravessam a membrana basal íntegra', 28,
    'cópia NEBLI viva da UC02 Histologia 05: o limite que define in situ', itens=['L28']),
 sh(1794420133328, 'azul', B5, 'fora a metástase, o sinal mais confiável de malignidade é a invasão local sem plano de clivagem', 28,
    'cópia NEBLI viva da UC02 Histologia 05: a invasão como critério', itens=['L28']),
 sh(1794420133581, 'azul', B5, 'no carcinoma invasor o contato célula-célula se perde pela inativação da E-caderina', 33,
    'cópia NEBLI viva da UC02 Histologia 05: a molécula da primeira etapa', itens=['L33']),
 sh(1795138022717, 'azul', B5, 'perdida a junção aderente, a beta-catenina vai ao núcleo e liga genes de migração', 33,
    'cópia NEBLI viva da UC02 Histologia 05: liga a perda de adesão ao programa de migração', itens=['F3p67']),
 sh(1794420134078, 'azul', B5, 'o carcinoma invasor atravessa a membrana basal usando metaloproteinases', 34,
    'cópia NEBLI viva da UC02 Histologia 05: a enzima da segunda etapa', itens=['L34']),
 sh(1795138021644, 'azul', B5, 'em muitos carcinomas as metaloproteinases que abrem caminho vêm dos fibroblastos do estroma', 34,
    'cópia NEBLI viva da UC02 Histologia 05: confirma que o estroma é induzido a secretar', itens=['L34']),
 sh(1794420133831, 'azul', B5, 'a laminina é a glicoproteína da membrana basal que a célula liga por integrinas', 35,
    'cópia NEBLI viva da UC02 Histologia 05: a molécula da terceira etapa', itens=['L35']),
 sh(1794420134329, 'azul', B5, 'passada a membrana basal, a célula se espalha ligando-se à fibronectina', 35,
    'cópia NEBLI viva da UC02 Histologia 05: a ligação da migração pela matriz', itens=['L35']),
 sh(1794896552986, 'azul', B5, 'a integrina do hemidesmossomo liga fibronectina, laminina ou colágeno da membrana basal', 35,
    'cópia NEBLI viva da UC02 Histologia 05: o receptor que a célula usa para andar', itens=['L35']),
 sh(1795108631531, 'azul', B5, 'o fibroblasto segura a matriz por integrinas, que ligam fibronectina fora e actina dentro', 35,
    'cópia NEBLI viva da UC02 Histologia 05: mostra a integrina ligando fora e dentro', itens=['L35']),
 sh(1795138020634, 'azul', B5, 'a célula reconhece em que tecido está pelos sinais das integrinas ocupadas', 35,
    'cópia NEBLI viva da UC02 Histologia 05: por que soltar da matriz é informação, não só mecânica', itens=['F25p598']),
 sh(1795115396793, 'azul', B5, 'invasão local do carcinoma: perda da E-caderina, proteólise da membrana basal e ligação aos sítios expostos', 32,
    'cópia NEBLI viva da UC02 Histologia 05: a mesma sequência da lâmina 32', itens=['L32']),
 sh(1795138018493, 'azul', B5, 'o carcinoma vira invasor quando perde o arranjo e cruza a membrana basal para o conjuntivo', 32,
    'cópia NEBLI viva da UC02 Histologia 05: o momento exato da invasão', itens=['F3p63']),
 sh(1795138018244, 'azul', B5, 'o carcinoma precisa cruzar a membrana basal e entrar num vaso, enquanto a leucemia já nasce sistêmica', 29,
    'cópia NEBLI viva da UC02 Histologia 05: o contraste que mostra o que a barreira significa', itens=['F3p56']),
 sh(1794420135880, 'azul', B6, 'célula que viaja por vaso ou cavidade e cresce como implante separado forma metástase, prova de malignidade', 29,
    'cópia NEBLI viva da UC02 Histologia 05: a definição por descontinuidade', itens=['F3p56']),
 sh(1795138017993, 'azul', B6, 'metástase vem do grego meta, além, e stasis, assentar: células que se assentam longe do tumor primário', 29,
    'cópia NEBLI viva da UC02 Histologia 05: a etimologia que fixa o conceito', itens=['F3p56']),
 sh(1794420134577, 'azul', B6, 'na intravasação a célula entra por vaso linfático ou sanguíneo', 29,
    'cópia NEBLI viva da UC02 Histologia 05: as duas portas de entrada', itens=['L29']),
 sh(1794420136631, 'azul', B6, 'disseminação linfática é típica de carcinoma e hematogênica de sarcoma', 29,
    'cópia NEBLI viva da UC02 Histologia 05: a regra das vias', itens=['L29']),
 sh(1795138020069, 'azul', B6, 'a cascata em ordem: crescer, invadir o conjuntivo, intravasar, sobreviver na circulação, extravasar e colonizar', 38,
    'cópia NEBLI viva da UC02 Histologia 05: a cascata inteira em ordem', itens=['L36']),
 sh(1795115396795, 'azul', B6, 'só há depósito metastático depois de sair do vaso, extravasação, e crescer no novo tecido, colonização', 38,
    'cópia NEBLI viva da UC02 Histologia 05: os dois últimos passos', itens=['L36']),
 sh(1794547838231, 'azul', B6, 'a célula que perde contato com a matriz morre por anoikis', 38,
    'cópia NEBLI viva da UC02 Histologia 05: nomeia o risco da circulação', itens=['F25p598b']),
 sh(1795115396794, 'azul', B6, 'o revestimento de plaquetas protege a célula circulante das células NK', 38,
    'cópia NEBLI viva da UC02 Histologia 05: o mecanismo de sobrevivência no sangue', itens=['F3p83']),
 sh(1795138024218, 'azul', B6, 'células tumorais que viajam em grupos cobertos de plaquetas metastatizam mais', 38,
    'cópia NEBLI viva da UC02 Histologia 05: o agregado como vantagem', itens=['F3p77']),
 sh(1794420138528, 'azul', B6, 'na teoria da semente e do solo, a semente é o êmbolo tumoral', 39,
    'cópia NEBLI viva da UC02 Histologia 05: a metade semente do modelo', itens=['F3p83']),
 sh(1794420138778, 'azul', B6, 'no modelo semente e solo a metástase só cresce onde o microambiente local sustenta a célula', 39,
    'cópia NEBLI viva da UC02 Histologia 05: a metade solo, que é o organotropismo', itens=['F3p83']),
 sh(1795138024465, 'azul', B6, 'no nicho pré-metastático, sinais do tumor primário recrutam células mieloides da medula que remodelam o tecido-alvo', 39,
    'cópia NEBLI viva da UC02 Histologia 05: mostra que o solo é preparado antes', itens=['F25p597']),
 sh(1794420128731, 'azul', B6, 'como os subclones diferem, a metástase pode ter mutações ausentes no primário, e a droga-alvo funciona só em parte', 38,
    'cópia NEBLI viva da UC02 Histologia 05: a consequência terapêutica da heterogeneidade', itens=['F3p77']),
]

for _nid in (1794420129778, 1795138023464, 1795115396796, 1794420118303, 1794420119603, 1794420125127,
             1794420133328, 1794420133581, 1795138022717, 1794420134078, 1795138021644, 1794420133831,
             1794420134329, 1794896552986, 1795108631531, 1795138020634, 1795115396793, 1795138018493,
             1795138018244, 1794420135880, 1795138017993, 1794420134577, 1794420136631, 1795138020069,
             1795115396795, 1794547838231, 1795115396794, 1795138024218, 1794420138528, 1794420138778,
             1795138024465, 1794420128731, 1794420137031, 1794420138029, 1795221305899):
    for _campo in ("Text", "Extra"):
        REESCRITA_MOTIVOS.setdefault(f"sh-{_nid}", {})[_campo] = (
            "diferença herdada da cópia NEBLI já instalada na UC02 Histologia 05 (ou na UC03 75 e UC19 06); "
            "esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags, preservando ID, histórico e marcas, "
            "conforme a regra de Davi de 20/11 de que o que é de metástase mora neste deck e é puxado para cá")

finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = {"objetivo": "entender como o tumor resolve nutrir-se, pela angiogênese, e sair do lugar, pela invasão e metástase",
          "centrais": [["núcleo da aula: a angiogênese obrigatória e a cascata da invasão à metástase",
                        "limite-2mm", "mesma-maquinaria", "arquitetura-do-vaso", "saldo-pro-anti", "inibidores-endogenos",
                        "vegf-evento-inicial", "vaso-nasce-imaturo", "leito-defeituoso", "vaso-ruim-ajuda",
                        "nao-destruir-o-vaso", "porque-invadir", "ressecabilidade", "invasao-x-metastase",
                        "duas-mutacoes-invadir", "caderina-e-polaridade", "etapas-invasao", "metastase-ineficiente",
                        "vias-de-disseminacao", "sitios-preferenciais", "homing-territorio", "assinatura-metastatica", "perfil-invasao-prova", "bevacizumabe-mecanismo", "vias-de-disseminacao"]],
          "exemplos": ["L14", "F3p34"],
          "outras_aulas": ["imunologia dos tumores (81)", "terapia pelo perfil molecular (76)", "carcinogênese sequencial (79)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
