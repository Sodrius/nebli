# Especificação — 81 Imunologia dos tumores / evasão do sistema imune (UC03 P4, Imunologia; 29 lâminas + transcrição de 58 páginas).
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
SECOES_MOTIVO = ("Seções do tema percorridas e decididas card a card em busca/varredura-anking.json (169 notas: 14 entram, 155 fora com motivo): "
                 "FirstAid Hallmarks_of_cancer *Immune_Evasion e *Warburg_Effect, FirstAid 10_Regulatory_T_cells e 07_Differentiation_of_T_cells, "
                 "FirstAid 05_Functions_of_natural_killer_cells e 12_Natural_killer_cells, FirstAid 07_Dendritic_cells, Pixorize Tregs e NK, "
                 "Bootcamp 08_Biologic_Immunotherapy e SketchyPharm General-Immunotherapy (estas duas fora: anticorpo antitumoral é da aula 76).")
SECOES_DA_AULA = ["#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::04_Hallmarks_of_cancer::*Immune_Evasion",
                  "#AK_Step1_v12::#FirstAid::02_Immunology::02_Cellular_Components::10_Regulatory_T_cells::*Basics"]
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt81-20261120a"
SHORT = "pt81"
LESSON = "2026-uc03-imunologia-81-imunologia-dos-tumores"
DECK = "NEBLI::UC03::P4::Imunologia::81 Imunologia dos tumores"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (Partes A-G) + GUIA-4 + pipeline v20, 20/11/2026"
MEDIA = {n: f"img/{n}" for n in (
 "pt81-resposta-esquema.png", "pt81-shankaran.png", "pt81-galon.png",
 "pt81-dendritica.png", "pt81-cd83.png", "pt81-recirculacao.png", "pt81-infiltrado.png",
 "pt81-ido-mastocito.png", "pt81-balanco-sinais.png", "pt81-niveis-escape.png",
 "pt81-recirculacao-terapia.png")}
