# Especificação — 77 Carcinógenos físicos e químicos (UC03 P4, Patologia; 19 lâminas). Pipeline v20: todo card aponta os itens da lista.json.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, _call


def _sem_destaque_na_lacuna(nid):
    """Gate de forma (MODELOS-AUTORAL C1): negrito, itálico e sublinhado não ficam dentro da lacuna.
    Tira as tags só de dentro de {{c::…}}; fora da lacuna o destaque do AnKing é preservado."""
    v = _call("notesInfo", notes=[nid])[0]["fields"]["Text"]["value"]
    def limpa(m):
        return "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|em|strong)>", "", m.group(2)) + "}}"
    return _re.sub(r"\{\{c(\d+)::(.*?)\}\}", limpa, v, flags=_re.S)


PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = ("Seções do tema percorridas inteiras e decididas card a card em busca/varredura-anking.json: FirstAid 04_Pathology::03_Neoplasia::10_Carcinogens "
                 "(e subseções), Pathoma 03_Neoplasia::02_Carcinogenesis::1_Important_Carcinogens e Physeo 09_Carcinogenesis.")
SECOES_DA_AULA = ["#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::10_Carcinogens",
                  "#AK_Step1_v12::#Pathoma::03_Neoplasia::02_Carcinogenesis::1_Important_Carcinogens"]
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt77-20261119a"
SHORT = "pt77"
LESSON = "2026-uc03-patologia-77-carcinogenos-fisicos-quimicos"
DECK = "NEBLI::UC03::P4::Patologia::77 Carcinógenos físicos e químicos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 19/11/2026"
MEDIA = {n: f"img/{n}" for n in (
 "pt77-experimento-grupos.png", "pt77-p450-ativacao.jpg", "pt77-ligacao-potencia.jpg", "pt77-lesoes-dna.jpg",
 "pt77-promocao-pkc.jpg", "pt77-latencia-naftilamina.jpg", "pt77-aflatoxina.jpg", "pt77-papel-carcinogeno.jpg",
 "pt77-fluxo-iniciador-promotor.png", "pt77-ionizante-esquema-completo.png", "pt77-pele-normal.jpg", "pt77-melanoma-1.jpg", "pt77-melanoma-2.jpg", "pt77-tireoide-1.jpg", "pt77-tireoide-4.jpg")}
