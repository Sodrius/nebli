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
 "pt82-normal-x-tumor.png", "pt82-cd34.png", "pt82-balanca-inclinada.png", "pt82-vegf-ciclo.png",
 "pt82-leito-anormal.png", "pt82-pericitos.png", "pt82-neutralizacao-vegf.png", "pt82-necrose-cavitacao.png",
 "pt82-cascata.png", "pt82-dose-normaliza.png", "pt82-sitios.png", "pt82-angiostatina.png")}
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
 # ──────────────── B1 · por que a angiogênese é obrigatória (lâminas 2-5, 11; transcrição p. 8-14, 24) ────────────────
 au('limite-2mm', 'Without new vessels a neoplasm stops at about <b>2 mm</b>: diffusion no longer feeds its centre, and the <u>slowly starved</u> cells die by {{c1::apoptosis}}',
    'V-pilar', B1, 'o limite físico que obriga o tumor a fazer vaso', 2, 'lâmina 2 e transcrição p. 8: o número e a razão',
    extra='<b>Em português</b><br>apoptosis = apoptose<br><br>Chronic nutrient loss, not acute ischemia<br>Making vessels is a <b>condition</b> to grow',
    itens=['L2'],
    lacuna=L('o acervo tem o hallmark da angiogênese; nenhum card dá o limite que o torna obrigatório')),
 au('gargalo-nutriente', 'The 2 mm mass is limited by <b>nutrient</b>, not oxygen: the cell can shift to {{c1::anaerobic}} metabolism, but still needs material for organelles and nucleotides',
    'A-aula', B1, 'por que o gargalo é nutriente e não oxigênio', 2, 'transcrição p. 8: o professor corrige a leitura intuitiva',
    extra='Energy it can improvise; <b>building material</b> it cannot',
    itens=['F3p8'],
    lacuna=L('nenhum card separa oxigênio de nutriente como limites diferentes do crescimento tumoral')),
 au('tumor-dormente', 'While small and avascular the <b>dormant</b> tumor feeds by {{c1::diffusion}}, with apoptosis balancing proliferation, and each division is a chance to gain mutations',
    'A-aula', B1, 'o estado anterior ao gatilho angiogênico', 11, 'lâmina 11 e transcrição p. 24: o tumor dormente',
    extra='<b>Em português</b><br>dormant = dormente<br><br>It is in no hurry: it <b>trains subclones</b> before the angiogenic switch',
    itens=['L11'],
    lacuna=L('o acervo não tem o tumor dormente, que é o estado de onde a angiogênese parte')),
 au('mesma-maquinaria', 'The tumor reuses the <b>wound-healing</b> programme: in the late inflammatory phase IL-10, TGF and VEGF drive angiogenesis and build {{c1::granulation}} tissue',
    'V-pilar', B1, 'por que não há maquinaria exclusiva do tumor', 3, 'lâmina 3 e transcrição p. 10: a angiogênese como processo normal',
    extra='<b>Em português</b><br>granulation tissue = tecido de granulação<br><br>The same programme runs in <u>uterus and placenta</u>',
    itens=['L3', 'F3p10'],
    lacuna=L('o acervo tem angiogênese do reparo e do tumor em seções separadas, sem o princípio que as une')),
 au('arquitetura-do-vaso', 'A new vessel <u>follows the tissue architecture</u>; in a <b>neoplasm</b> that architecture is already lost, so vessels grow {{c1::tangled}} and heavily anastomosed',
    'V-pilar', B1, 'por que o vaso tumoral é desorganizado', 4, 'lâmina 4 e transcrição p. 12: a arquitetura é a causa',
    extra='The vessel is not abnormal by nature: it <b>follows a tissue</b> that lost its order<br>Fragile early, it may mature later' + IMG('pt82-normal-x-tumor.png'),
    itens=['L4', 'F3p12'],
    lacuna=L('nenhum card do acervo explica por que o vaso tumoral é irregular; tratam a irregularidade como dado')),
 au('cd34-densidade', 'On immunohistochemistry <b>CD34</b> marks the {{c1::endothelial}} cell, so the stain draws the whole vascular network of the tumor',
    'A-aula', B1, 'como a vascularização se enxerga', 5, 'transcrição p. 14: a imuno-histoquímica',
    extra='Tumor vessels are <b>irregular</b>: unequal in size, cut lengthwise here and across there<br>CD34 is a cluster of differentiation marker' + IMG('pt82-cd34.png'),
    itens=['F3p14'],
    lacuna=L('o acervo tem CD34 como marcador hematopoético; falta o uso dele para desenhar o leito tumoral')),
 au('retroalimentacao-vaso', 'The <b>newly formed endothelium</b> releases growth factors such as GM-CSF and PDGF for tumor and vessel: a {{c1::positive}} feedback loop, because more vessel gives more growth',
    'A-aula', B1, 'o ciclo que o vaso novo alimenta', 2, 'lâmina 2: os fatores que o endotélio novo libera',
    extra='GM-CSF is granulocyte-macrophage colony-stimulating factor<br>Not a one-way supply: the vessel <b>also feeds</b> the tumor',
    itens=['L2'],
    lacuna=L('nenhum card mostra o endotélio novo como fonte de fator de crescimento para o próprio tumor')),
 # ──────────────── B2 · o equilíbrio de moduladores (lâminas 6-12, 25-27; transcrição p. 16-26, 48-52) ────────────────
 au('saldo-pro-anti', 'Angiogenesis is decided by a balance: with the <b>pro</b> side ahead many <u>immature</u> vessels form, and the tumor does not create that side, it {{c1::tips}} the balance',
    'V-pilar', B2, 'o princípio que organiza o bloco', 9, 'lâminas 7 a 9 e transcrição p. 18: o equilíbrio',
    extra='With the antiangiogenic side ahead the vessel <b>matures</b>' + IMG('pt82-balanca-inclinada.png'),
    itens=['L7', 'F3p18'],
    lacuna=L('o acervo lista fatores pró e anti; nenhum card trata a angiogênese como saldo entre os dois')),
 au('duas-vias-ganhar', 'A clone gains <b>angiogenesis</b> two ways: by <u>raising</u> pro factors like VEGF, or by <u>lowering</u> the {{c1::antiangiogenic}} ones like angiostatin',
    'A-aula', B2, 'os dois caminhos para desequilibrar', 9, 'transcrição p. 20: os dois lados que o clone pode mutar',
    extra='Cutting angiostatin makes even a <b>normal</b> amount of VEGF act more strongly<br>The exam asks for angiostatin reduced as a finding',
    itens=['F3p20'],
    lacuna=L('o acervo trata só o aumento do pró; falta a perda do freio como caminho alternativo')),
 au('moduladores-conhecidos', 'Angiogenic modulators are the <u>same mediators</u> of inflammation and repair: platelet PDGF, <b>TGF</b> from the {{c1::M2}} macrophage, COX-2, endothelin and nitric oxide',
    'A-aula', B2, 'de onde vêm os moduladores', 6, 'lâmina 6 e transcrição p. 16: a lista e a origem',
    extra='VEGF is the most important, <b>not the only one</b><br>PDGF is platelet-derived growth factor; TGF, transforming growth factor',
    itens=['L6', 'F3p16', 'F3p46'],
    lacuna=L('o acervo tem cada mediador na sua via; falta vê-los como um só conjunto que modula vaso')),
 au('inibidores-endogenos', ORG('<b>Endogenous inhibitors</b>:<br><br>'
    '<u>Kills endothelium</u>: {{c1::endostatin}}<br>'
    '<u>Blocks synthesis</u>: {{c1::angiostatin}}<br>'
    '<u>Blocks migration</u>: {{c1::thrombospondin}}'),
    'A-aula', B2, 'os três modos de frear a angiogênese', 26, 'transcrição p. 26: cada inibidor num ponto diferente',
    extra='<b>Em português</b><br>endostatina, angiostatina, trombospondina<br><br>Three ways to stop the <b>same sprout</b>, made mostly by the endothelium itself',
    itens=['F3p26', 'F3p20'],
    lacuna=L('o AnKing cita os inibidores como nomes; nenhum card separa o ponto de ação de cada um')),
 au('vegf-evento-inicial', '<b>VEGF</b> is the {{c1::first}} angiogenic mechanism a neoplasm turns on, and it <u>stays present all cycle long</u>, so the drugs aim at it and not at the later FGF',
    'V-pilar', B2, 'por que o VEGF é o alvo e não os outros', 10, 'transcrição p. 22 e p. 28: o evento inicial',
    extra='FGF and TGF come later, when the growing tumor destroys neighbouring tissue and induces fibrosis' + IMG('pt82-vegf-ciclo.png'),
    itens=['F3p22', 'F3p28'],
    lacuna=L('o acervo tem VEGF como fator; falta a razão temporal que o torna o alvo escolhido')),
 au('hif-hipoxia', 'Hypoxia alone induces angiogenesis: the <b>HIF-1</b> accumulates, goes to the nucleus and drives the transcription of {{c1::VEGF}}',
    'A-aula', B2, 'o elo entre crescer demais e mandar fazer vaso', 25, 'transcrição p. 50: o mecanismo da hipóxia',
    extra='The mass that outgrows its supply <b>signals for more supply</b><br>The same HIF shifts the cell to a non-oxidative metabolism',
    itens=['F3p50'],
    lacuna=L('o AnKing tem HIF-1α na von Hippel-Lindau; falta o uso dele no gatilho angiogênico comum')),
 au('vhl-normoxia', 'In normoxia the <b>VHL</b> protein tags HIF-1α for {{c1::degradation}}; in hypoxia HIF-1α escapes it and drives VEGF',
    'A-aula', B2, 'por que o HIF só age na hipóxia', 26, 'lâmina 26 e transcrição p. 49: o controle do HIF',
    extra='VHL is the Von Hippel-Lindau protein<br>A germline mutation in it gives <b>more vascular</b> tumors',
    itens=['F3p50'],
    lacuna=L('o acervo tem VHL na síndrome; falta o mecanismo que explica por que o HIF é regulado por oxigênio')),
 au('gatilho-angiogenico', 'In small tumors the <b>antiangiogenic</b> side prevails; losing the suppressor {{c1::p53}}, which stimulates those factors, frees VEGF',
    'A-aula', B2, 'quando e como a virada acontece', 26, 'transcrição p. 48 e Robbins: o switch angiogênico',
    extra='The switch may also be a mutation in the VEGF gene itself<br>It belongs to <b>progression</b>; its exact trigger is unknown',
    itens=['F3p48', 'F65rob'],
    lacuna=L('nenhum card do acervo trata o switch angiogênico nem liga p53 aos dois lados do saldo')),
 au('etapas-angiogenese', ORG('<b>Angiogenesis</b> steps:<br><br>'
    '<u>Widens</u>: {{c1::vasodilation}}<br>'
    '<u>Frees sprout</u>: {{c1::pericyte}} detachment<br>'
    '<u>Leads, multiplies</u>: {{c1::endothelial}} cells<br>'
    '<u>Closes</u>: {{c1::suppression}}'),
    'A-aula', B2, 'a sequência que transforma fazer vaso num processo', 6, 'apostila guia de Patologia, aula 18: as etapas nomeadas',
    extra='<b>Em português</b><br>vasodilatação, pericito, supressão<br><br>Nitric oxide widens and VEGF raises permeability',
    itens=['F29p69'],
    lacuna=L('o acervo não traz a sequência das etapas; sem ela a angiogênese vira um evento só')),
 au('vasos-e-sobrevida', 'In several tumors the <b>vessel count</b> relates {{c1::inversely}} to how long the person lives, which is what justified testing antiangiogenic drugs',
    'A-aula', B2, 'a consequência clínica do bloco', 27, 'lâmina 27 e transcrição p. 52: a correlação inversa',
    extra='More angiogenesis means more growth, so less time<br>Vessel density is also a <b>prognostic</b> marker',
    itens=['L27'],
    lacuna=L('nenhum card do acervo liga densidade vascular a sobrevida')),
 # ──────────────── B3 · o vaso tumoral e a normalização (lâminas 21-24; transcrição p. 40-46) ────────────────
 au('vaso-nasce-imaturo', 'Making the vessel is only the <b>first step</b>: it is born <u>fenestrated and immature</u>, and what matures it is the recruitment of {{c1::pericytes}}',
    'V-pilar', B3, 'por que proliferar não basta', 21, 'transcrição p. 40 e figura de Carmeliet',
    extra='<b>Em português</b><br>pericytes = pericitos<br><br>PDGF-B and nitric oxide recruit them; high ANG2 keeps the vessel immature' + IMG('pt82-pericitos.png'),
    itens=['F3p40'],
    lacuna=L('o acervo trata angiogênese como proliferação; falta a maturação, que define a qualidade do leito')),
 au('leito-defeituoso', 'The <b>tumor bed</b> has dilated vessels, <u>blind endings</u>, excess branching and incomplete lining, so it perfuses badly and leaves areas of {{c1::hypoxia}}',
    'V-pilar', B3, 'como é o leito que o excesso de pró produz', 22, 'transcrição p. 42 e lâmina 22: os defeitos nomeados',
    extra='Any vessel beats no vessel for the tumor, but the same defects make it <b>fragile</b>' + IMG('pt82-leito-anormal.png'),
    itens=['F3p42'],
    lacuna=L('o acervo diz que o vaso tumoral é anormal; nenhum card lista em que ele é anormal')),
 au('vaso-ruim-ajuda', 'A bad vessel is useful to the tumor: a cell leaves the tissue and <b>enters</b> it more easily because the endothelial lining is {{c1::incomplete}}',
    'V-pilar', B3, 'o elo entre os dois eixos da aula', 22, 'transcrição p. 42: o defeito que vira vantagem',
    extra='The defect that <b>starves</b> the tumor is the one that lets it spread<br>So angiogenesis favours metastasis',
    itens=['F3p42'],
    lacuna=L('nenhum card liga a qualidade do vaso à chance de metástase, que é a articulação da aula')),
 au('normalizacao-vascular', '<b>Vascular normalization</b> matures the network — complete lining, fewer anastomoses — so the flow at last becomes {{c1::homogeneous}}',
    'A-aula', B3, 'o que significa normalizar o vaso', 23, 'transcrição p. 44: a definição',
    extra='<b>Em português</b><br>normalization = normalização<br><br>Chemotherapy is distributed better too',
    itens=['F3p44'],
    lacuna=L('o acervo não tem normalização vascular; é o conceito que explica a estratégia terapêutica')),
 au('dose-decide', 'A <u>high dose</u> of antiangiogenic drug causes vascular {{c1::rupture}} and a necrotic centre; a lower one only <b>normalizes</b> the vessels so chemotherapy arrives',
    'A-aula', B3, 'por que a dose decide o efeito', 23, 'lâmina 23 e transcrição p. 44: os dois destinos do leito',
    extra='The same drug gives opposite results by dose<br>Fast necrosis releases potassium: <b>tumor lysis</b> syndrome' + IMG('pt82-dose-normaliza.png'),
    itens=['F3p44'],
    lacuna=L('nenhum card trata a dose como o que separa normalizar de romper')),
 au('nao-destruir-o-vaso', 'The antiangiogenic drug aims to {{c1::normalize}} the vessel, not destroy it, because a destroyed vessel no longer <b>carries</b> chemotherapy to the tumor',
    'V-pilar', B3, 'por que o antiangiogênico nunca vai sozinho', 23, 'mega-resumo p. 593 e 596, e apostila de Patologia',
    extra='Used alone it can also <b>lose control</b> of the mass, so it always goes with chemotherapy',
    itens=['F25p593', 'F29p70'],
    lacuna=L('o AnKing tem os antiangiogênicos como fármacos; falta o princípio que governa o uso deles')),
 au('vaso-de-onde-vem', 'The <b>new endothelium</b> may come from the <u>neighbouring vessel</u> or from {{c1::bone marrow}} progenitors that VEGF recruits',
    'A-aula', B3, 'as duas origens do endotélio novo', 24, 'transcrição p. 46 e mega-resumo p. 595',
    extra='VEGFR-2, a tyrosine kinase on endothelial cells and their precursors, is the <b>main receptor</b> here',
    itens=['F3p46', 'F25p595', 'L24'],
    lacuna=L('o acervo trata brotamento apenas; falta a vasculogênese a partir de progenitoras da medula')),
 # ──────────────── B4 · a terapia antiangiogênica (lâminas 13-20; transcrição p. 28-38) ────────────────
 au('bevacizumabe-mecanismo', '<b>Bevacizumab</b> neutralizes free VEGF, so it cannot reach its receptor on the endothelial cell and the tumor cannot make {{c1::new vessels}}',
    'A-aula', B4, 'o mecanismo do fármaco que a aula detalha', 15, 'transcrição p. 32: o mecanismo e os tumores',
    extra='Used in colon, lung, glioblastoma and renal tumors<br>It blocks the <b>signal</b>, not the cell' + IMG('pt82-neutralizacao-vegf.png'),
    itens=['L14', 'F3p32'],
    lacuna=L('o AnKing tem o bevacizumabe como anticorpo antitumoral; falta o contraste de alvo que a aula constrói')),
 au('sorafenibe-alvo', 'Sorafenib and sunitinib leave VEGF alone and hit the <b>VEGF receptor</b>: as {{c1::tyrosine-kinase}} inhibitors they stop its signal inside the endothelial cell',
    'A-aula', B4, 'o outro ponto da mesma via', 19, 'lâminas 18 e 19, mega-resumo p. 595',
    extra='<b>Em português</b><br>tyrosine-kinase = tirosina-cinase<br><br>Bevacizumab removes the ligand; these block the receptor',
    itens=['F3p36'],
    lacuna=L('o acervo tem os inibidores de tirosina-cinase por classe; falta o contraste ligante × receptor desta aula')),
 au('necrose-pos-tratamento', 'In an <b>already large</b> tumor, bevacizumab stops new vessels: the mass outgrows its supply and the centre shows {{c1::necrosis}}, a cavitated lesion on imaging',
    'A-aula', B4, 'como se enxerga que o mecanismo funcionou', 16, 'lâmina 16 e transcrição p. 34: o achado de imagem',
    extra='<b>Em português</b><br>necrosis = necrose<br><br>The image is after three cycles with carboplatin and taxol' + IMG('pt82-necrose-cavitacao.png'),
    itens=['F3p34'],
    lacuna=L('nenhum card liga o bloqueio da angiogênese ao achado de imagem que o confirma')),
 au('alvo-ainda-sem-droga', 'One possible target is making <b>dendritic and endothelial</b> cells secrete {{c1::endogenous}} inhibitors such as angiostatin and endostatin, but no good drug exists yet',
    'A-aula', B4, 'como o mecanismo gera hipótese terapêutica', 20, 'transcrição p. 38: a elucubração do professor',
    extra='Natural <b>brakes of the body</b>, not drugs<br>Knowing the mechanism is what opens the target',
    itens=['F3p38'],
    lacuna=L('o acervo só tem fármacos existentes; falta o raciocínio que liga mecanismo a alvo possível')),
 # ──────────────── B5 · invasão local (lâminas 28-35, 42; transcrição p. 54-72) ────────────────
 au('porque-invadir', 'What pushes a growing tumor to <b>invade</b> is running out of {{c1::space}}: compressing the tissue is no longer enough to keep growing',
    'V-pilar', B5, 'o motivo da invasão', 28, 'transcrição p. 54: a falta de espaço como motor',
    extra='The same logic returns for metastasis, when the <b>connective tissue</b> also runs out',
    itens=['F3p54'],
    lacuna=L('o acervo tem invasão como critério de malignidade; falta o porquê, que é a pressão por espaço')),
 au('ressecabilidade', 'A neoplasm that has <u>not invaded</u> is {{c1::cured}} by <b>excision alone</b>; once it invades, even clean margins do not guarantee it',
    'V-pilar', B5, 'a importância clínica da invasão', 28, 'lâmina 28 e transcrição p. 54: a consequência prática',
    extra='<b>Em português</b><br>resectability = ressecabilidade<br><br>Invasion is what decides resectability',
    itens=['L28'],
    lacuna=L('o acervo tem a invasão como achado histológico; falta a consequência cirúrgica que a aula destaca')),
 au('duas-mutacoes-invadir', 'To invade, a clone needs <b>two changes</b>: <u>less adhesion molecule</u> and more {{c1::metalloproteinase}} to break the basement membrane',
    'V-prova', B5, 'o que uma célula precisa para invadir', 33, 'transcrição p. 63: a resposta direta da prova',
    extra='<b>Em português</b><br>metalloproteinase = metaloproteinase<br><br>Normal epithelium has <b>no gaps</b> in the basement membrane: the cell must make one',
    itens=['F3p63'],
    lacuna=L('o acervo tem E-caderina e MMP separadas; a prova cobra as duas como o par que dá a capacidade')),
 au('caderina-e-polaridade', 'Losing <b>E-cadherin</b> gives invasion but also costs differentiation, because the junction keeps apical and basolateral membranes {{c1::separate}}',
    'V-pilar', B5, 'por que invadir e desdiferenciar andam juntos', 33, 'transcrição p. 67: o mecanismo que liga os dois efeitos',
    extra='E-cadherin bridges neighbouring cells and <b>catenin</b> anchors it inside<br>Without the junction there is no polarity',
    itens=['L33', 'F3p67'],
    lacuna=L('o acervo tem a perda de E-caderina como passo da invasão; falta a explicação da perda de diferenciação junto')),
 au('transicao-emt', 'A carcinoma cell that lowers <b>E-cadherin</b> and takes on markers of another lineage, gaining motility and resistance to death, went through the {{c1::epithelial-mesenchymal}} transition',
    'A-aula', B5, 'o nome do programa que reúne os dois ganhos', 42, 'Robbins e mega-resumo p. 599',
    extra='<b>Em português</b><br>transição epitélio-mesenquimal<br><br><b>SNAIL</b> and <b>TWIST</b> repress E-cadherin and drive it',
    itens=['F65rob3'],
    lacuna=L('o acervo tem a EMT no desenvolvimento embrionário; falta a versão tumoral')),
 au('snail-twist', 'The <b>transcription repressors</b> of E-cadherin that drive the transition, and are candidates to <u>metastasis oncogene</u>, are {{c1::SNAIL}} and {{c1::TWIST}}',
    'A-aula', B5, 'os genes que apagam a E-caderina', 42, 'lâmina 42, mega-resumo p. 599 e apostila p. 72',
    extra='No single <b>gene of metastasis</b> was ever identified<br>These two act by silencing the adhesion the cell needs to stay put',
    itens=['F25p599'],
    lacuna=L('nenhum card do acervo nomeia SNAIL e TWIST, que a cruzada cobra como oncogene metastático')),
 au('mmp2-colageno-iv', '<b>MMP-2</b> opens the gap by cleaving the main collagen of the basement membrane, {{c1::type IV}} collagen',
    'V-prova', B5, 'a enzima e o substrato que ela ataca', 34, 'lâmina 34 e cruzadas: o colágeno da membrana basal',
    extra='MMP-2 is also called collagenase IV<br>Higher protease levels track with invasion and worse outcome<br>That motivated the <b>anti-metalloproteinase</b> drugs',
    itens=['L34'],
    lacuna=L('o AnKing tem as MMP na remodelação; falta o par enzima-substrato que a cruzada cobra')),
 au('migracao-destrutiva', '<b>Migration</b> repeats the stop-and-go of the inflammatory cell on adhesion molecules, but the neoplastic cell also {{c1::destroys}} the matrix to open its way',
    'A-aula', B5, 'o que a migração tumoral tem de diferente', 35, 'transcrição p. 65: a comparação com o leucócito',
    extra='The novelty is not the movement: it is the <b>demolition</b> that goes with it',
    itens=['L35', 'F3p65'],
    lacuna=L('o acervo tem a diapedese do leucócito; falta o contraste com a migração tumoral')),
 au('igf-quimiotatico', 'Matrix cleavage products such as collagen and laminin, and growth factors like {{c1::IGF}} I and II, are <b>chemotactic</b> for the tumor cell and guide where it migrates',
    'A-aula', B5, 'o que orienta a direção da migração', 35, 'mega-resumo p. 598: os quimiotáticos',
    extra='IGF is insulin-like growth factor<br>The cell does not wander: the <b>debris it makes</b> points the way',
    itens=['F25p598'],
    lacuna=L('o acervo não traz os quimiotáticos da migração tumoral')),
 au('etapas-invasao', ORG('<b>Invasion</b>, in the order of the lecture:<br><br>'
    '<u>Loosens</u>: {{c1::detachment}}<br>'
    '<u>Re-anchors</u>: {{c1::attachment}}<br>'
    '<u>Opens gap</u>: {{c1::degradation}}<br>'
    '<u>Moves</u>: {{c1::migration}}'),
    'V-pilar', B5, 'a espinha do bloco da invasão', 32, 'lâmina 32: as quatro etapas da aula',
    extra='E-cadherin, laminin and fibronectin, metalloproteinase, integrin<br>The <b>Robbins</b> puts degradation before attachment' + IMG('pt82-cascata.png', 500),
    itens=['L32', 'F65rob2'],
    lacuna=L('o acervo tem as etapas espalhadas; o organizador da aula é o que as torna recuperáveis')),
 # ──────────────── B6 · a cascata metastática (lâminas 29, 36-43; transcrição p. 72-87) ────────────────
 au('metastase-ineficiente', 'Thousands of <b>tumor cells</b> reach the circulation <u>every day</u> and only a few form metastases, because of cell {{c1::heterogeneity}}: most lack the full set of abilities',
    'V-pilar', B6, 'por que a metástase é rara por célula que sai', 36, 'lâmina 36 e transcrição p. 73',
    extra='Each cell must invade, survive in the blood, adhere and then grow',
    itens=['L36'],
    lacuna=L('o acervo trata metástase como etapa; nenhum card diz que ela é rara por célula que sai')),
 au('conjunto-de-celulas', 'A <b>single cell</b> does not found a metastasis: the tumor sends a <u>group</u> with different jobs (vessels, replication, matrix, immune escape) so the colony can {{c1::protect itself}}',
    'A-aula', B6, 'por que a metástase depende de heterogeneidade', 36, 'transcrição p. 77: o raciocínio do professor',
    extra='It is the <b>subclone diversity</b> of the primary that travels',
    itens=['F3p77'],
    lacuna=L('nenhum card explica por que o êmbolo tumoral precisa ser heterogêneo')),
 au('fatores-de-predicao', 'The chance that a malignant tumor metastasizes rises with its {{c1::aggressiveness}}, its <u>growth speed</u> and the <b>size</b> of the primary',
    'A-aula', B6, 'o que prediz se vai metastatizar', 29, 'lâmina 29: os fatores de predição',
    extra='These say <b>whether</b> it spreads<br>The routes, lymphatic, hematogenous and direct to cavities, say how',
    itens=['L29'],
    lacuna=L('o acervo tem as vias de disseminação; nenhum card traz os fatores que predizem a metástase')),
 au('ameacas-circulacao', 'In the <b>bloodstream</b> a tumor cell faces three threats: mechanical {{c1::shear}} stress, immune attack and anoikis, and clumping with platelets helps it survive',
    'A-aula', B6, 'o que mata a célula na circulação', 38, 'mega-resumo p. 598: os três riscos',
    extra='Anoikis is the apoptosis triggered by <b>loss of matrix adhesion</b>',
    itens=['F25p598b'],
    lacuna=L('o acervo tem anoikis isolada; falta o conjunto das três ameaças que o êmbolo enfrenta')),
 au('sitios-preferenciais', 'Melanoma goes to the <u>lung</u>, colon to the liver and prostate to the <b>bone</b>, and only the colon is explained by {{c1::anatomy}}, through the portal drainage',
    'V-pilar', B6, 'o que torna o organotropismo uma pergunta', 39, 'transcrição p. 79: a pergunta que abre o homing',
    extra='There is no venous drainage from prostate to bone, so the <b>route</b> cannot be the whole answer' + IMG('pt82-sitios.png'),
    itens=['F3p79'],
    lacuna=L('o acervo decora os sítios preferenciais; nenhum card mostra que eles exigem explicação molecular')),
 au('homing-territorio', '<b>Homing</b> explains organ choice: each vascular {{c1::territory}} has its own adhesion molecules, and the tumor cell stops where its <u>integrins</u> find a matching ligand on the endothelium',
    'V-pilar', B6, 'o mecanismo que substitui a anatomia', 39, 'transcrição p. 83: o conceito de homing',
    extra='Preferred sites are the effect; homing is the <b>mechanism</b>',
    itens=['F3p83'],
    lacuna=L('o AnKing tem o seed and soil; falta o mecanismo das moléculas de adesão por território')),
 au('cd44-hialuronato', 'Tumor cells that raise <b>CD44</b>, the lymphocyte homing receptor, bind the {{c1::hyaluronate}} of activated endothelium',
    'A-aula', B6, 'o par receptor-ligante do homing', 41, 'lâmina 41 e transcrição p. 83',
    extra='CD44 sits on the <b>tumor cell</b> and hyaluronate on the endothelium<br>The tumor borrows the rolling and adhesion of inflammation',
    itens=['F3p83'],
    lacuna=L('o acervo tem CD44 como marcador; falta o par com o hialuronato que explica a adesão')),
 au('quimiocina-cxcr4', '<b>Breast tumor</b> cells carry the chemokine receptor {{c1::CXCR4}}, and CCR7, and settle in lung and lymph nodes, <u>where the matching chemokine is made</u>',
    'V-prova', B6, 'o exemplo molecular do homing', 39, 'transcrição p. 85: o receptor e a consequência',
    extra='Receptor on the <b>tumor cell</b>, chemokine in the target organ<br>Blocking CXCR4 reduces that spread',
    itens=['F3p85'],
    lacuna=L('nenhum card do acervo traz CCR7 e CXCR4 como explicação do sítio da metástase')),
 au('organotropismo-tres', ORG('<b>Organotropism</b>:<br><br>'
    '<u>Organ endothelium</u>: {{c1::adhesion}} molecules<br>'
    '<u>Organ signal</u>: {{c1::chemoattractants}}<br>'
    '<u>Organ refusal</u>: {{c1::protease}} inhibitors'),
    'A-aula', B6, 'os três mecanismos do organotropismo', 39, 'mega-resumo p. 597: a organização em três',
    extra='Some tissues are <b>non-permissive</b>, like skeletal muscle despite its rich vascularization',
    itens=['F25p597'],
    lacuna=L('o acervo dá exemplos de organotropismo; falta a classificação dos mecanismos')),
 au('angiostatina-metastase', 'In animals, after the primary tumor is removed, <b>angiostatin</b> gives {{c1::fewer}} metastases than no treatment, which shows the abnormal vessel <u>facilitates</u> spread',
    'A-aula', B6, 'a evidência que liga os dois eixos da aula', 40, 'transcrição p. 81: o experimento',
    extra='A tumor with little metastatic capacity gains it when it gains <b>vessels</b>' + IMG('pt82-angiostatina.png'),
    itens=['F3p81'],
    lacuna=L('nenhum card liga tratamento antiangiogênico à redução de metástase')),
 au('invasao-linfatica-laudo', 'When the biopsy reports <b>lymphatic</b> vessel invasion, it matters because it may justify a {{c1::lymph node}} dissection, such as the axillary one in breast cancer',
    'A-aula', B6, 'por que a invasão vascular entra no laudo', 29, 'transcrição p. 87: o que o achado muda',
    extra='Colon drains to <u>periaortic</u> nodes and prostate to <u>pelvic</u> ones<br>The finding changes the <b>operation</b>, not only the prognosis',
    itens=['F3p87'],
    lacuna=L('o acervo tem o esvaziamento linfonodal como conduta; falta o achado histológico que o motiva')),
 au('assinatura-metastatica', 'The hypothesis that <b>most cells</b> of the primary already carry, and early, the predisposition to spread is the {{c1::metastatic signature}}',
    'V-prova', B6, 'a hipótese que a cruzada e a prova cobram', 38, 'mega-resumo p. 599 e cruzadas da aula',
    extra='<b>Em português</b><br>assinatura metastática<br><br>It may involve the microenvironment: stroma, immune infiltrate, angiogenesis',
    itens=['F25p599', 'CR1', 'CR0'],
    lacuna=L('o acervo não tem assinatura metastática, que a cruzada cobra pelo nome')),
 au('supressor-de-metastase', 'A <b>metastasis suppressor</b> gene is one whose loss promotes metastasis <u>without</u> affecting the {{c1::primary}} tumor, and such genes are rare',
    'A-aula', B6, 'o que define um supressor de metástase', 38, 'mega-resumo p. 599: a definição exata',
    extra='Unlike p53 and RB, no small set of genes governs metastasis<br>That is why the <b>profile</b>, not one gene, gets measured',
    itens=['F25p599'],
    lacuna=L('o acervo tem supressores de tumor; falta a definição específica do supressor de metástase')),
 au('perfil-invasao-prova', ORG('<b>Molecular profile</b> of invasion, by direction:<br><br>'
    '<u>E-cadherin down</u>: cells {{c1::detach}}<br>'
    '<u>Metalloproteinase up</u>: membrane {{c1::opens}}<br>'
    '<u>VEGF up</u>: {{c2::angiogenesis}}<br>'
    '<u>Angiostatin down</u>: brake {{c2::lifted}}'),
    'V-pilar', B6, 'o que a prova pede no perfil molecular', 38, 'prova P4 2024 Q1.4, com o gabarito comentado',
    extra='Molecule, <b>direction</b> and effect: that is the format<br>Adhesion and matrix on one side, vessels on the other',
    itens=['P59q14', 'P56q41'],
    lacuna=L('o acervo tem as moléculas; falta o formato de resposta que a prova cobra')),
 au('excecoes-metastase', '<b>Benign</b> neoplasms never metastasize, and among the malignant the exceptions that essentially do not are {{c1::gliomas}} and {{c1::basal cell}} carcinomas of the skin',
    'A-aula', B6, 'as duas exceções que a prova usa', 29, 'apostila guia de Patologia, aula 18, cap. 4',
    extra='<b>Em português</b><br>gliomas, carcinomas basocelulares<br><br>Metastasis is <b>proof</b> of malignancy, but its absence proves nothing',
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
IMAGENS_VISTAS = {"pt82-normal-x-tumor.png": "dois painéis, vaso de tecido normal e de tumor, para o card da arquitetura", "pt82-cd34.png": "imuno-histoquímica com os vasos marcados em marrom", "pt82-balanca-inclinada.png": "balança pendendo para o pró, com as listas dos dois lados", "pt82-vegf-ciclo.png": "o VEGF presente ao longo de todo o ciclo tumoral", "pt82-neutralizacao-vegf.png": "o anticorpo neutralizando o VEGF antes do receptor", "pt82-necrose-cavitacao.png": "tomografia antes e depois, com a seta da necrose e cavitação", "pt82-pericitos.png": "PDGFB e NO recrutando pericitos; ANG2 alto inibindo a maturação", "pt82-leito-anormal.png": "os defeitos do leito tumoral rotulados um a um", "pt82-dose-normaliza.png": "normalização de um lado, ruptura vascular com centro necrótico do outro", "pt82-cascata.png": "a cascata metastática rotulada, do tumor primário ao depósito", "pt82-sitios.png": "os sítios preferenciais de metástase", "pt82-angiostatina.png": "o experimento de angiostatina depois da retirada do tumor primário"}
REVISAO = {}
ESCOPO = {"objetivo": "entender como o tumor resolve nutrir-se, pela angiogênese, e sair do lugar, pela invasão e metástase",
          "centrais": [["núcleo da aula: a angiogênese obrigatória e a cascata da invasão à metástase", 'limite-2mm', 'mesma-maquinaria', 'arquitetura-do-vaso', 'saldo-pro-anti', 'vegf-evento-inicial', 'vaso-nasce-imaturo', 'leito-defeituoso', 'vaso-ruim-ajuda', 'nao-destruir-o-vaso', 'porque-invadir', 'ressecabilidade', 'duas-mutacoes-invadir', 'caderina-e-polaridade', 'etapas-invasao', 'metastase-ineficiente', 'sitios-preferenciais', 'homing-territorio', 'quimiocina-cxcr4', 'assinatura-metastatica', 'perfil-invasao-prova', 'mmp2-colageno-iv']],
          "exemplos": ["L14", "F3p34"],
          "outras_aulas": ["imunologia dos tumores (81)", "terapia pelo perfil molecular (76)", "carcinogênese sequencial (79)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