BUSCA = ("Três caminhos (20/11/2026): seções de recurso do AnKing (12 seções do tema, decisão card a card em busca/varredura-anking.json); "
         "palavra-chave em AnKing e Referências Externas; cruzamento com as notas NEBLI vivas. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'

B1, B2, B3, B4, B5, B6 = "B1", "B2", "B3", "B4", "B5", "B6"
L = lambda t: ("busquei no AnKing (seções FirstAid Immune_Evasion, Warburg, Regulatory_T_cells, NK e Dendritic; Pixorize e Bootcamp), "
               "nas Referências Externas e nas notas NEBLI vivas: " + t)

CARDS = [
 # ──────────────── B1 · recapitulação: resposta ou tolerância (lâminas 2-4; transcrição p. 4-8) ────────────────
 au('resposta-ou-tolerancia', 'Specific recognition ends in <b>elimination</b> (response) or <b>acceptance</b> (tolerance), and <u>both</u> leave {{c1::memory}}',
    'V-pilar', B1, 'as duas saídas do reconhecimento', 2, 'lâmina 2 e transcrição p. 4: a base da aula inteira',
    extra='<b>Em português</b><br>memory = memória<br><br>A tumor that is still there probably left a memory of <b>tolerance</b>: this immune system already learned to accept it',
    itens=['L2'],
    lacuna=L('o acervo trata tolerância central e periférica; nenhum card põe resposta e tolerância como as duas saídas do mesmo reconhecimento')),
 au('estado-do-tecido', 'What decides between response and tolerance is not the <u>antigen</u> but the <b>state</b> of the {{c1::tissue}}',
    'V-pilar', B1, 'o que decide entre responder e tolerar', 2, 'transcrição p. 4: o professor insiste que a pergunta é sobre o tecido',
    extra='Homeostasis tends to <b>tolerate</b>; imbalance lets elimination develop<br>A tumor that breaks nothing reads as healthy tissue',
    itens=['F2p4'],
    lacuna=L('nenhum card explica o critério da decisão; o acervo lista os mecanismos de tolerância, não o gatilho')),
 au('tonus-por-tecido', 'Gut, lung and central nervous system lean toward <b>tolerance</b> because each tissue has its own immune {{c1::tone}}, set by <u>its microenvironment</u>',
    'A-aula', B1, 'por que alguns tecidos toleram mais', 2, 'transcrição p. 4: o tônus imune próprio de cada tecido',
    extra='<b>Em português</b><br>tone = tônus<br><br>A strong response there would cost the organ its function, so selection favored restraint',
    itens=['F2p4b'],
    lacuna=L('o acervo tem tolerância oral e privilégio imune do olho como fatos isolados, sem o princípio comum')),
 au('drenagem-linfonodo', "<b>Lymphatic</b> drainage carries the tissue's {{c1::molecular landscape}} to the organ where the clone <u>decides</u> between response and tolerance",
    'A-aula', B1, 'o que a drenagem leva ao linfonodo', 3, 'transcrição p. 6: o percurso da informação',
    extra='<b>Em português</b><br>molecular landscape = paisagem molecular<br><br>The clone meets the antigen <b>together with</b> the news of how the tissue is' + IMG('pt81-resposta-esquema.png'),
    itens=['L3', 'F2p6'],
    lacuna=L('o acervo tem a anatomia do linfonodo; falta o papel da drenagem como transporte da informação do tecido')),
 au('ferramentas-efetoras', ORG('How the response <b>reaches</b> the sick cell:<br><br>'
    '<u>Coordinate</u>: {{c1::cytokines}}<br>'
    '<u>Recruit</u>: {{c1::adhesion}}<br>'
    '<u>Opsonize</u>: {{c2::antibodies}}<br>'
    '<u>Kill</u>: {{c2::cytotoxicity}}'),
    'V-pilar', B1, 'as ferramentas efetoras que o tumor terá de driblar', 4, 'lâmina 4: o inventário que a aula usa depois',
    extra='<b>Em português</b><br>cytotoxicity = citotoxicidade<br><br>Escape often <b>disables one of these four</b>: complement inactivators block lysis, lost class I blinds the killer',
    itens=['L4'],
    lacuna=L('o acervo tem cada ferramenta por si; falta o quadro que a aula usa como mapa do que o tumor precisa escapar')),
 au('cd8-nao-e-citotoxico', 'A <b>CD8 lymphocyte</b> only becomes cytotoxic after specific {{c1::activation}}: the marker names the lineage, not the function',
    'A-aula', B1, 'por que CD8 não é sinônimo de citotóxico', 4, 'transcrição p. 8: o professor insiste neste ponto',
    extra='The escape works precisely <b>on that activation</b>, not on the phenotype<br>The atypical lymphocytes of mononucleosis are activated cytotoxic cells',
    itens=['F2p8'],
    lacuna=L('o AnKing trata CD8 como citotóxico por definição; a aula separa linhagem de função, que é o que o escape ataca')),
 # ──────────────── B2 · a vigilância imunológica (lâminas 6-13; transcrição p. 12-26) ────────────────
 au('burnet-vigilancia', "Burnet's <b>immune surveillance</b> proposed that recognition keeps the body's <u>chemical orthodoxy</u>, so eliminating a mutant cell would be part of {{c1::homeostasis}}",
    'V-pilar', B2, 'a hipótese que abre o tema', 6, 'lâmina 6: a formulação original',
    extra='It began as an <b>observation</b>: more cancer in the immunodeficient, in children and in the old<br>If recognition guards what the body is made of, the mutant is a target',
    itens=['L6'],
    lacuna=L('o acervo cita vigilância como termo; nenhum card dá o raciocínio que a sustenta')),
 au('prehn-duvida', 'Prehn put <b>surveillance</b> in doubt: <u>most tumors do raise a response</u>, and that response seldom {{c1::limits}} their growth',
    'A-aula', B2, 'por que a hipótese caiu', 7, 'lâmina 7: a objeção que derrubou a ideia original',
    extra='The existence of a response <b>does not prove</b> an effective one<br>Surveillance was nearly abandoned for decades',
    itens=['L7'],
    lacuna=L('nenhum card do acervo registra a crítica; sem ela a volta da ideia nos hallmarks não faz sentido')),
 au('hallmarks-retorno', 'Surveillance only came back when Hanahan and Weinberg listed <b>immune evasion</b> among the {{c1::hallmarks}} of cancer, in the 2011 revision',
    'A-aula', B2, 'quando e por que a ideia voltou', 9, 'lâmina 9: o marco de 2000 e 2011',
    extra='Escaping the immune system was recognized as something the tumor <b>must achieve</b><br>Not an accident, but a step of the disease',
    itens=['L9'],
    lacuna=L('o AnKing tem a lista dos hallmarks; falta a história que explica por que a evasão entrou nela')),
 au('shankaran-ifn', 'Mice without <b>lymphocytes</b> or without the <u>receptor</u> for {{c1::interferon gamma}} developed about three times more sarcomas than normal mice',
    'V-pilar', B2, 'o experimento que provou a prevenção', 10, 'lâmina 10 e transcrição p. 20-22: o achado central',
    extra='<b>Em português</b><br>interferon gamma = interferon gama<br><br>The system <b>prevents</b> primary tumors; the ones that grow were also shaped by it' + IMG('pt81-shankaran.png', 500),
    itens=['L10'],
    lacuna=L('nenhum card do acervo traz o experimento; é a base da imunoedição que a prova cobra')),
 au('cd8-interferon', 'Against a tumor the <b>CD8</b> cell works mainly by secreting <u>cytokines</u>, not by killing, and the {{c1::CD4}} cell, which is not cytotoxic at all, is just as necessary',
    'A-aula', B2, 'o que cada linfócito faz contra o tumor', 10, 'lâmina 10 e transcrição p. 20: os dois são necessários',
    extra='Interferon gamma and TNF change the <b>whole microenvironment</b>, while killing works cell by cell<br>Both lineages were needed in the experiment',
    itens=['L10'],
    lacuna=L('o acervo tem CD8 como matador e CD4 como auxiliar; falta o que o experimento mostra nos tumores')),
 au('imunoedicao-fases', ORG('<b>Immunoediting</b>, phase by phase:<br><br>'
    '<u>Destroyed</u>: {{c1::elimination}}<br>'
    '<u>Held in check</u>: {{c1::equilibrium}}<br>'
    '<u>Grows free</u>: {{c2::escape}}'),
    'V-pilar', B2, 'o conceito que organiza o resto da aula', 10, 'Abbas, imunidade tumoral; transcrição p. 22-24',
    extra='<b>Em português</b><br>elimination = eliminação<br>equilibrium = equilíbrio<br><br>Equilibrium is why a tumor stays <b>silent for years</b>; what grows is the clone the response selected',
    itens=['F71b', 'F2p22'],
    lacuna=L('o acervo tem o termo imunoedição; nenhum card separa as três fases, e é o equilíbrio que explica a latência')),
 au('tumor-editado', 'Transplanted into a normal mouse, a tumor from an <b>immunocompetent</b> donor (edited) grows; one from an <b>immunodeficient</b> donor, <u>unedited</u>, often {{c1::regresses}}',
    'A-aula', B2, 'a leitura do experimento que a prova cobra', 10, 'prova P4 2018 p. 11: o desenho com progressor editado e não editado',
    extra='The first tumor had <b>already lost</b> its most immunogenic clones under immune pressure<br>That is immunoediting in one experiment',
    itens=['P57q11'],
    lacuna=L('nenhum card do acervo traz o experimento do transplante, que é como a prova apresenta a imunoedição')),
 au('galon-infiltrado', 'In 406 colorectal carcinomas, Galon showed that the <u>type, density and location</u> of the immune infiltrate predicted outcome <b>better than</b> {{c1::staging}}',
    'A-aula', B2, 'a prova humana de que a resposta muda o desfecho', 11, 'lâmina 11: o estudo de 2006',
    extra='<b>Em português</b><br>staging = estadiamento<br><br>Not <b>how many</b> leukocytes, but <b>which ones and where</b>' + IMG('pt81-galon.png', 620),
    itens=['L11'],
    lacuna=L('o acervo não tem o estudo; é o que liga a imunologia ao prognóstico que a prova cobra')),
 au('tres-conclusoes', ORG('What the <b>immune system</b> does to a tumor:<br><br>'
    '<u>Affects</u> its: {{c1::progression}}<br>'
    '<u>Shapes</u> its: {{c1::phenotype}}<br>'
    '<u>In the end</u>: {{c2::failed}}'),
    'V-pilar', B2, 'o fecho que abre a pergunta da aula', 13, 'lâmina 13 e transcrição p. 26: as três afirmações juntas',
    extra='<b>Em português</b><br>progression = progressão<br>phenotype = fenótipo<br><br>So the question is <b>why it failed</b>: everything after answers it',
    itens=['L13', 'F2p26'],
    lacuna=L('nenhum card do acervo reúne as três; é o eixo da aula')),
 # ──────────────── B3 · por que o sistema falha (lâminas 14-16; transcrição p. 28-32) ────────────────
 au('sneaking-through', 'A small tumor grows <b>unnoticed</b>: <u>breaking no tissue</u>, it gives pattern receptors no {{c1::danger signal}}',
    'V-pilar', B3, 'o sneaking through', 14, 'lâmina 14 e transcrição p. 28: o primeiro motivo da falha',
    extra='<b>Em português</b><br>danger signal = sinal de perigo<br><br>No PAMP or DAMP, so the antigen meets the node in a <b>tolerizing</b> context',
    itens=['L14'],
    lacuna=L('o acervo tem PAMP e DAMP como definição; falta o uso disso para explicar por que o tumor passa')),
 au('antigeno-constitutivo', 'By the time the tumor <b>breaks tissue</b>, its antigens were <u>already there</u>, so the system reads them as {{c1::constitutive}}',
    'A-aula', B3, 'por que o alarme tardio não resolve', 14, 'transcrição p. 28: a memória já formada',
    extra='<b>Em português</b><br>constitutive = constitutivo<br><br>What was <b>tolerated</b> while small stays tolerated: memory was built on the earlier decision',
    itens=['F2p28'],
    lacuna=L('nenhum card explica por que o reconhecimento tardio não reverte a tolerância')),
 au('paralelismo-escape', 'Tumor progression and the escape mechanisms develop <b>in parallel</b>, because a clone that proliferates and breaks tissue <u>without escaping</u> is {{c1::eliminated}}',
    'V-pilar', B3, 'por que todo tumor clínico escapa', 15, 'lâmina 15 e transcrição p. 30: o princípio da seleção',
    extra='Escape is <b>selected</b> alongside proliferation, immortality and angiogenesis<br>Only the clone with both reaches the clinic',
    itens=['L15', 'F2p30'],
    lacuna=L('o AnKing lista a evasão como hallmark; falta o porquê de ela ser obrigatória e não acessória')),
 au('escape-dois-grupos', ORG('Tumor <b>escape</b>, by origin:<br><br>'
    '<u>Own cell</u>: evades {{c1::recognition}}<br>'
    '<u>Surroundings</u>: {{c1::infiltrating}} leukocytes'),
    'V-pilar', B3, 'o eixo que organiza o resto da aula', 16, 'lâmina 16: a divisão que o professor segue',
    extra='<b>Em português</b><br>recognition = reconhecimento<br><br>Abbas splits it the same way: lost antigen or class I on one side, <b>inhibitory ligands</b> and TGF-β on the other',
    itens=['L16', 'F71c'],
    lacuna=L('o acervo mistura os mecanismos; a divisão da aula é o que torna a lista memorizável')),
 au('tumor-nao-e-parasita', 'A <b>parasite</b> is selected to <u>spare</u> its host, but the tumor destroys its own microenvironment and {{c1::dies with it}}',
    'A-aula', B3, 'o que a microevolução dentro do corpo seleciona', 16, 'transcrição p. 32: a analogia que o professor corrige',
    extra='Selection inside one body rewards the <b>short term</b> only<br>No later generation pays the price',
    itens=['F2p32'],
    lacuna=L('nenhum card do acervo traz a analogia nem a correção dela')),
 # ──────────────── B4 · escape intrínseco da célula tumoral (lâminas 17-18; transcrição p. 34-36) ────────────────
 au('inativadores-complemento', 'Neoplastic cells coated by <b>antibody and complement</b> survive by <u>overexpressing</u> the membrane {{c1::inactivators}} of complement: CD35, CD46, CD55, CD59',
    'A-aula', B4, 'o primeiro escape intrínseco', 17, 'lâmina 17: a lista com os nomes alternativos',
    extra='<b>Em português</b><br>inativadores do complemento<br><br>Recognition happens; the <b>lysis</b> does not<br>CD55 is decay accelerating factor',
    itens=['L17'],
    lacuna=L('o AnKing tem CD55 e CD59 na hemoglobinúria paroxística noturna; falta o uso tumoral deles')),
 au('perda-classe-i', 'A <b>cytotoxic T lymphocyte</b> only sees a cell through <u>class I HLA</u>, so tumors hide by losing it, most often through {{c1::beta-2-microglobulin}}',
    'V-pilar', B4, 'o escape intrínseco mais importante', 17, 'lâmina 17 e transcrição p. 34: a via mais comum',
    extra='<b>Em português</b><br>beta-2-microglobulina<br><br>Every class I molecule needs it to reach the membrane, so without it the whole display goes down',
    itens=['L17'],
    lacuna=L('o acervo tem a perda de MHC I como fato; nenhum card diz por qual via ela acontece')),
 au('nk-resgate', '<b>Losing class I</b> hides the cell from the cytotoxic T lymphocyte but <u>removes the brake</u> of the {{c1::natural killer}} cell',
    'V-pilar', B4, 'por que o escape não é gratuito', 17, 'transcrição p. 34: o professor emenda o resgate',
    extra="<b>Em português</b><br>natural killer = exterminadora natural<br><br>Class I is the NK cell's <b>off signal</b>: without it, it kills",
    itens=['F2p34'],
    lacuna=L('o AnKing tem a lógica missing self; falta pô-la como consequência direta do escape tumoral')),
 au('cd55-oncolitico', 'The <b>CD55</b> that shields the tumor from complement is also a <u>virus receptor</u>, so it lets an {{c1::oncolytic}} virus in',
    'A-aula', B4, 'o escape que vira porta de entrada', 17, 'lâmina 17: a seta vermelha para vírus oncolíticos',
    extra="<b>Em português</b><br>oncolytic = oncolítico<br><br>The clone's advantage becomes its weakness: the virus can carry genes that destroy the cell",
    itens=['L17'],
    lacuna=L('nenhum card liga CD55 a vírus oncolítico; é a aplicação que a lâmina destaca')),
 au('warburg-acidifica', 'In the <b>Warburg effect</b> the tumor ferments glucose even with oxygen, and the <u>acid</u> inhibits {{c1::NK cells}} and cytotoxic T cells',
    'V-pilar', B4, 'o escape metabólico', 18, 'lâmina 18: metabolismo como mecanismo de escape',
    extra='<b>Em português</b><br>NK = exterminadora natural<br><br>Acid also shifts the chemokines and the infiltrate, under HIF',
    itens=['L18'],
    lacuna=L('o AnKing tem o Warburg como metabolismo; nenhum card o trata como mecanismo de evasão')),
 au('pet-glicolise', 'The <b>PET scan</b> lights up a tumor because it runs on {{c1::glycolysis}}, and <u>inflammation</u> lights up for the same reason',
    'A-aula', B4, 'a leitura clínica do efeito Warburg', 18, 'transcrição p. 36: o professor liga o Warburg ao exame',
    extra='The tracer follows <b>glucose uptake</b>, not malignancy<br>That is why an inflamed node can look like tumor',
    itens=['L18'],
    lacuna=L('o acervo tem o PET como exame; falta o elo com o metabolismo que esta aula explica')),
 au('apoptose-resistencia', 'Even when the <b>cytotoxic cell</b> delivers its signal, the tumor survives through <u>relative resistance</u> to {{c1::apoptosis}}',
    'A-aula', B4, 'o último escape intrínseco', 18, 'lâmina 18: resistência (relativa) aumentada à apoptose',
    extra='<b>Em português</b><br>apoptosis = apoptose<br><br>The death order arrives and is not obeyed (Fas splicing is one way)',
    itens=['L18'],
    lacuna=L('o acervo tem evasão de apoptose como hallmark; falta situá-la no fim da cadeia efetora')),
 au('pobreza-antigenica', 'A tumor can be <b>antigenically poor</b>: few mutations and little class I leave it {{c1::invisible}} to the T cell',
    'A-aula', B4, 'o terceiro modo de falhar no início da resposta', 27, 'lâmina 27 e transcrição p. 54: a pobreza antigênica',
    extra='Nothing to present and no way to present it<br>Vaccines and <b>TLR agonists</b> try to fix exactly this',
    itens=['L27'],
    lacuna=L('o acervo não trata pobreza antigênica; é o item que falta para fechar o nível de início da resposta')),
 # ──────────────── B5 · escape pelo microambiente (lâminas 19-23; transcrição p. 36-46) ────────────────
 au('dendritica-induz-treg', 'Tumor-conditioned <b>dendritic cells</b> are inhibited and drive CD4 T cells toward the {{c1::regulatory}} fate instead of an effector response',
    'V-pilar', B5, 'a falha na apresentação de antígeno', 19, 'lâmina 19: o achado em câncer de mama',
    extra='<b>Em português</b><br>regulatory = reguladores<br><br>Patient cells induced <b>57%</b> Foxp3+ against 2% from controls: the tone tilts to tolerance' + IMG('pt81-dendritica.png', 660),
    itens=['L19'],
    lacuna=L('o acervo tem a dendrítica como ponte inata-adquirida; falta o que o tumor faz com ela')),
 au('cd83-soluvel', "Tumor <b>soluble CD83</b> <u>occupies the ligand</u> that the antigen-presenting cell's CD83 needs, on the naive {{c1::T lymphocyte}}",
    'A-aula', B5, 'como o tumor trava a expansão clonal', 20, 'lâmina 20: o exemplo do CD83 solúvel',
    extra='<b>Em português</b><br>naive T lymphocyte = linfócito T virgem<br><br>Without that <b>costimulatory</b> signal the clone does not expand' + IMG('pt81-cd83.png'),
    itens=['L20'],
    lacuna=L('nenhum card do acervo traz o CD83 solúvel nem o mecanismo de isca molecular')),
 au('recirculacao-adesao', 'Tumor <b>VEGF</b> disturbs the endothelial adhesion molecules {{c1::ICAM-1}} and {{c1::VCAM-1}}, so the effector lymphocyte is <u>not drawn into</u> the tumor',
    'A-aula', B5, 'a perturbação da recirculação', 21, 'lâmina 21: a alteração vascular como escape',
    extra='VEGF is vascular endothelial growth factor<br>These molecules are the <b>handholds</b> the lymphocyte needs to stop and cross' + IMG('pt81-recirculacao.png'),
    itens=['L21'],
    lacuna=L('o AnKing tem o rolamento e a diapedese; falta o uso disso como mecanismo de evasão tumoral')),
 au('pdl1-porta', 'Even a lymphocyte that gets in meets <b>PD-L1</b> on the tumor cell, which binds the {{c1::PD-1}} of the <u>effector T cell</u> and shuts it down',
    'V-pilar', B5, 'o freio que espera o linfócito na porta', 21, 'lâmina 21 e prova P4 2017 Q1.5',
    extra='<b>Em português</b><br>PD-1 = receptor de morte programada 1<br><br>The brake hits a cell that <b>already recognized</b> the tumor',
    itens=['L21', 'P56q15'],
    lacuna=L('o acervo tem PD-1 na tolerância periférica; falta a dupla com o ligante do lado do tumor, como a prova cobra')),
 au('infiltrado-supressor', ORG('<b>Suppressive infiltrate</b>, cell by signal:<br><br>'
    '<u>Regulatory T cell</u>: {{c1::CTLA-4}}<br>'
    '<u>Myeloid suppressor</u>: {{c1::PD-L1}}<br>'
    '<u>M2 macrophage</u>: {{c2::cytokines}}<br>'
    '<u>Mast cell</u>: {{c2::PD-1}}'),
    'V-pilar', B5, 'o infiltrado que bloqueia a resposta efetora', 22, 'lâmina 22 e prova P4 2025 Q2.4, que pede três elementos com o papel de cada',
    extra='<b>Em português</b><br>cytokines = citocinas<br><br>M2 release IL-10, TGF-β and VEGF; the block comes from the <b>set</b>, not one molecule' + IMG('pt81-infiltrado.png'),
    itens=['L22', 'P60q24'],
    lacuna=L('o acervo tem Treg, MDSC e M2 em seções separadas; a prova cobra os três como um ambiente só')),
 au('treg-ganha-apc', "The <b>regulatory T cell</b>'s CTLA-4 binds B7 with <u>higher affinity</u> than CD28, so it {{c1::outcompetes}} the cytotoxic cell for the same dendritic cell",
    'V-pilar', B5, 'como a Treg desliga a resposta no lugar certo', 22, 'transcrição p. 44 e p. 56: a afinidade maior e a leitura do anti-CTLA-4',
    extra='In the regulatory cell CTLA-4 <b>makes it work</b>, it does not inhibit it<br>Anti-CTLA-4 may also deplete the Treg itself',
    itens=['L22', 'F2p44'],
    lacuna=L('o acervo tem CTLA-4 como freio do linfócito; falta a competição pela APC, que é o mecanismo da aula')),
 au('ido-mastocito', "The <b>mast cell</b>'s PD-1 meets PD-L1 on a <b>dendritic cell</b>, which then makes {{c1::IDO}} and <u>starves T cells of tryptophan</u>",
    'A-aula', B5, 'o elo entre mastócito e tolerância', 23, 'lâmina 23: o exemplo detalhado de célula supressora',
    extra='<b>Em português</b><br>IDO = indoleamina 2,3-dioxigenase<br><br>It also tilts the T cell toward the regulatory fate' + IMG('pt81-ido-mastocito.png'),
    itens=['L23'],
    lacuna=L('nenhum card do acervo traz IDO nem o mastócito intratumoral')),
 au('infiltrado-prognostico', 'In the colon, a <u>mast cell</u> infiltrate goes with a {{c1::worse}} course: what predicts is the <b>type</b> of leukocyte, not the number',
    'A-aula', B5, 'por que o infiltrado prediz o desfecho', 22, 'transcrição p. 44-46, retomando Galon',
    extra='The same count can mean opposite outcomes<br>Mast cells also teach the dendritic cell to suppress',
    itens=['F2p44'],
    lacuna=L('o acervo não liga composição do infiltrado a prognóstico, que é o fecho do bloco')),
 au('treg-beneficio', 'Mice unable to make regulatory T cells grow <u>smaller</u> tumors, which shows the neoplasm <b>takes advantage of</b> a {{c1::physiological}} brake it did not create',
    'A-aula', B5, 'o que o experimento das Treg mostra', 22, 'prova P3 2016 p. 12, com o gabarito comentado',
    extra='<b>Em português</b><br>physiological = fisiológico<br><br>The tumor does not <b>activate</b> the regulatory cell against the response: it profits from restraint already there',
    itens=['P49q12'],
    lacuna=L('o acervo tem Treg na autoimunidade; falta a leitura tumoral que a prova cobra')),
 # ──────────────── B6 · a virada terapêutica (lâminas 24-29; transcrição p. 52-58) ────────────────
 au('estimulo-cronico', 'A tumor that survives <b>elimination</b> keeps the response going <u>without ever winning</u>, and regulation is the normal answer to a stimulus that is {{c1::chronic}}',
    'A-aula', B6, 'como a evasão vira característica do câncer', 24, 'lâmina 24: a cronicidade como terreno da imunorregulação',
    extra='The brake was built for a response that <b>should have ended</b><br>The tumor inherits it without having created it',
    itens=['L24'],
    lacuna=L('o acervo não liga estímulo crônico a imunorregulação no contexto tumoral')),
 au('mudanca-de-alvo', 'The 2018 Nobel rewarded <u>not attacking the tumor</u> but inhibiting negative immune {{c1::regulation}}, which <b>frees</b> the lymphocyte already there',
    'V-pilar', B6, 'a virada que organiza a terapia moderna', 25, 'lâmina 25: Allison e Honjo',
    extra='Nothing new is added: the <b>brake</b> is taken off<br>So the response can be fast and also autoimmune',
    itens=['L25'],
    lacuna=L('o AnKing tem os inibidores de checkpoint como fármacos; falta o princípio que os une')),
 au('balanco-de-sinais', ORG('<b>T-cell</b> receptor and its ligand on the <b>APC</b>:<br><br>'
    '<u>CD28, CTLA-4</u>: {{c1::B7}}<br>'
    '<u>PD-1</u>: {{c1::PD-L1}}<br>'
    '<u>TIM-3</u>: {{c2::galectin 9}}<br>'
    '<u>TIGIT</u>: {{c2::CD155}}'),
    'A-aula', B6, 'cada receptor com o seu ligante', 26, 'lâmina 26: os pares dos dois lados da sinapse',
    extra='CD28 activates and CTLA-4 inhibits through the <b>same B7</b><br>What decides is the <b>sum</b> of signals' + IMG('pt81-balanco-sinais.png'),
    itens=['L26'],
    lacuna=L('o acervo tem CD28 e CTLA-4 separados; falta o par receptor-ligante que a lâmina organiza')),
 au('coestimulo-x-coinibicao', ORG('On the <b>T cell</b>, by direction:<br><br>'
    '<u>Activate</u>: CD28, ICOS, OX-40, {{c1::4-1BB}}<br>'
    '<u>Inhibit</u>: CTLA-4, PD-1, LAG-3, {{c1::TIGIT}}'),
    'A-aula', B6, 'os dois grupos de sinais da lâmina', 26, 'lâmina 26: onze receptores, divididos por efeito',
    extra='The tumor <b>raises</b> the inhibitory side and <b>lowers</b> the stimulatory one<br>GITR, TIM-3 and VISTA complete the list',
    itens=['L26'],
    lacuna=L('nenhum card do acervo reúne os coestimuladores e os coinibidores como dois grupos')),
 au('checkpoint-dois-pontos', 'Anti-<b>CTLA-4</b> acts where the T cell is <u>being activated</u> in the lymph node, while anti-<b>PD-1</b> acts where it already arrived, inside the {{c1::tumor}}',
    'A-aula', B6, 'por que há dois alvos e não um', 26, 'prova P4 2024 Q1.8, que compara os dois',
    extra='Same principle, <b>different stage</b>: start the response or keep it working<br>Anti-CTLA-4 may also hit the Treg inside the tumor',
    itens=['P59q18'],
    lacuna=L('o acervo trata os dois como a mesma classe; a prova cobra o que os separa')),
 au('niveis-e-estrategias', ORG('<b>Escape level</b> and what is tried against it:<br><br>'
    '<u>Presentation</u>: {{c1::vaccines}}<br>'
    '<u>Expansion</u>: {{c1::monoclonal antibodies}}'),
    'A-aula', B6, 'o mapa da terapia pelos dois primeiros níveis', 27, 'lâmina 27: as estratégias por nível do escape',
    extra='<b>Em português</b><br>monoclonal antibodies = anticorpos monoclonais<br><br>Each level of escape has <b>its own</b> point of attack' + IMG('pt81-niveis-escape.png'),
    itens=['L27'],
    lacuna=L('o acervo lista as terapias por classe de fármaco; a aula as organiza pelo mecanismo que corrigem')),
 au('niveis-baixos', ORG('<b>Lower levels</b> of escape and one attack each:<br><br>'
    '<u>Trafficking</u>: {{c1::anti-VEGF}}<br>'
    '<u>Effector block</u>: {{c1::CAR-T}}'),
    'A-aula', B6, 'os dois níveis mais baixos do escape', 28, 'lâmina 28: cada seta no seu nível',
    extra='<b>Em português</b><br>CAR-T = linfócito T com receptor de antígeno quimérico<br><br>Enzyme blockade and depleting regulatory cells sit at the <b>same level</b> as CAR-T' + IMG('pt81-recirculacao-terapia.png'),
    itens=['L28'],
    lacuna=L('o AnKing tem CAR-T como terapia; falta o nível do escape que ela ataca')),
 au('car-t-solido', 'CAR-T cured <u>B-cell lymphoma</u> by targeting {{c1::CD19}}, and has failed in solid tumors, perhaps because the cell cannot <b>find</b> them',
    'A-aula', B6, 'onde a CAR-T funciona e onde falha', 28, 'transcrição p. 56: o limite da terapia celular',
    extra='A ready-made receptor skips activation, but <b>not</b> the trafficking problem<br>Engineered NK cells are also a source of interferon gamma',
    itens=['L28'],
    lacuna=L('o acervo tem CAR-T sem o contraste entre tumor hematológico e sólido, que é o ponto da aula')),
 au('pulmao-mudou', 'Lung cancer never responded to immunotherapy until <b>checkpoint blockers</b> freed lymphocytes that were {{c1::already}} in the tumor',
    'A-aula', B6, 'o resultado clínico e o que ainda limita', 25, 'transcrição p. 52: o exemplo e a ressalva',
    extra='So the response can appear within weeks<br>The limit that remains is the <b>cost</b> of monoclonal antibodies',
    itens=['F2p52'],
    lacuna=L('nenhum card do acervo registra o impacto clínico nem a barreira de custo que o professor levanta')),
 au('quatro-estrategias', ORG('A tumor <b>escapes</b> by:<br><br>'
    '<u>Recognition</u>: {{c1::evading}} it<br>'
    '<u>Expansion</u>: {{c1::blocking}} it<br>'
    '<u>Response</u>: {{c2::diverting}} it<br>'
    '<u>Control</u>: {{c2::exploiting}} it'),
    'V-pilar', B6, 'o resumo final da aula', 29, 'lâmina 29 e transcrição p. 58: as quatro estratégias',
    extra='<b>Em português</b><br>evading = evitando<br><br>Each one is also a <b>point of attack</b> for immunotherapy',
    itens=['L29'],
    lacuna=L('nenhum card do acervo reúne as quatro estratégias; é o fecho que a aula dá')),
 au('heterogeneidade-peso', 'Blocking PD-L1 does nothing where the tumor shows it <u>by chance</u> and {{c1::never induced}} a response: each mechanism carries its own <b>weight</b> in each tumor',
    'V-pilar', B6, 'por que a terapia falha em parte dos doentes', 29, 'lâmina 29 e transcrição p. 58: tumor heterogêneo',
    extra='Not every mechanism is present in every tumor<br>First <b>induce</b> a response, then release the brake',
    itens=['L29'],
    lacuna=L('o acervo não trata heterogeneidade como explicação da falha terapêutica, que é o fecho clínico da aula')),
 # ──────────────── cards de prova e de vocabulário ────────────────
 au('antigeno-peptideo', 'Both cells show class I MHC, yet the <b>cytotoxic T cell</b> kills only the neoplastic one: it reads the <u>abnormal</u> {{c1::peptide}} loaded on it',
    'A-aula', B4, 'por que o CD8 poupa a célula normal', 17, 'prova P3 2015 Q2.5, com gabarito',
    extra='<b>Em português</b><br>peptide = peptídeo<br><br>The normal cell loads normal peptides on the same class I, so it is spared',
    itens=['P48q25', 'P50q10'],
    lacuna=L('o acervo tem apresentação em classe I; falta a leitura que a prova pede, de especificidade pelo peptídeo')),
 au('antigenos-tumorais', '<b>Alpha-fetoprotein and CEA</b> are normal embryo proteins that the tumor makes again in the adult: {{c1::oncofetal}} antigens',
    'A-aula', B4, 'de onde vem o antígeno tumoral', 17, 'palavras cruzadas da aula com gabarito, e Abbas',
    extra='The antigen need not be <b>new</b>: other sources are mutated genes, overexpressed proteins and oncogenic viruses',
    itens=['CR1', 'CR2', 'CR0', 'F71im'],
    lacuna=L('o acervo tem marcadores tumorais como exame; falta a classificação por origem que a aula e as cruzadas cobram')),
 # ──────────────── AnKing a serviço da aula (14 notas; decisão card a card em busca/varredura-anking.json) ────────────────
 sh(1791625422291, 'azul', B1, 'a dendrítica é o elo entre a resposta inata e a adquirida', 3,
    'cópia NEBLI viva: define a célula cuja falha abre o bloco do microambiente', itens=['L3']),
 sh(1793053714521, 'azul', B1, 'a NK mata por perforina e granzima', 4,
    'cópia NEBLI viva da UC03 Imunologia 08: a citotoxicidade que a lâmina 4 lista', itens=['L4']),
 sh(1792242116095, 'azul', B1, 'o CD16 da NK liga a porção Fc da IgG: é a ADCC', 4,
    'cópia NEBLI viva da UC03 Imunologia 22: a ADCC que a lâmina 4 nomeia', itens=['L4']),
 sh(1792242116770, 'azul', B1, 'CD16 e CD56 identificam a célula NK', 4,
    'cópia NEBLI viva da UC03 Imunologia 22: os marcadores da célula que faz a ADCC', itens=['L4']),
 sh(1792241988721, 'azul', B4, 'a mutação gera proteína anormal apresentada em MHC de classe I', 17,
    'cópia NEBLI viva: o antígeno que o CD8 enxerga, base de todo o bloco do escape', itens=['L17']),
 sh(1794420130280, 'azul', B4, 'o tumor escapa perdendo MHC de classe I ou alterando o receptor Fas', 17,
    'cópia NEBLI viva: os dois escapes intrínsecos que a lâmina 17 detalha', itens=['L17']),
 sh(1792242117388, 'azul', B4, 'a célula que perde classe I vira alvo da NK', 17,
    'cópia NEBLI viva: o resgate que o professor emenda logo depois do escape', itens=['F2p34']),
 sh(1793054287147, 'azul', B4, 'a NK é induzida a matar a célula sem MHC I', 17,
    'cópia NEBLI viva da UC03 Imunologia 22: a lógica do missing self, contrapartida do escape', itens=['F2p34']),
 sh(1794420130030, 'azul', B4, 'no efeito Warburg a célula troca fosforilação oxidativa por glicólise', 18,
    'cópia NEBLI viva: o hallmark que a lâmina 18 usa para explicar a acidificação', itens=['L18']),
 sh(1792166971792, 'azul', B5, 'a Treg carrega CD4 e CD25', 19,
    'cópia NEBLI viva: identifica a célula que a dendrítica inibida induz', itens=['L19']),
 sh(1791625432907, 'azul', B5, 'TGF-beta e IL-2 induzem Treg, e IL-6 inibe', 19,
    'cópia NEBLI viva: o caminho que o tumor usa para gerar regulação', itens=['L19']),
 ak('ak-treg-foxp3', 1487116967325, 'V-prova', B5, 'a Treg é identificada por CD3, CD4, CD25 e FOXP3', 22,
    'AnKing HY da seção do tema: a prova de 2025 cobra Treg FoxP3+ pelo nome', itens=['P60q24'],
    fields_override={'Text': _sem_destaque_na_lacuna(1487116967325)}),
 sh(1791625435108, 'azul', B5, 'a Treg mantém tolerância suprimindo efetores CD4 e CD8', 22,
    'cópia NEBLI viva: a célula central do infiltrado supressor da lâmina 22', itens=['L22']),
 sh(1791625435233, 'azul', B5, 'a Treg ativada produz IL-10, IL-35 e TGF-beta', 22,
    'cópia NEBLI viva: as citocinas que a lâmina 22 lista no bloqueio local', itens=['L22']),
]

REESCRITA_MOTIVOS['ak-treg-foxp3'] = {'Text': "negrito do AnKing retirado de dentro das lacunas (MODELOS-AUTORAL C1 e gate de forma); fora da lacuna o destaque original fica como está"}

for _nid in (1793053714521, 1792242116095, 1792242116770, 1793054287147, 1792241988721,
             1794420130280, 1792242117388, 1794420130030, 1792166971792, 1791625432907,
             1791625435108, 1791625435233, 1791625422291):
    for _campo in ("Text", "Extra"):
        REESCRITA_MOTIVOS.setdefault(f"sh-{_nid}", {})[_campo] = (
            "diferença herdada da cópia NEBLI já instalada na aula de origem (UC02 Histologia 05, UC03 Imunologia 08 e 22); "
            "esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags, preservando ID, histórico e marcas")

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
ESCOPO = {"objetivo": "entender por que o sistema imune, que reconhece e molda o tumor, falha no paciente com câncer",
          "centrais": [["núcleo da aula: a falha da vigilância e os mecanismos de escape", 'resposta-ou-tolerancia', 'estado-do-tecido', 'ferramentas-efetoras', 'burnet-vigilancia', 'shankaran-ifn', 'imunoedicao-fases', 'tres-conclusoes', 'sneaking-through', 'paralelismo-escape', 'escape-dois-grupos', 'perda-classe-i', 'nk-resgate', 'warburg-acidifica', 'dendritica-induz-treg', 'pdl1-porta', 'infiltrado-supressor', 'mudanca-de-alvo', 'ak-treg-foxp3', 'treg-ganha-apc', 'quatro-estrategias', 'heterogeneidade-peso']],
          "exemplos": ["L23", "L25"],
          "outras_aulas": ["agentes carcinogênicos (77 e 78)", "terapia pelo perfil molecular (76)", "angiogênese e metástase (82)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