BUSCA = ("Três caminhos (19/11/2026): seções de recurso do AnKing (busca/secoes, 316 seções listadas; decisão card a card em "
         "busca/varredura-anking.json); palavra-chave em AnKing e Referências Externas; significado em todos os acervos "
         "(busca/semantica.jsonl). ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'

B1, B2, B3, B4, B5, B6, B7 = "B1", "B2", "B3", "B4", "B5", "B6", "B7"
L = lambda t: ("busquei no AnKing (seções FirstAid 10_Carcinogens, Pathoma 1_Important_Carcinogens, Physeo 09_Carcinogenesis), "
               "nas Referências Externas e por significado em todos os acervos: " + t)

CARDS = [
 # ──────────────── B1 · o que é um agente carcinogênico e o que ele faz (lâmina 2) ────────────────
 au('papel-carcinogeno', 'A <b>carcinogen</b> reaches the DNA in one of two ways: it is already reactive and binds the DNA itself, or it is inert until the cell\'s own {{c1::enzymes}} turn it into a reactive form',
    'V-pilar', B1, 'as duas vias de ação de um carcinógeno', 2, 'abre a aula: a lâmina 2 resume o papel do carcinógeno',
    extra='That is why the same compound is harmless in a tissue that cannot activate it and carcinogenic in one that can.<br>Both routes end in the same place: damage to DNA.',
    itens=['L2', 'T2a'],
    lacuna=L('os cards definem carcinógeno e dizem que pró-carcinógenos são ativados pelo P450, mas nenhum põe as duas vias na mesma frente como a lâmina')),
 ak('ak-carcinogeno-define', 1517873523481, 'A-aula', B1, 'carcinógeno lesa o DNA da célula-tronco', 2,
    'AnKing que serve ao item da lâmina 2 (o que um carcinógeno faz)', itens=['L2', 'T2a']),
 au('mutacoes-tipos', 'DNA damage from a carcinogen shows up as a <b>point mutation</b>, a {{c1::translocation}} or a gene {{c1::amplification}}, and it only matters when it hits a gene that controls the cycle',
    'A-aula', B1, 'os tipos de mutação que o dano produz', 2, 'fala da lâmina 2: os danos e o que eles produzem',
    extra='The same break is harmless in a silent region and decisive in a proto-oncogene or a suppressor.<br>What follows is gain of cycle activity, loss of death or loss of cycle control.' + IMG('pt77-papel-carcinogeno.jpg'),
    itens=['T4a', 'L2'],
    lacuna=L('o acervo traz cada tipo de mutação em aulas de genética, nunca a cadeia dano do carcinógeno → tipo de mutação → perda de controle do ciclo')),
 sh(1791730467885, 'azul', B1, 'agente mutagênico ou genotóxico', 2,
    'cópia NEBLI viva da UC03 34 (genética bacteriana) que define o agente físico ou químico que altera o DNA', itens=['L2', 'T2a']),
 sh(1791730471233, 'rosa', B1, 'mutagênico em bactéria, potencialmente carcinogênico em humanos', 2,
    'cópia NEBLI viva da UC03 34: liga mutagênese a carcinogênese, que é a premissa desta aula', itens=['T2a']),
 sh(1794420132029, 'azul', B1, 'dano genético não letal no centro da carcinogênese', 2,
    'cópia NEBLI viva da aula 75 (biologia dos tumores): a mutação tem de ser não letal e herdada', itens=['T8c']),
 sh(1794420126352, 'azul', B1, 'as mutações acabam rompendo os sistemas reguladores', 2,
    'cópia NEBLI viva da aula 75, AnKing do próprio tema (Pathoma 1_Important_Carcinogens)', itens=['T4a']),

 # ──────────────── B2 · Pott, o experimento e as duas etapas (lâminas 3 a 6) ────────────────
 au('pott-escroto', 'Chimney sweeps climbed inside the flue, so <u>soot stayed pressed against the skin</u> of the scrotum, and in 1775 <b>Percival Pott</b> tied that exposure to their {{c1::scrotal cancer}}',
    'A-aula', B2, 'a primeira observação de carcinogênese química', 3, 'lâmina 3 e fala: a observação que fundou a carcinogênese química',
    extra='A single site of contact matching a single site of tumour is what pointed to an outside cause.<br>The chemical industry later showed the same pattern in dye and rubber workers.',
    itens=['L3', 'T6a'],
    lacuna=L('Pott aparece em nenhum card do acervo; os cards de carcinógenos começam direto nas substâncias')),
 au('experimento-ordem', 'In the mouse-skin experiment, tumours appeared <u>only</u> when the <b>initiator</b> came first and the <b>promoter</b> after it; the reverse order and either agent alone gave {{c1::no tumour}}',
    'V-prova', B2, 'o experimento que separou iniciação de promoção', 4, 'lâmina 4, a experiência que organiza a aula inteira',
    extra='The initiator leaves a mutation; the promoter only expands a cell that is already mutated.<br>A promoter on normal skin has nothing to expand.' + IMG('pt77-experimento-grupos.png'),
    itens=['L4', 'T8a', 'A62', 'X8'],
    lacuna=L('nenhum card do acervo reproduz o desenho experimental dos grupos, que é o que a prova cobra (P3 2016 questão 4)')),
 au('intervalo-nao-importa', 'Delaying the <b>promoter</b> by months after a single dose of initiator still gives a tumour, because the change the initiator leaves is {{c1::permanent}}',
    'V-pilar', B2, 'por que o intervalo entre os dois agentes não importa', 4, 'fala da lâmina 4 e Robbins p. 330',
    extra='The mutation is copied into every daughter cell, so it waits.<br>An initiator at 20 can still be promoted years later.',
    itens=['T8a', 'K330'],
    lacuna=L('o acervo não traz a memória da iniciação nem o grupo 3 do experimento')),
 au('iniciador-promotor-org', ORG('The two stages of <b>chemical carcinogenesis</b>, by what each one does:<br><br>Leaves <b>irreversible</b> damage in the DNA, one exposure is enough: {{c1::initiation}}<br>Raises <b>proliferation</b> of the already damaged cell, never touches DNA: {{c1::promotion}}<br>Has to be <b>repeated</b>, and fades if the exposures are spaced out: {{c1::promotion}}'),
    'V-pilar', B2, 'o contraste entre as duas etapas', 6, 'lâmina 6: o quadro que a prova cobra na associação de eventos',
    extra='Neither one alone makes a tumour: the initiator has nothing to expand it, the promoter has nothing to expand.<br>Many chemicals can play either part, depending on when they arrive.',
    itens=['L6', 'V10', 'R566', 'X4', 'X8'], organizador=True,
    lacuna=L('o acervo tem a classificação dos carcinógenos, nunca o par iniciador × promotor com os critérios de reversibilidade e alvo')),
 au('promocao-reversivel', 'Spacing the <b>promoter</b> far apart gave no tumour even in initiated skin, which shows that what the promoter does is {{c1::reversible}}',
    'A-aula', B2, 'a reversibilidade do efeito do promotor', 6, 'Robbins p. 331, grupo 6 do experimento',
    extra='The expanded clone shrinks back when the stimulus stops.<br>Only sustained proliferation lets new mutations pile up.',
    itens=['K331b'],
    lacuna=L('o grupo 6 do experimento de Robbins não aparece em nenhum card do acervo')),
 au('celula-iniciada-destino', 'After the <b>initiator</b> hits, the cell either repairs the DNA, dies, or keeps the change for good; only this third one, the {{c1::initiated cell}}, can be expanded by a promoter',
    'V-pilar', B2, 'os três destinos da célula lesada', 11, 'lâmina 11 e a fala: por que a maioria das exposições não dá tumor',
    extra='Repair and death remove most damaged cells, which is why exposure rarely ends in cancer.<br>Only a non-lethal, unrepaired change is inherited by the daughters.' + IMG('pt77-fluxo-iniciador-promotor.png'),
    itens=['L11', 'T8c', 'X1'],
    lacuna=L('nenhum card do acervo traz a bifurcação reparo / morte / alteração permanente que a lâmina desenha')),
 au('iniciacao-insuficiente', '<b>Initiated cells</b> appear all the time and mostly disappear: the <b>immune system</b> spots the <u>mutated protein</u>, or the cell simply gets {{c1::no proliferative stimulus}}',
    'A-aula', B2, 'por que a iniciação não basta', 6, 'fala da lâmina 6: o que acontece com a célula iniciada sem promotor',
    extra='The mutation stays, but a cell that does not divide never accumulates the rest.<br>This is why initiation alone is not enough for a tumour.',
    itens=['T12a'],
    lacuna=L('o acervo não discute o destino das células iniciadas sem promotor')),
 au('promotor-vs-oncogene', 'A <b>promoter</b> is an outside excess pushing an intact pathway, whereas a(n) {{c1::oncogene}} is a component of that pathway, inside the cell, already altered',
    'V-pilar', B2, 'promotor externo × oncogene da própria célula', 6, 'fala: a distinção que o professor insiste em separar',
    extra='With a promoter the gain of function belongs to the process, not to a gene.<br>A growth factor made by the cell itself, acting on the cell itself, is an oncogene, not a promoter.',
    itens=['T8b', 'T20b', 'T24d'],
    lacuna=L('o acervo define oncogene e proto-oncogene, mas nunca o separa do promotor externo')),
 au('promocao-acumula', 'Each division is a chance of error, so a <b>promoter</b> that multiplies an initiated cell multiplies the replications of a faulty genome and the {{c1::additional mutations}} that follow',
    'V-pilar', B2, 'por que a promoção acumula mutações', 5, 'lâmina 5 e fala: o elo entre proliferação e acúmulo',
    extra='The expanded clone also offers more targets for a new initiator.<br>Cell changes (anaplasia) and tissue changes (dysplasia) come out of this.',
    itens=['T10a', 'R568', 'R566'],
    lacuna=L('o acervo diz que as mutações se acumulam, nunca por que a proliferação é o que as produz')),
 au('ordem-define-papel', 'The same <b>chemical</b> can act as <b>initiator</b> or as <b>promoter</b>: what decides is {{c1::the order}} in which the exposures happen',
    'A-aula', B2, 'o papel depende do momento, não da substância', 6, 'fala da lâmina 6',
    extra='A promoter arriving before any initiated cell exists causes nothing.<br>This is why the experiment had to test both orders.',
    itens=['T10b'],
    lacuna=L('nenhum card do acervo trata o papel como função da ordem da exposição')),
 au('fixacao-replicacao', 'For the change to be inherited, the <b>damaged template</b> has to be copied, so <b>initiation</b> needs the altered cell to go through at least one {{c1::round of proliferation}}',
    'A-aula', B2, 'por que a lesão só vira mutação com replicação', 5, 'Robbins p. 332: a fixação da mutação',
    extra='Until the DNA is replicated, the lesion can still be repaired.<br>In quiet tissues the carcinogen itself supplies the stimulus, by killing cells and forcing regeneration.',
    itens=['K332c'],
    lacuna=L('o acervo não traz a exigência de um ciclo de replicação para fixar a mutação')),
 au('etapas-org', ORG('<b>Chemical carcinogenesis</b>, stage by stage:<br><br>DNA damage in one cell: {{c1::initiation}}<br>Proliferation, then <b>dysplasia</b> in the tissue: {{c1::promotion}}<br>Invasion and a visible tumour: {{c1::malignant transformation}}'),
    'A-aula', B2, 'as três etapas na ordem', 5, 'lâmina 5, o fio da aula',
    extra='Anaplasia is the change in the cell, dysplasia the change in the tissue architecture.<br>Each stage is the accumulated effect of the one before.',
    itens=['L5'], organizador=True,
    lacuna=L('o acervo tem displasia e anaplasia como conceitos soltos, sem a sequência da carcinogênese química')),
 au('prova-associar-fases', ORG('<b>Which stage</b> each event belongs to:<br><br>Polycyclic aromatic hydrocarbons and <b>metabolic activation</b>: {{c1::initiation}}<br>Permanent <b>DNA lesion</b>: {{c1::initiation}}<br><b>Hormones</b> and other non-mutagenic agents raising proliferation: {{c1::promotion}}'),
    'V-pilar', B2, 'gabarito da associação de eventos', 6, 'P3 2016 questão 4, cobrada exatamente nesse formato',
    extra='The marker of initiation is a permanent lesion in the DNA; of promotion, division without mutation.<br>Additional mutations pile up in the promotion phase.',
    itens=['P49', 'X8'], organizador=True,
    duplicacao_ok='ganho: o organizador das etapas cobra a definição de cada uma; este cobra a classificação de eventos concretos (hidrocarboneto, ativação metabólica, hormônio, agente não mutagênico), que é o formato literal da P3 2016',
    lacuna=L('a associação da prova não existe como card; os cards do acervo listam agentes, não as fases')),
 au('promotores-exemplos-org', ORG('<b>Promoters</b> people meet outside the laboratory:<br><br>Reflux keeping the oesophagus inflamed: {{c1::chronic inflammation}}<br>Excess of a hormone on the endometrium: {{c1::oestrogen}}<br>The croton oil of the classic experiment: {{c1::phorbol ester}}'),
    'A-aula', B2, 'promotores reais, fora do experimento', 10, 'palavras cruzadas da aula (campos 12V, 20H) e lâmina 10',
    extra='None of them damages DNA: all three raise division in tissue that may already hold an initiated cell.<br>The phorbol ester of croton oil acts straight on protein kinase C.',
    itens=['X6'], organizador=True,
    lacuna=L('o acervo traz estrogênio e inflamação crônica como fatores de doença, nunca reunidos como promotores')),

 # ──────────────── B3 · mecanismo da iniciação e da promoção (lâminas 7 a 11) ────────────────
 au('eletrofilo', 'Every chemical <b>initiator</b> is an electrophile, short of electrons, and that is why it attacks the <u>electron-rich</u> sites of the DNA, staying attached as a(n) {{c1::adduct}}',
    'V-pilar', B3, 'por que o iniciador se liga ao DNA', 7, 'lâmina 7 e Robbins p. 331: a natureza química da iniciação',
    extra='Proteins and RNA are hit too, but only DNA damage is inherited.<br>The adduct blocks the base from pairing properly.',
    itens=['L7', 'T14a', 'K331'],
    lacuna=L('o acervo cita adutos no card dos hidrocarbonetos, sem explicar a natureza eletrofílica que os produz')),
 ak('ak-p450-ativa', 1525561591368, 'V-pilar', B3, 'pró-carcinógeno ativado pelo citocromo P450', 7,
    'AnKing do próprio tema para o item central da lâmina 7 (ativação metabólica)', itens=['L7', 'X2']),
 au('p450-cadeia', 'In the <b>cytochrome P450</b>, the inert compound binds, iron is reduced, oxygen comes in and the substance leaves {{c1::hydroxylated}}, now reactive enough to bind DNA',
    'V-pilar', B3, 'a cadeia da ativação metabólica', 7, 'lâmina 7, fala e apostila: a reação passo a passo',
    extra='The liver oxidises the compound in order to excrete it, and the intermediate of that reaction is the electrophile.<br>The damage is a by-product of detoxification.' + IMG('pt77-p450-ativacao.jpg'),
    itens=['L7', 'T18a', 'A63', 'X2'],
    lacuna=L('o AnKing diz que o P450 ativa pró-carcinógenos; nenhum card percorre a reação que a lâmina desenha')),
 au('p450-polimorfismo', 'Because the <b>P450 genes</b> are <u>polymorphic</u>, the same exposure yields different amounts of active carcinogen, so what each person really runs depends on their balance between activation and {{c1::detoxification}}',
    'A-aula', B3, 'por que a mesma exposição dá riscos diferentes', 7, 'apostila p. 63 e Robbins p. 332',
    extra='People with a highly inducible CYP1A1 who smoke little still carry about sevenfold the lung cancer risk of smokers without it.<br>Age, sex and nutrition shift the same balance.',
    itens=['K332', 'A63'],
    lacuna=L('o acervo não traz o polimorfismo do P450 nem o equilíbrio ativação/destoxificação')),
 au('ligacao-potencia', 'Across the hydrocarbons of the lecture graph, the amount <b>bound to DNA</b> per mole rises together with carcinogenic <b>potency</b>: naphthalene binds almost none, {{c1::DMBA}} binds the most',
    'A-aula', B3, 'a relação entre ligação ao DNA e potência', 8, 'lâmina 8: o gráfico que mede a potência',
    extra='Potency is not an abstract property: it counts how many permanent lesions the agent leaves.<br>This is the chemical basis of the exposure-dependence of the process.' + IMG('pt77-ligacao-potencia.jpg'),
    itens=['L8'],
    lacuna=L('o gráfico de ligação × potência não tem equivalente no acervo')),
 au('lesoes-dna-org', ORG('What a <b>carcinogen</b> leaves in the DNA:<br><br>Two strands tied to each other: {{c1::crosslink}}<br>Two neighbouring bases tied together: {{c1::dimer}}<br>A chemical group stuck on a base: {{c1::adduct}}'),
    'V-pilar', B3, 'os tipos de lesão no DNA', 9, 'lâmina 9 e apostila p. 62: a lista que a prova cobra',
    extra='Single and double strand breaks, hydroxylated bases and missing bases complete the picture.<br>Each one blocks reading or faithful copying of the sequence.' + IMG('pt77-lesoes-dna.jpg'),
    itens=['L9', 'A62b'], organizador=True,
    lacuna=L('o acervo tem dímero e aduto em cards separados de reparo; nenhum reúne as lesões como a lâmina')),
 au('crosslink-por-que', 'A <b>crosslink</b> ties the two strands to each other, so the double helix cannot be opened, and the cell can neither {{c1::transcribe}} nor {{c1::replicate}} that stretch',
    'A-aula', B3, 'por que a ligação cruzada é grave', 9, 'fala da lâmina 9',
    extra='Alkylating agents are the classic source of crosslinks.<br>A lesion that stops the fork is also a lesion that invites error-prone repair.',
    itens=['T16a', 'L9'],
    lacuna=L('nenhum card do acervo explica o efeito do crosslink sobre transcrição e replicação')),
 au('quebra-reparo-erro', 'A <b>strand break</b> produces mutation in the <u>repair itself</u>: joining the loose ends is fast but <b>blind</b>, so bases are lost or the wrong fragments are {{c1::joined together}}',
    'A-aula', B3, 'por que a quebra gera mutação na reconstrução', 9, 'fala da lâmina 9',
    extra='End joining trades fidelity for speed, since an unjoined break kills the cell.<br>Homologous recombination is faithful, but needs a sister chromatid nearby.',
    itens=['T16b'],
    lacuna=L('o acervo tem as vias de reparo; nenhum card diz que a própria religação é a fonte da mutação')),
 sh(1792241903896, 'azul', B3, 'reparo das quebras de fita dupla', 9,
    'cópia NEBLI viva da UC02 BM01: as vias que religam a quebra causada por radiação ionizante', itens=['T16b', 'L15']),
 au('promocao-pkc', 'The <b>promoter</b> never touches the DNA: it binds a receptor, a membrane <b>lipase</b> releases {{c1::diacylglycerol}}, and that switches on the kinase that drives division, {{c1::PKC}}',
    'V-pilar', B3, 'o mecanismo da promoção', 10, 'lâmina 10 e fala: a via que a aula desenha inteira',
    extra='PKC is protein kinase C, switched on by diacylglycerol released from membrane PIP2 by phospholipase C.<br>Phorbol esters, the promoters of the experiment, imitate diacylglycerol and reach the kinase straight away, which phosphorylates cyclin and raises division without any mutation.' + IMG('pt77-promocao-pkc.jpg'),
    itens=['L10', 'T20a', 'A63b'],
    lacuna=L('o acervo tem a via PLC-DAG-PKC na fisiologia da sinalização, nunca como mecanismo de promoção tumoral')),
 au('promotor-agonista', 'A <b>promoter</b> gets into the proliferation pathway by one of two doors: imitating the ligand at the <b>receptor</b>, or crossing the membrane and activating {{c1::PKC}} directly',
    'A-aula', B3, 'as duas portas do promotor', 10, 'apostila p. 63: as duas formas descritas',
    extra='PKC is protein kinase C, the kinase that carries the signal on to the cycle.<br>Either way the pathway itself is intact: what is abnormal is the amount of signal, and nothing in the genetic material changes.',
    itens=['A63b'],
    lacuna=L('o acervo não separa as duas formas de ação do promotor')),

 # ──────────────── B4 · princípios da carcinogênese química (lâmina 12) ────────────────
 au('principios-org', ORG('Principles of <b>chemical carcinogenesis</b>:<br><br>More agent, more binding to DNA: {{c1::dose dependence}}<br>Years between exposure and tumour: {{c1::time of development}}<br>Some tissues far more affected than others: {{c1::organ specificity}}'),
    'V-pilar', B4, 'os três princípios', 12, 'lâmina 12: os três princípios que a aula nomeia',
    extra='Each one follows from the mechanism: binding is proportional to exposure, mutations take time to pile up, and organs differ in metabolism and turnover.<br>The three are asked together.',
    itens=['L12', 'R566'], organizador=True,
    lacuna=L('o acervo não traz os princípios da carcinogênese química reunidos')),
 au('exposicao-proporcional', 'The <b>amount of agent</b> reaching the tissue decides how many <b>DNA lesions</b> are formed, so the greater the exposure the greater the chance that one of them {{c1::escapes repair}}',
    'A-aula', B4, 'por que a carcinogênese é proporcional à exposição', 12, 'fala da lâmina 12 e resumo de veterano p. 567',
    extra='Some compounds only become carcinogenic above a certain exposure.<br>Repair capacity is finite, so what matters is lesions formed against lesions corrected.',
    itens=['T24a', 'R567'],
    lacuna=L('o acervo não traz a relação entre grau de exposição e potencial carcinogênico')),
 au('tempo-latencia', 'In the <b>bladder cancer</b> curves of the lecture, what separates the groups is <u>how long the exposure lasted</u>: under <b>two years</b> barely raises the rate, over {{c1::five years}} takes it near 90%',
    'A-aula', B4, 'o tempo de desenvolvimento', 12, 'gráfico da lâmina 12 (2-naftilamina)',
    extra='Between exposure and tumour lie the metabolism of the agent and the mutations that must still accumulate.<br>This is why occupational cancers appear decades later.' + IMG('pt77-latencia-naftilamina.jpg'),
    itens=['T24c', 'L12'],
    lacuna=L('o gráfico de latência da 2-naftilamina não existe no acervo')),
 ak('ak-naftilamina', 1517858420628, 'A-aula', B4, '2-naftilamina do cigarro e carcinoma urotelial', 12,
    'AnKing do tema que nomeia o agente do gráfico de latência da lâmina', itens=['T24c', 'L13'],
    text='<b>2-naphthylamine</b> is a carcinogenic aromatic amine found in {{c2::cigarette smoke}} associated with {{c1::urothelial carcinoma::cancer type}} of the bladder'),
 au('especificidade-orgao', 'Organ specificity has two reasons: the organ where the agent is <b>activated</b>, and how much that tissue {{c1::proliferates}}',
    'A-aula', B4, 'por que alguns órgãos adoecem mais', 12, 'fala da lâmina 12',
    extra='The liver activates most chemical carcinogens, so it sees many of them.<br>A tissue that divides often fixes the mutation without needing an outside promoter.',
    itens=['T24c', 'L12'],
    lacuna=L('o acervo associa agente e órgão, sem dizer por que aquele órgão')),
 au('alcool-condicao', '<b>Alcohol</b> does not change the DNA sequence: it kills hepatocytes, and the repair that follows brings the growth factors, so it creates the <u>condition</u> rather than acting as a(n) {{c1::initiator}}',
    'A-aula', B4, 'por que o álcool não é carcinógeno por si', 12, 'fala da lâmina 12: o exemplo que o professor usa para separar causa de condição',
    extra='Not every person with cirrhosis develops cancer, which is what the lecture takes as the proof.<br>Its metabolite still forms DNA adducts, so books do list ethanol among carcinogens.',
    itens=['T24b'],
    lacuna=L('o acervo lista o etanol como carcinógeno, sem a distinção entre causar e criar condição que a aula faz')),
 ak('ak-etanol-mecanismo', 1496158768405, 'R-detalhe', B4, 'os mecanismos carcinogênicos do etanol', 12,
    'AnKing do tema que dá o mecanismo molecular que a aula não detalha (aduto do metabólito)', itens=['T24b']),
 au('iniciador-que-dispensa-promotor', 'An initiator that lands on a <b>proto-oncogene</b> and leaves it overexpressed almost dispenses with a promoter, because the cell now supplies its own {{c1::proliferative stimulus}}',
    'A-aula', B4, 'quando a iniciação já traz a promoção junto', 12, 'fala da lâmina 12',
    extra='The outside agent is still the carcinogen; the oncogene is the cell\'s own gene it damaged.<br>This is the overlap between this lecture and the one on oncogenes.',
    itens=['T24d'],
    lacuna=L('o acervo não discute o iniciador que dispensa promoção')),
 au('inibir-reparo', 'A substance can be <b>carcinogenic without mutating anything</b>, simply by <u>blocking the repair machinery</u>: the spontaneous lesions of every day then stop being {{c1::corrected}}',
    'A-aula', B4, 'a segunda via de um carcinógeno', 12, 'resumo de veterano p. 565 e apostila p. 62',
    extra='Arsenic works this way, by disabling the zinc fingers of excision repair enzymes.<br>The result is the same as mutating: lesions accumulate.',
    itens=['R565'],
    lacuna=L('o acervo traz o mecanismo do arsênio, nunca o princípio de que inibir o reparo basta para ser carcinógeno')),

 # ──────────────── B5 · classes de carcinógeno químico (lâminas 13 e 14) ────────────────
 au('classes-org', ORG('<b>Chemical carcinogens</b>, by the need for activation:<br><br>Already electrophilic on arrival, as alkylating agents: {{c1::direct-acting}}<br>Inert until the P450 works on them: {{c1::pro-carcinogens}}<br>Polycyclic hydrocarbons, aromatic amines and aflatoxin belong to the: {{c1::pro-carcinogens}}'),
    'V-pilar', B5, 'as duas classes de carcinógeno químico', 13, 'lâmina 13: a classificação que a aula dá',
    extra='Occupational metals and dusts complete the list: <b>nickel</b>, <b>chromium</b>, <b>beryllium</b> and <b>silica</b>, all tied to lung carcinoma.<br>Because activation is the dividing line, the pro-carcinogens are the ones whose risk changes from person to person.',
    itens=['L13', 'X2', 'K330b', 'X8'], organizador=True,
    lacuna=L('o acervo lista os agentes um a um; a divisão direto × pró-carcinógeno só aparece na tabela do livro, sem card')),
 ak('ak-alquilante-leucemia', 1496158653922, 'A-aula', B5, 'alquilantes e leucemia/linfoma', 13,
    'AnKing do tema para o carcinógeno de ação direta da lâmina', itens=['L13', 'T26a']),
 au('ciclofosfamida-paradoxo', '<b>Cyclophosphamide</b> is used <u>against</u> the tumour exactly because it binds DNA heavily, and that same binding initiates carcinogenesis in the normal cells that {{c1::survive}}',
    'A-aula', B5, 'o paradoxo do alquilante', 13, 'fala da lâmina 13',
    extra='A second tumour, often an acute myeloid leukaemia, can follow years later.<br>It is the argument the lecture gives for moving towards targeted agents.',
    itens=['T26a'],
    lacuna=L('o acervo diz que alquilantes causam leucemia; nenhum card explica o paradoxo do mesmo mecanismo que cura e inicia')),
 ak('ak-hpa-aduto', 1517858315146, 'V-pilar', B5, 'hidrocarbonetos policíclicos e adutos de DNA', 13,
    'AnKing do tema para o principal pró-carcinógeno da aula', itens=['L13', 'T14a', 'X3']),
 ak('ak-tabaco-canceres', 1496158953317, 'A-aula', B5, 'fumaça de cigarro e os tumores que ela produz', 13,
    'AnKing do tema: a fumaça é a fonte do benzopireno que a cruzada cobra', itens=['X3']),
 ak('ak-benzidina', 1517859331859, 'A-aula', B5, 'benzidina dos corantes e carcinoma urotelial', 13,
    'AnKing do tema para a amina aromática que a lâmina nomeia', itens=['L13', 'X3'],
    text='<b>Benzidine </b>is a carcinogenic aromatic amine found in <u>{{c2::textile dyes}}</u> associated with {{c1::urothelial carcinoma::type of cancer}} of the bladder'),
 ak('ak-nitrosamina', 1482276145668, 'A-aula', B5, 'nitrosaminas e carcinoma gástrico intestinal', 13,
    'AnKing do tema para o subproduto que a cruzada da aula cobra', itens=['X6']),
 ak('ak-angiossarcoma', 1486591265100, 'A-aula', B5, 'angiossarcoma hepático por arsênio e cloreto de vinila', 13,
    'AnKing do tema para o cloreto de vinila, nomeado na lâmina', itens=['L13']),
 ak('ak-arsenio', 1496158799500, 'R-detalhe', B5, 'arsênio e seus tumores', 13,
    'AnKing do tema, agente da mesma tabela de carcinógenos químicos', itens=['L13']),
 ak('ak-asbesto', 1496158881088, 'V-hy', B5, 'asbesto, carcinoma broncogênico e mesotelioma', 13,
    'AnKing do tema (HY 1) para a tabela de carcinógenos químicos da aula', itens=['L13'],
    extra_add='Bronchogenic carcinoma is the more frequent of the two.'),
 ak('ak-asbesto-ocupacional', 1517780734419, 'R-detalhe', B5, 'onde a exposição ao asbesto acontece', 13,
    'AnKing do tema: exposição ocupacional, o fio que começa em Pott', itens=['L13', 'T6a']),

 # ── cards das faltas apontadas pelo revisor (19/11) ──
 au('benzopireno', 'The polycyclic hydrocarbon of <b>tobacco smoke</b> and air pollution that the P450 turns into an epoxide, which sticks to DNA as an adduct, is {{c1::benzo[a]pyrene}}',
    'V-prova', B5, 'o pró-carcinógeno nomeado pela aula e pela cruzada', 13, 'falta achada pelo revisor: a fala (p. 14 e 26) e a cruzada (16V) cobram o benzopireno e nenhum card o nomeava',
    extra='Epoxides are the active products of most hydrocarbons.<br>A highly inducible CYP1A1 raises the smoker\'s lung cancer risk about sevenfold.',
    itens=['T14a', 'X3', 'L13'],
    lacuna=L('o AnKing tem o card dos hidrocarbonetos formando adutos, mas nenhum card nomeia o benzopireno, que é o que a cruzada da aula cobra')),
 au('radioisotopo-iodo', '<b>Radioiodine</b> destroys thyroid tumor cells because only they take up iodine, but the share that stays in the blood reaches other organs and acts there as an {{c1::initiator}}',
    'A-aula', B6, 'o paradoxo do radioisótopo', 15, 'falta achada pelo revisor: a lâmina 15 lista radioisótopos e a fala detalha o iodo radioativo',
    extra='Same paradox as the alkylating agent: what kills the tumor also initiates cancer in cells that survive.<br>Radioisotope exposure is the lecture\'s example of thyroid carcinoma.',
    itens=['T30c', 'L15'],
    lacuna=L('o acervo traz radiação ionizante e carcinoma papilífero, nunca o paradoxo do iodo radioativo que a fala conta')),
 au('uv-padrao-exposicao', 'Among skin cancers, the one tied to <b>sunburn</b>, that is, to intense sun now and then rather than to a lifetime adding up, is {{c1::melanoma}}',
    'A-aula', B6, 'o padrão de exposição de cada câncer de pele', 16, 'falta achada pelo revisor: Robbins p. 333 separa os dois padrões e nenhum card dizia',
    extra='Squamous and basal cell carcinoma follow the lifetime total instead, which is why they are the cancers of outdoor work.<br>Fair skin with little melanin raises both.<br><br>',
    itens=['K333', 'L16'],
    lacuna=L('o acervo liga a radiação não ionizante aos três tumores, sem separar exposição cumulativa de intermitente')),
 au('metais-ocupacionais-org', ORG('<b>Occupational carcinogens</b> of the lung, besides asbestos:<br><br>Metals: {{c1::nickel}}, chromium and {{c1::beryllium}}<br>Mineral dust: {{c1::silica}}'),
    'R-detalhe', B5, 'os agentes ocupacionais de pulmão', 13, 'falta achada pelo revisor: os quatro agentes ficavam só em negrito no verso, sem lacuna',
    extra='All four are tied to lung carcinoma and reach the worker by inhalation.<br>They are the modern version of the occupational exposure Pott described.',
    itens=['L13'], organizador=True,
    lacuna=L('o AnKing tem um card por metal com a mesma resposta (pulmão); reuni-los num organizador é a regra de família de fatos paralelos (MODELOS-AUTORAL C4)')),
 sh(1792170502028, 'verde', B5, 'aflatoxina e carcinoma hepatocelular', 14,
    'cópia NEBLI viva da UC03 43 (fungos), AnKing do próprio tema desta aula', itens=['L14', 'T26b']),
 sh(1791557940256, 'verde', B5, 'como se entra em contato com a aflatoxina', 14,
    'cópia NEBLI viva da UC03 43: grão e castanha mal armazenados, o que a fala detalha', itens=['L14', 'T28a']),
 ak('ak-aflatoxina-codon249', 1517779391301, 'V-prova', B5, 'a assinatura da aflatoxina no TP53', 14,
    'AnKing do tema que traz a mutação característica, o que o livro usa como prova de causa', itens=['K332b', 'X3']),
 au('aspergillus-flavus', '<b>Aspergillus flavus</b> grows on groundnuts stored in heat and damp, so the toxin arrives already made in the {{c1::food}}, and control is done by testing the batch',
    'A-aula', B5, 'de onde vem a aflatoxina', 14, 'lâmina 14 e fala: o fungo, o clima e a fiscalização',
    extra='There is no contact or occupational route here, only ingestion.<br>Brazilian regulation sets a ceiling for aflatoxin in processed groundnut.' + IMG('pt77-aflatoxina.jpg'),
    itens=['L14', 'T28a'],
    lacuna=L('o AnKing diz que a exposição vem de grãos mal armazenados; nenhum card traz o clima, o fungo nomeado e a fiscalização do lote')),
 au('aflatoxina-nao-cirrotico', '<b>Aflatoxin</b> produces liver cancer <u>without cirrhosis</u>, because the damage is done straight to the hepatocyte DNA by the {{c1::activated metabolite}}, not by repeated regeneration',
    'A-aula', B5, 'por que a aflatoxina dispensa a cirrose', 14, 'fala da lâmina 14: a comparação que o professor faz',
    extra='In the cirrhotic liver the tumour grows out of continuous regeneration.<br>Here the initiator acts directly, which is why the signature mutation is always the same.',
    itens=['T26b'],
    lacuna=L('o acervo associa aflatoxina e carcinoma hepatocelular, sem a comparação com o fígado cirrótico')),

 # ──────────────── B6 · carcinogênese por radiação (lâminas 15 e 16) ────────────────
 au('ionizante-quebra', '<b>Ionizing radiation</b> does not bind the DNA, it <u>breaks</u> it, and the mutation comes from the random way the pieces are {{c1::put back together}}',
    'V-pilar', B6, 'o mecanismo da radiação ionizante', 15, 'lâmina 15 e fala: o que a radiação faz de diferente',
    extra='A cell that cannot survive the rearrangement simply dies, and that is harmless.<br>The danger is the cell that survives carrying a new arrangement.',
    itens=['L15', 'T30b', 'A64'],
    lacuna=L('o acervo traz radicais livres da radiação ionizante; nenhum card diz que o dano decisivo é a religação errada dos fragmentos')),
 sh(1792238914224, 'verde', B6, 'radiação ionizante e radicais hidroxila', 15,
    'cópia NEBLI viva da UC03 Radiologia 04, AnKing do próprio tema desta aula', itens=['L15']),
 sh(1792117369271, 'azul', B6, 'a radiação ionizante hidrolisa a água', 15,
    'cópia NEBLI viva da UC03 Radiologia 04: de onde vêm os radicais livres', itens=['L15']),
 sh(1792238911048, 'azul', B6, 'onde a exposição à radiação ionizante acontece', 15,
    'cópia NEBLI viva da UC03 Radiologia 04: acidente nuclear e radioterapia, os exemplos da fala', itens=['L15', 'T30c']),
 ak('ak-ionizante-tumores', 1496159700902, 'A-aula', B6, 'os tumores da radiação ionizante', 15,
    'AnKing do tema com os mesmos tumores da lâmina (leucemia e carcinoma papilífero de tireoide)', itens=['L15', 'X5']),
 au('tecido-labil', 'Radiation hurts <b>labile tissue</b> most: a cell that is already dividing copies the damaged template at once, so the lesion is fixed as a mutation {{c1::without any promoter}}',
    'V-pilar', B6, 'por que leucemia e tireoide', 15, 'fala da lâmina 15: a explicação do professor para os tumores típicos',
    extra='Marrow and thyroid divide; skin, bone and gut epithelium are more resistant to radiation-induced tumours.<br>The same reasoning explains why a quiescent tissue needs an outside promoter.',
    itens=['T30d', 'L15'],
    lacuna=L('o acervo não liga a proliferação do tecido à susceptibilidade à radiação')),
 au('hierarquia-radiacao', ORG('<b>Vulnerability to ionizing radiation</b>, from most to least:<br><br>First and with about seven years of latency: {{c1::myeloid leukaemias}}<br>Next, and only in the young: {{c1::thyroid}}<br>Relatively <b>resistant</b>, even lying in the beam: {{c1::the skin}}'),
    'A-aula', B6, 'a hierarquia de vulnerabilidade dos tecidos', 15, 'Robbins p. 333',
    extra='Bone and the gut epithelium are resistant too, while breast, lung and salivary glands sit in between.<br>The order follows how much each tissue divides, and the latency is the time the remaining mutations take.',
    itens=['K333b'], organizador=True,
    lacuna=L('a hierarquia de vulnerabilidade do Robbins não aparece em nenhum card do acervo')),
 au('dosimetro', 'The <b>X-ray worker</b> carries a <b>dosimeter</b> and is pulled out after accumulating exposure, because the damage adds up and the tissue needs time to {{c1::repair}}',
    'A-aula', B6, 'por que se mede a exposição do operador', 15, 'fala da lâmina 15 e resumo de veterano p. 569',
    extra='Radiation protection follows justification, optimisation and limitation.<br>The operator repeats the exposure many times a day, unlike the person being imaged.',
    itens=['T30c', 'R569'],
    lacuna=L('o acervo tem os princípios de radioproteção na radiologia, sem o porquê do afastamento para reparo')),
 sh(1792141771005, 'azul', B6, 'a radiação ionizante é cumulativa', 15,
    'cópia NEBLI viva da UC03 Radiologia 04: o caráter cumulativo que justifica o dosímetro', itens=['T30c']),
 sh(1792238914498, 'rosa', B6, 'efeito estocástico', 12,
    'cópia NEBLI viva da UC03 Radiologia 04: a probabilidade sobe com a exposição, não a gravidade', itens=['T24a']),
 au('temperatura-nao', '<b>Heat</b> almost never causes neoplasia: the injury is diffuse and the cell dies before it can be initiated, since the DNA is <u>more resistant</u> than the cell\'s {{c1::proteins}}',
    'A-aula', B6, 'por que a temperatura não é carcinogênica', 15, 'fala da lâmina 15: a comparação que o professor faz',
    extra='Carcinogenesis needs a pointed lesion in the DNA and a surviving cell.<br>Radiation is the physical agent that fulfils both.',
    itens=['T30a'],
    lacuna=L('nenhum card do acervo trata a temperatura como agente físico')),
 sh(1795105949460, 'verde', B6, 'radiação não ionizante e dímeros de pirimidina', 16,
    'cópia NEBLI viva da UC02 BM01, AnKing do próprio tema desta aula (HY 1)', itens=['L16', 'T32a', 'X1']),
 ak('ak-uv-tumores', 1496159819391, 'V-hy', B6, 'os tumores do ultravioleta', 16,
    'AnKing do tema com os mesmos exemplos da lâmina (basocelular, epidermoide e melanoma)', itens=['L16', 'X5']),
 au('dimero-polimerase', 'A <b>pyrimidine dimer</b> ties two neighbouring bases, deforming the strand so the polymerase cannot read the template and puts in the {{c1::wrong base}}',
    'V-prova', B6, 'por que o dímero gera mutação', 16, 'fala da lâmina 16 e gabaritos de P3 Sub 2015 e P4 2018',
    extra='Repair removes the dimers, but constant sun forms them faster than they are corrected, and the survivors are passed on.<br>This is the answer the exam asks for.',
    itens=['T32a', 'P55b', 'P57', 'X1'],
    lacuna=L('o AnKing diz que a radiação não ionizante gera dímeros; nenhum card explica por que o dímero vira mutação')),
 au('uvb-por-que', 'Of the three ultraviolet bands, {{c1::UVC}} is the most mutagenic but is held back by the <b>ozone layer</b>, so the one that <b>reaches the skin</b> and causes the tumours is {{c1::UVB}}',
    'A-aula', B6, 'por que UVB e não UVC', 16, 'lâmina 16 e Robbins p. 333',
    extra='What causes cancer is not the most energetic ray, but the most energetic one that arrives.<br>UVA goes deeper but forms far fewer dimers.',
    itens=['K333', 'L16'],
    lacuna=L('o acervo não compara as três faixas de ultravioleta')),
 sh(1795105948137, 'azul', B6, 'até onde cada faixa de ultravioleta chega', 16,
    'cópia NEBLI viva da UC02 BM01: o UV-B para na epiderme, que é onde nascem esses tumores', itens=['L16']),
 sh(1791730470233, 'azul', B6, 'o reparo que corrige a lesão do UV', 16,
    'cópia NEBLI viva da UC02 BM01: reparo por excisão de nucleotídeos, a capacidade que a exposição supera', itens=['K333', 'P57']),
 sh(1791730470611, 'azul', B6, 'xeroderma pigmentoso', 16,
    'cópia NEBLI viva da UC02 BM01: a doença que prova a importância do reparo por excisão', itens=['K333']),
 au('ras-p53-uv', 'The mutations the sun leaves behind cluster in <b>ras</b> and <b>p53</b> because one is the accelerator and the other the {{c1::brake}} of the cell cycle',
    'A-aula', B6, 'por que ras e p53', 16, 'lâmina 16: os dois genes que a aula nomeia',
    extra='Damage in a gene with no role in the cycle changes nothing.<br>Actinic keratosis already carries the p53 mutation, before any tumour.',
    itens=['L16'],
    lacuna=L('o acervo tem ras e p53 na aula de oncogenes; nenhum card os liga às mutações do UV')),
 au('fotoprotecao', 'What reaches the keratinocyte nucleus is the fraction the skin fails to absorb, so <b>melanin</b> and <b>sunscreen</b> work by lowering the number of {{c1::dimers}} formed',
    'A-aula', B6, 'por que o tipo de pele e o protetor mudam o risco', 16, 'lâmina 16 e fala',
    extra='Reflection off snow or buildings adds to the direct exposure.<br>The effect is cumulative over a lifetime, like ionizing radiation.',
    itens=['T32b', 'L16'],
    lacuna=L('o acervo diz que a exposição solar é a fonte; nenhum card explica a fotoproteção pela contagem de dímeros')),

 # ──────────────── B7 · histologia dos tumores por radiação (lâminas 17 a 19) ────────────────
 au('melanoma-invasao', 'In the lecture slide of skin, what proves neoplasia is <u>topographic</u>: <b>epithelial cells</b> sit <b>below the epidermis</b>, next to vessels, which means the {{c1::basement membrane}} was crossed',
    'A-aula', B7, 'o critério de invasão na pele', 17, 'lâmina 17 e fala: como o professor lê a lâmina',
    extra='The dermal papillae lose their regular outline when the tumour pushes through.<br>Invasion, not atypia alone, is what separates malignant from in situ.' + IMG('pt77-melanoma-1.jpg'),
    itens=['L17', 'T38a'],
    lacuna=L('o acervo tem histologia de melanoma; nenhum card cobra o critério topográfico da lâmina da aula')),
 au('melanoma-pigmento', 'The brown in those cells is <b>melanin</b> they made themselves, not a stain, and it is what identifies the proliferation as {{c1::melanocytic}}',
    'A-aula', B7, 'o que o pigmento significa na lâmina', 17, 'fala da lâmina 17',
    extra='Immunohistochemistry would colour a target chosen by the pathologist; this pigment is the cell\'s own product.<br>Mitotic figures appear as basophilic, duplicated chromatin.' + IMG('pt77-melanoma-2.jpg'),
    itens=['T34a', 'L17'],
    lacuna=L('nenhum card do acervo separa pigmento próprio de marcação imuno-histoquímica')),
 au('amelanotico', 'Making melanin is a <b>differentiated</b> function, so an amelanotic melanoma is one that lost it along anaplasia, which marks a tumour that is {{c1::less differentiated}}',
    'A-aula', B7, 'o que significa o melanoma amelanótico', 17, 'fala da lâmina 17',
    extra='The cell drops the function to spend its programme elsewhere, guided by its mutations.<br>Less differentiation means a more aggressive course.',
    itens=['T38b'],
    lacuna=L('o acervo não traz o melanoma amelanótico')),
 au('pele-normal-camadas', 'Reading the skin slide starts from the normal: <b>basal</b> layer at the bottom, the {{c1::spinous}} layer above it and the {{c1::horny}} layer of keratin at the surface',
    'R-detalhe', B7, 'as camadas da pele como referência', 17, 'fala da lâmina 17 (pele normal)',
    extra='Only against this order does the disorganised block of cells look abnormal.<br>The basal layer is where the proliferating cells, and the melanocytes, live.',
    itens=['T36a'],
    lacuna=L('a histologia normal da pele está na UC02; nenhum card dela serve como referência de leitura desta lâmina')),
 au('tireoide-papilifero', 'In the <b>irradiated thyroid</b> the follicles give way to <u>finger-like projections</u> lined by tall epithelium: the {{c1::papillae}} that name the carcinoma',
    'A-aula', B7, 'como se reconhece o carcinoma papilífero', 18, 'lâmina 18 e fala',
    extra='The normal gland is round follicles lined by a flat, simple epithelium, so tall cells and a distorted lumen are already the departure.<br>The nucleus to cytoplasm ratio rises, and this is the tumour of Chernobyl and of the caesium accident in Goiânia.' + IMG('pt77-tireoide-1.jpg'),
    itens=['L18', 'T40a'],
    lacuna=L('o acervo tem o carcinoma papilífero na endocrinologia; nenhum card parte da lâmina da aula')),
 au('prova-colon-quimicos', 'Colon cancer is tied to <b>chemical</b> carcinogens, swallowed or formed by bacteria in the gut, and what raises the damage is how long they stay in <b>contact</b> with the {{c1::epithelium}}',
    'V-prova', B7, 'gabarito do cólon e dos carcinógenos químicos', 13, 'P3 2015 questão 2.8, com o comentário do gabarito',
    extra='Slower transit means longer contact, which is the link the exam draws with constipation.<br>Physical and biological agents have little part in this tumour.',
    itens=['P48'],
    lacuna=L('o acervo tem a via molecular do cólon; nenhum card traz o agente carcinogênico que a prova cobra')),
 au('prova-hpa-iniciador', 'In the exam answer, polycyclic hydrocarbons are <b>initiators</b>: metabolised in the P450, their products bind DNA and either switch on a proto-oncogene or {{c1::inactivate a suppressor}}',
    'V-prova', B7, 'gabarito do agente químico', 13, 'P3 Sub 2015 questão 4, gabarito literal',
    extra='The exam asks for one physical, one chemical and one biological agent, each with its mechanism.<br>For the physical one it expects sun, dimers and repair being overwhelmed.',
    itens=['P55a', 'P55b'],
    lacuna=L('o gabarito pede a cadeia inteira do HPA; o acervo só tem o passo do aduto')),
 au('hallmark-instabilidade', 'Among the <b>hallmarks of cancer</b>, radiation and chemical carcinogens are the external cause listed under {{c1::genomic instability}} and mutation',
    'A-aula', B7, 'onde os carcinógenos entram no mapa dos hallmarks', 2, 'gabarito da P4 2017 (questão 4.1)',
    extra='They are not a hallmark themselves: they are what produces the mutations the hallmarks come from.<br>The same answer key puts chronic infection under inflammation.',
    itens=['P56'],
    lacuna=L('o acervo tem os hallmarks um a um; nenhum card situa os carcinógenos dentro deles')),
]


# ── correções do revisor único (19/11), aplicadas pelo executor; cada uma tem `resolucao` em revisao.json ──
_REV = {
  'alcool-condicao': ("In the lecture's view, <b>alcohol</b> kills hepatocytes and the repair that follows brings growth factors, so it favors liver cancer by creating {{c1::cirrhosis}}, not by damaging DNA",
       'Not everyone with cirrhosis develops cancer, which is why the lecture calls alcohol neither initiator nor promoter.<br>Its metabolite acetaldehyde does form DNA adducts (see the ethanol card), so books still list ethanol as a carcinogen.<br><br>'),
  'amelanotico': ('A melanoma whose cells no longer produce their own <b>pigment</b>, a loss of differentiation that marks a more aggressive tumor, is called {{c1::amelanotic}}',
       'The cell drops the function to spend its programme elsewhere, guided by its mutations.<br>Less differentiation means a more aggressive course.<br><br>'),
  'aspergillus-flavus': ('<b>Aspergillus flavus</b> grows on groundnuts stored in heat and damp and makes the carcinogen {{c1::aflatoxin}}, so the toxin reaches the liver already made, in the food',
       'There is no contact or occupational route here, only ingestion, so control is done by testing each batch.<br>Brazilian regulation sets a ceiling for aflatoxin in processed groundnut.<br><img src="pt77-aflatoxina.jpg" style="width:100%;max-width:760px;height:auto"><br><br>'),
  'celula-iniciada-destino': ('After the <b>initiator</b> hits, the cell repairs the DNA, dies, or keeps the change for good: only the last, the {{c1::initiated cell}}, can be expanded by a promoter',
       'Repair and death remove most damaged cells, which is why exposure rarely ends in cancer.<br>Only a non-lethal, unrepaired change is inherited by the daughters.<br><img src="pt77-fluxo-iniciador-promotor.png" style="width:100%;max-width:760px;height:auto"><br><br>'),
  'ciclofosfamida-paradoxo': ('<b>Cyclophosphamide</b> is an {{c1::alkylating}} agent: it kills tumor cells <u>because</u> it binds their DNA heavily, but in the normal cells that survive the same binding can initiate a second tumor',
       'A second tumor, often an acute myeloid leukemia, can follow years later.<br>It is the argument the lecture gives for moving towards targeted agents.<br><br>'),
  'classes-org': ('<div data-nebli-organizacao="true"><b>Chemical carcinogens</b> by whether they need activation:<br><br>Bind DNA on arrival: {{c1::alkylating agents}}, such as cyclophosphamide<br>Need cytochrome P450 first: {{c1::polycyclic hydrocarbons}}, aromatic amines and {{c1::aflatoxin}}</div>',
       'Nickel, chromium, beryllium and silica are occupational lung carcinogens.<br>Because activation is the dividing line, only pro-carcinogens change risk from person to person.<br><br>'),
  'crosslink-por-que': ('A lesion that ties the two <b>DNA strands</b> to each other stops them from <b>separating</b>, so neither transcription nor replication can proceed: a {{c1::crosslink}}',
       'Alkylating agents are the classic source of crosslinks.<br>A lesion that stops the fork is also a lesion that invites error-prone repair.<br><br>'),
  'dimero-polimerase': ('<b>UVB</b> ties two neighboring pyrimidines into a {{c1::dimer}}, deforming the strand so the polymerase misreads the template and inserts the wrong base',
       'Repair removes the dimers, but constant sun forms them faster than they are corrected, and the survivors are passed on.<br>Mutations in the repair genes themselves make this worse.<br><br>'),
  'eletrofilo': ('Every chemical <b>initiator</b> is an electrophile, short of electrons, so it attacks the <u>electron-rich</u> sites of DNA and stays attached as an {{c1::adduct}}',
       'Proteins and RNA are hit too, but only DNA damage is inherited.<br>The adduct blocks the base from pairing properly.<br><br>'),
  'experimento-ordem': ('In the mouse-skin experiment, <b>croton oil</b> given <u>before</u> the hydrocarbon, or alone, produced {{c1::no tumor}}, because a promoter can only expand cells that are already mutated',
       'Groups 4 and 5 stayed free of tumors: promoter first, initiator after, or promoter alone.<br>The initiator leaves a mutation; a promoter on normal skin has nothing to expand.<br><img src="pt77-experimento-grupos.png" style="width:100%;max-width:760px;height:auto"><br><br>'),
  'fotoprotecao': ('<b>Melanin</b> and sunscreen absorb <u>ultraviolet</u> light before it reaches the keratinocyte nucleus, so they lower the number of pyrimidine {{c1::dimers}} formed',
       'Reflection off snow or buildings adds to the direct exposure.<br>The effect is cumulative over a lifetime, like ionizing radiation.<br><br>'),
  'hierarquia-radiacao': ('<div data-nebli-organizacao="true"><b>Vulnerability to ionizing radiation</b>, most to least:<br><br>Earliest, about 7 years of latency: {{c1::myeloid leukemias}}<br>Then, only in the young: {{c1::thyroid}}<br>Relatively <b>resistant</b>, with bone and the gut: {{c1::skin}}</div>',
       "Breast, lung and salivary glands sit in between.<br>This is Robbins' ranking, not an explanation; the lecture stresses labile tissue and still cites skin cancer after atomic explosions.<br><br>"),
  'inibir-reparo': ('A substance can be <b>carcinogenic without mutating anything</b> by blocking the {{c1::DNA repair}} machinery, so the spontaneous lesions of every day pile up',
       'Arsenic works this way, by disabling the zinc fingers of excision repair enzymes.<br>The result is the same as mutating: lesions accumulate.<br><br>'),
  'iniciacao-insuficiente': ('Most <b>initiated cells</b> never give a tumor: the immune system kills those that show the <u>mutated protein</u>, and the rest stay mutated but dormant, with {{c1::no proliferative stimulus}}',
       'The mutation stays, but a cell that does not divide never accumulates the rest.<br>This is why initiation alone is not enough for a tumor.<br><br>'),
  'iniciador-promotor-org': ('<div data-nebli-organizacao="true">The two stages of <b>chemical carcinogenesis</b>, by what each one does:<br><br>Leaves <b>irreversible</b> damage in the DNA: {{c1::initiation}}<br>Raises <b>proliferation</b> of the already damaged cell and never touches DNA: {{c1::promotion}}</div>',
       'Neither one alone makes a tumor: the initiator has nothing to expand it, the promoter has nothing to expand.<br>The promoter also has to be repeated and fades when spaced out (next card).<br>Many chemicals can play either part, depending on when they arrive.<br><br>'),
  'ionizante-quebra': ('Unlike chemicals, <b>ionizing radiation</b> does not leave adducts: it causes DNA {{c1::strand breaks}}, and the mutation comes from the random way the pieces are rejoined',
       'A cell that cannot survive the rearrangement simply dies, and that is harmless.<br>The danger is the cell that survives carrying a new arrangement.<br><img src="pt77-ionizante-esquema-completo.png" style="width:100%;max-width:760px;height:auto"><br><br>'),
  'ligacao-potencia': ('Among polycyclic hydrocarbons, the more of the carcinogen ends up <b>bound to DNA</b>, the higher its carcinogenic {{c1::potency}}',
       'In the lecture graph naphthalene binds almost none, while DMBA (dimethylbenz[a]anthracene) binds the most and is the most potent.<br>Potency counts how many permanent lesions the agent leaves, which is the chemical basis of dose dependence.<br><img src="pt77-ligacao-potencia.jpg" style="width:100%;max-width:760px;height:auto"><br><br>'),
  'melanoma-invasao': ('<img src="pt77-melanoma-1.jpg" style="width:100%;max-width:760px;height:auto"><br>In this <b>melanoma</b>, nests of pigmented tumor cells lie <u>among the collagen of the dermis</u>, which means the tumor already crossed the {{c1::basement membrane}}',
       'The dermal papillae lose their regular outline when the tumor pushes through.<br>Invasion, not atypia alone, is what separates malignant from in situ.<br><br>'),
  'melanoma-pigmento': ('<img src="pt77-melanoma-2.jpg" style="width:100%;max-width:760px;height:auto"><br>The <b>brown pigment</b> inside the tumor cells of this section is made by the <b>cells themselves</b>, not added by a stain: it is {{c1::melanin}}',
       "It marks the proliferation as melanocytic, so this is a melanoma.<br>Immunohistochemistry would color a target chosen by the pathologist; this pigment is the cell's own product.<br>The purple duplicated clumps are mitotic figures.<br><br>"),
  'mutacoes-tipos': ('DNA damage can change one base (<b>point mutation</b>), swap pieces between chromosomes ({{c1::translocation}}) or copy a gene many times ({{c1::amplification}})',
       'It only matters when it hits a gene that controls the cycle: the same break is harmless in a silent region and decisive in a proto-oncogene or a suppressor.<br>What follows is gain of cycle activity, loss of death or loss of cycle control.<br><img src="pt77-papel-carcinogeno.jpg" style="width:100%;max-width:760px;height:auto"><br><br>'),
  'ordem-define-papel': ('The same chemical acts as a <b>promoter</b> only when it reaches tissue that already holds {{c1::initiated cells}}, and does nothing on normal tissue',
       'That is why the experiment had to test both orders.<br>The same compound can be an initiator in one exposure and a promoter in another.<br><br>'),
  'p450-cadeia': ('In the <b>cytochrome P450</b> cycle, the inert compound binds, iron is reduced, oxygen comes in and the substance is released with a {{c1::hydroxyl}} group, now reactive enough to bind DNA',
       'The liver oxidizes the compound in order to excrete it, and the intermediate of that reaction is the electrophile.<br>The damage is a by-product of detoxification.<br><img src="pt77-p450-ativacao.jpg" style="width:100%;max-width:760px;height:auto"><br><br>'),
  'p450-polimorfismo': ('Because the genes of {{c1::cytochrome P450}} are <u>polymorphic</u>, the same exposure yields different amounts of <b>active carcinogen</b> in different people, so risk depends on activation versus detoxification',
       'People with a highly inducible CYP1A1 who smoke little still carry about sevenfold the lung cancer risk of smokers without it.<br>Age, sex and nutrition shift the same balance.<br><br>'),
  'papel-carcinogeno': ("A <b>carcinogen</b> either binds the DNA itself or is <u>inert until</u> the cell's own {{c1::enzymes}} turn it into a reactive form",
       'That is why the same compound is harmless in a tissue that cannot activate it and carcinogenic in one that can.<br>Both routes end in the same place: damage to DNA.<br><br>'),
  'pele-normal-camadas': ('<img src="pt77-pele-normal.jpg" style="width:100%;max-width:760px;height:auto"><br><b>Normal epidermis</b>, from the base up: basal layer, {{c1::spinous}} layer, granular layer and the <b>keratin-filled</b> {{c1::stratum corneum}}',
       'Only against this order does the disorganized block of tumor cells look abnormal.<br>The basal layer is where the proliferating cells, and the melanocytes, live.<br><br>'),
  'pott-escroto': ('The first chemical carcinogen was named in 1775, when {{c1::Percival Pott}} tied the <b>scrotal cancer</b> of chimney sweeps to the <u>soot</u> their work pressed against the skin',
       'Soot stayed pressed against the skin of the scrotum as they climbed the flue: one site of contact, one site of tumor, which pointed to an outside cause.<br>The chemical industry later showed the same pattern in dye and rubber workers.<br><br>'),
  'promocao-pkc': ('The <b>promoter</b> never touches the DNA: it binds a receptor, a membrane <b>lipase</b> releases {{c1::diacylglycerol}}, and that switches on the kinase that drives division, {{c1::PKC}}',
       'PKC, protein kinase C, is switched on by diacylglycerol released from membrane PIP2 by phospholipase C.<br>Phorbol esters, the promoters of the experiment, imitate diacylglycerol and reach the kinase straight away, which phosphorylates cyclin and raises division without any mutation.<br><img src="pt77-promocao-pkc.jpg" style="width:100%;max-width:760px;height:auto"><br><br>'),
  'promotor-agonista': ('A <b>promoter</b> can bypass the receptor: crossing the membrane, it activates {{c1::PKC}} directly, so its signal does not depend on the ligand',
       'PKC, protein kinase C, is the kinase that carries the signal on to the cycle.<br>Either way the pathway itself is intact: what is abnormal is the amount of signal, and nothing in the genetic material changes.<br><br>'),
  'promotor-vs-oncogene': ('A <b>promoter</b> is an <u>outside</u> excess pushing an intact pathway, whereas an {{c1::oncogene}} is a component of that pathway, inside the cell, already altered',
       'With a promoter the gain of function belongs to the process, not to a gene.<br>A growth factor made by the cell itself, acting on the cell itself, is an oncogene, not a promoter.<br><br>'),
  'promotores-exemplos-org': ('<div data-nebli-organizacao="true"><b>Promoters</b>, by example:<br><br>Reflux keeping the esophagus inflamed: {{c1::chronic inflammation}}<br>Excess of a hormone on the endometrium: {{c1::estrogen}}<br>Croton oil of the classic experiment: {{c1::phorbol ester}}</div>',
       'None of them damages DNA: all three raise division in tissue that may already hold an initiated cell.<br>The phorbol ester of croton oil acts straight on protein kinase C.<br><br>'),
  'prova-colon-quimicos': ('Colon cancer relates most to {{c1::chemical}} carcinogens, swallowed or made by gut bacteria, and <b>constipation</b> raises the risk by lengthening their contact with the epithelium',
       'The exam draws that link: slower transit means longer contact.<br>Physical and biological agents have little part in this tumor.<br><br>'),
  'prova-hpa-iniciador': ('<b>Polycyclic hydrocarbons</b>, once activated by cytochrome P450, bind DNA and hit the genes that control the cycle, switching on a proto-oncogene or inactivating a {{c1::tumor suppressor}}',
       'That is why they are initiators.<br>The exam asks for one physical, one chemical and one biological agent, each with its mechanism; for the physical one it expects sun, dimers and repair being overwhelmed.<br><br>'),
  'quebra-reparo-erro': ('A <b>strand break</b> produces mutation in the <u>repair itself</u>: pieces rejoined without a template, by {{c1::end joining}}, can lose bases or link fragments that were never neighbors',
       'End joining trades fidelity for speed, since an unjoined break kills the cell.<br>Homologous recombination is faithful, but needs a sister chromatid nearby.<br><br>'),
  'ras-p53-uv': ('Sun-induced mutations cluster in <b>ras</b>, a proto-oncogene that is switched on, and in {{c1::p53}}, a tumor suppressor that is lost, because both control the cell cycle',
       'Damage in a gene with no role in the cycle changes nothing.<br>Actinic keratosis already carries the p53 mutation, before any tumor.<br><br>'),
  'tecido-labil': ('Radiation causes tumors most readily in {{c1::labile}} tissue: its cells are <b>already dividing</b>, so they copy the <b>damaged template</b> at once and fix the mutation without an outside promoter',
       "Bone marrow (leukemia) and skin are the lecture's examples after atomic explosions.<br>A quiescent tissue instead needs an outside promoter to push the damaged cell into division.<br><br>"),
  'tempo-latencia': ('Workers exposed to <b>2-naphthylamine</b> for over {{c1::five years}} reach about 90% bladder cancer, versus under 15% when exposure lasted <u>under two years</u>',
       'Duration of exposure sets the cumulative dose.<br>Between exposure and tumor lie the metabolism of the agent and the mutations that must still accumulate, so occupational cancers appear decades later.<br><img src="pt77-latencia-naftilamina.jpg" style="width:100%;max-width:760px;height:auto"><br><br>'),
  'tireoide-papilifero': ('<img src="pt77-tireoide-1.jpg" style="width:100%;max-width:760px;height:auto"><br>This <b>thyroid tumor</b>, typical after <b>radiation</b> exposure, is a {{c1::papillary}} carcinoma',
       'Tall epithelium is folded into finger-like papillae, with a distorted lumen and a high nucleus-to-cytoplasm ratio.<br>The normal gland is round follicles lined by a flat, simple epithelium.<br>It is the tumor of Chernobyl and of the cesium accident in Goiânia.<br><br>'),
  'uvb-por-que': ('Of the ultraviolet bands, {{c1::UVC}} is the most mutagenic but the <b>ozone layer</b> stops it, so the band that <b>reaches the skin</b> and causes tumors is {{c1::UVB}}',
       'What causes cancer is not the most energetic ray, but the most energetic one that arrives.<br>UVA goes deeper but forms far fewer dimers.<br><br>'),
}
for _c in CARDS:
    if _c['key'] in _REV:
        _f, _v = _REV[_c['key']]
        if _f: _c['text'] = _f
        if _v: _c['extra'] = _v

for _c in CARDS:
    if _c["kind"] == "text" and "text" not in _c:
        _novo = _sem_destaque_na_lacuna(_c["src"])
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = ("negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, "
                                                               "MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está")
for _nid in (1794420126352, 1792241903896, 1792170502028, 1791557940256, 1792238914224, 1792117369271, 1795105949460,
             1791730470233, 1791730470611, 1792238911048, 1792141771005, 1792238914498, 1795105948137, 1791730467885,
             1791730471233, 1794420132029):
    for _campo in ("Text", "Extra"):
        REESCRITA_MOTIVOS.setdefault(f"sh-{_nid}", {})[_campo] = (
            "diferença herdada da cópia NEBLI já instalada na aula de origem (tradução, Extra e figura daquele deck); "
            "esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags")
REESCRITA_MOTIVOS.setdefault("ak-naftilamina", {})["Text"] = ("a lacuna original tinha cinco palavras (urothelial carcinoma of the bladder); deixei \"urothelial carcinoma\" na lacuna e \"of the bladder\" visível, pela regra de lacuna de até três palavras (MODELOS-AUTORAL B4)")
REESCRITA_MOTIVOS.setdefault("ak-benzidina", {})["Text"] = ("a lacuna original tinha cinco palavras (urothelial carcinoma of the bladder); deixei \"urothelial carcinoma\" na lacuna e \"of the bladder\" visível, pela regra de lacuna de até três palavras (MODELOS-AUTORAL B4)")
REESCRITA_MOTIVOS.setdefault("ak-asbesto", {})["Extra"] = ("acrescentei uma linha ao Extra dizendo que o carcinoma broncogênico é mais frequente que o mesotelioma, "
                                                           "dado do card 1496158909215, que não entrou para não repetir o mesmo fato em duas notas")
for _c in CARDS:
    if _c["kind"] == "autoral":
        _c["busca"] = BUSCA + _c.get("lacuna", "")


# F-20261112 (MODELOS-AUTORAL C3, "quero que dê dois enters de espaço da última coisa escrita"):
# a formatação final independente de 19/11 reprovou 15 autorais cujo Extra não terminava com os dois <br>.
for _c in CARDS:
    if _c["kind"] == "autoral" and _c.get("extra") and not _c["extra"].rstrip().endswith("<br><br>"):
        _c["extra"] = _c["extra"].rstrip() + "<br><br>"

finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "pt77-experimento-grupos.png": "quadro dos cinco grupos do experimento (X = iniciador, triângulo = promotor) com o resultado de cada um; figura embutida da lâmina, sem título",
 "pt77-p450-ativacao.jpg": "os cinco passos da oxidação no citocromo P450, do composto inerte ao produto hidroxilado, com Fe3+, elétron e O2 nomeados",
 "pt77-ligacao-potencia.jpg": "gráfico ligação ao DNA (μmol/mol) × potência carcinogênica, com naftaleno, DBA, BP, MC e DMBA marcados",
 "pt77-lesoes-dna.jpg": "esquema da dupla-hélice com as sete lesões rotuladas (quebra simples, ligação entre bases adjacentes, crosslink, quebra dupla, base hidroxilada, base perdida, aduto)",
 "pt77-promocao-pkc.jpg": "via do promotor: receptor, fosfolipase C, PIP2, DAG e PKC até proliferação, com o éster de forbol entrando direto na PKC",
 "pt77-latencia-naftilamina.jpg": "curvas de câncer de bexiga por tempo de exposição à 2-naftilamina (< 2 anos, 3-4 anos, > 5 anos) ao longo de 30 anos",
 "pt77-aflatoxina.jpg": "foto do conidióforo do Aspergillus, cabeça esporulada sobre o conidióforo, recortada da lâmina",
 "pt77-papel-carcinogeno.jpg": "esquema dano ao DNA por carcinógenos químicos, radiação e agentes infecciosos, com mutação pontual, translocação e amplificação até transformação",
 "pt77-fluxo-iniciador-promotor.png": "fluxo da lâmina 11: iniciador, com saídas para reparação do DNA e morte celular, alteração permanente e promotor até o clone; recortado abaixo do título",
 "pt77-melanoma-1.jpg": "pele em HE com epiderme à esquerda e massa de células com infiltrado invadindo abaixo dela",
 "pt77-melanoma-2.jpg": "campo de células neoplásicas fusiformes densas, parte com pigmento acastanhado, sem arquitetura de epiderme",
 "pt77-ionizante-esquema-completo.png": "esquema da lâmina 15 inteiro: radiação incidindo no DNA, fragmentos soltos, fita religada com Mutações e seta para Neoplasia; recortado abaixo do título",
 "pt77-pele-normal.jpg": "pele fina normal em HE (acervo LLU Histology): epiderme com camada basal, espinhosa e córnea e papilas dérmicas, sem tumor",
 "pt77-tireoide-1.jpg": "tireoide com projeções papilares para dentro da luz, em vez dos folículos redondos",
 "pt77-tireoide-4.jpg": "detalhe do epitélio alto revestindo a papila, com núcleos grandes e pouco citoplasma",
}
REVISAO = {}
ESCOPO = {
 "objetivo": ("Como um agente físico ou químico externo produz a mutação que origina um câncer e como ela vira tumor: iniciação (lesão irreversível do DNA) "
              "e promoção (proliferação da célula iniciada), na ordem obrigatória, com os mecanismos (eletrófilo, P450, lesões no DNA, PKC), os princípios "
              "(dose, tempo, órgão), as classes de carcinógeno químico e a carcinogênese por radiação ionizante e ultravioleta."),
 "centrais": [
   ["iniciação × promoção", "experimento-ordem", "iniciador-promotor-org", "intervalo-nao-importa", "celula-iniciada-destino", "promocao-reversivel", "prova-associar-fases", "papel-carcinogeno"],
   ["mecanismo da iniciação", "eletrofilo", "p450-cadeia", "ak-p450-ativa", "ak-hpa-aduto", "lesoes-dna-org", "crosslink-por-que", "quebra-reparo-erro", "fixacao-replicacao"],
   ["mecanismo da promoção", "promocao-pkc", "promotor-agonista", "promotor-vs-oncogene", "promocao-acumula"],
   ["princípios", "principios-org", "exposicao-proporcional", "tempo-latencia", "especificidade-orgao", "alcool-condicao"],
   ["classes de carcinógeno químico", "classes-org", "benzopireno", "ak-aflatoxina-codon249", "ciclofosfamida-paradoxo", "aspergillus-flavus", "aflatoxina-nao-cirrotico"],
   ["as provas da UC sobre carcinógenos", "prova-colon-quimicos", "prova-hpa-iniciador", "dimero-polimerase"],
   ["radiação", "ionizante-quebra", "tecido-labil", "hierarquia-radiacao", "dimero-polimerase", "uvb-por-que", "ras-p53-uv", "fotoprotecao"]],
 "exemplos": ["melanoma e carcinoma papilífero de tireoide nas lâminas de histologia", "aflatoxina no amendoim", "limpadores de chaminé de Percival Pott"],
 "outras_aulas": ["76 oncogenes e genes supressores", "78 carcinógenos biológicos", "79 carcinogênese sequencial", "74 epidemiologia dos tumores",
                  "UC02 BM01 mutação, lesão e reparo do DNA", "UC03 Radiologia 04 (radiação ionizante)"],
 "cronograma": {"aulas_vizinhas": ["74 Epidemiologia dos tumores", "75 Biologia e crescimento dos tumores", "76 Oncogenes e supressores",
                                   "78 Carcinógenos biológicos", "79 Carcinogênese sequencial"]},
}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
