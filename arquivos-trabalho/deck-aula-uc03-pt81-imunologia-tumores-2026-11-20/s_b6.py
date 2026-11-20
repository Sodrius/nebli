 # ──────────────── B6 · a virada terapêutica (lâminas 24-28; transcrição p. 52) ────────────────
 au('estimulo-cronico', 'A tumor that survives the first attempt at elimination keeps the response going <u>without ever winning</u>, and that <b>chronic</b> stimulation is what selects the {{c1::regulatory}} mechanisms',
    'A-aula', B6, 'como a evasão vira característica do câncer', 24, 'lâmina 24: a cronicidade como terreno',
    extra='Regulation is the normal answer to a response that <b>does not end</b><br>The tumor inherits a brake built for something else',
    itens=['L24'],
    lacuna=L('o acervo não liga estímulo crônico a imunorregulação no contexto tumoral')),
 au('mudanca-de-alvo', 'The change of paradigm that won the 2018 Nobel was to stop aiming at the tumor and aim at the <b>immunoregulatory</b> mechanisms, which {{c1::releases}} the lymphocyte that was already there',
    'V-pilar', B6, 'a virada que organiza a terapia moderna', 25, 'lâmina 25: Allison e Honjo',
    extra='Nothing new is added: the <b>brake</b> is taken off<br>That is why the response can be fast and also autoimmune',
    itens=['L25'],
    lacuna=L('o AnKing tem os inibidores de checkpoint como fármacos; falta o princípio que os une')),
 au('balanco-de-sinais', ORG('<b>APC and T cell</b>, signal by direction:<br><br>'
    "The T cell's CD28 for B7: {{c1::activates}}<br>"
    "The T cell's CTLA-4 for the same B7: {{c1::inhibits}}<br>"
    'PD-1, LAG-3, TIM-3 and TIGIT: {{c2::inhibit}}<br>'
    'ICOS, 4-1BB, GITR and OX-40: {{c2::activate}}'),
    'V-pilar', B6, 'o balanço que decide se o linfócito age', 26, 'lâmina 26: a lista dos dois lados',
    extra='CTLA-4 and CD28 compete for the <b>same ligand</b> on the dendritic cell<br>What decides is the <b>sum</b>, not any single pair' + IMG('pt81-balanco-sinais.png'),
    itens=['L26'],
    lacuna=L('o acervo tem CD28 e CTLA-4 separados; falta o quadro do balanço que a aula usa')),
 au('checkpoint-dois-pontos', 'Anti-<b>CTLA-4</b> acts where the T cell is <u>being activated</u> in the lymph node, while anti-<b>PD-1</b> acts where it already arrived, inside the {{c1::tumor}}',
    'V-prova', B6, 'por que há dois alvos e não um', 26, 'prova P4 2024 Q1.8, que compara os dois',
    extra='Same principle, <b>different stage</b>: start the response or keep it working<br>Both raise the risk of autoimmunity',
    itens=['P59q18'],
    lacuna=L('o acervo trata os dois como a mesma classe; a prova cobra o que os separa')),
 au('niveis-e-estrategias', ORG('<b>Escape level</b> and what is tried against it:<br><br>'
    '<u>Presentation</u> fails: vaccines and {{c1::TLR}} agonists<br>'
    '<u>Clonal expansion</u> blocked: {{c1::monoclonal antibodies}}'),
    'V-pilar', B6, 'o mapa da terapia pelos dois primeiros níveis', 27, 'lâmina 27: as estratégias por nível do escape',
    extra='Each level of escape has <b>its own</b> point of attack<br>Cytokines appear against both' + IMG('pt81-niveis-escape.png'),
    itens=['L27'],
    lacuna=L('o acervo lista as terapias por classe de fármaco; a aula as organiza pelo mecanismo que corrigem')),
 au('terceiro-nivel-car-t', 'When the escape is at the <u>vessel</u> and the lymphocyte never arrives, the answer is to open the way with anti-VEGF or to deliver the effector cell ready-made, as {{c1::CAR-T}} cells',
    'A-aula', B6, 'a estratégia do terceiro nível do escape', 28, 'lâmina 28: a recirculação como alvo',
    extra='Chimeric antigen receptor T cells skip the <b>whole activation step</b><br>Depleting regulatory cells and chemokines act on the same level' + IMG('pt81-recirculacao-terapia.png'),
    itens=['L28'],
    lacuna=L('o AnKing tem CAR-T como terapia; falta o problema que ela resolve, que é a chegada do linfócito')),
 au('pulmao-mudou', 'Anti-PD-1 and anti-PD-L1 changed the <u>natural history</u> of several tumors, lung cancer among them, and the limit that remains is the {{c1::cost}}',
    'A-aula', B6, 'o resultado clínico e o que ainda limita', 25, 'transcrição p. 52: o exemplo e a ressalva',
    extra='The response comes from the lymphocyte that was <b>already in the tumor</b><br>That is why it can appear within weeks',
    itens=['F2p52'],
    lacuna=L('nenhum card do acervo registra o impacto clínico nem a barreira de custo que o professor levanta')),
 # ──────────────── cards de prova e de vocabulário ────────────────
 au('antigeno-peptideo', 'Cytotoxic T cells killed the neoplastic intestinal cells and spared the normal ones because what they read is the <u>peptide</u> presented in {{c1::class I MHC}}, not the molecule itself',
    'V-prova', B4, 'por que o CD8 poupa a célula normal', 17, 'prova P3 2015 Q2.5, com gabarito',
    extra='Both cells carry class I; only the tumor loads an <b>abnormal peptide</b> on it<br>This is what losing class I throws away',
    itens=['P48q25', 'P50q10'],
    lacuna=L('o acervo tem apresentação em classe I; falta a leitura que a prova pede, de especificidade pelo peptídeo')),
 au('antigenos-tumorais', ORG('Where a <b>tumor antigen</b> comes from:<br><br>'
    'A gene that changed: {{c1::mutated}} protein<br>'
    'A normal protein made in excess: {{c1::overexpressed}}<br>'
    'A gene of the fetus turned on again: {{c2::oncofetal}}<br>'
    'A gene the virus brought: {{c2::viral}}'),
    'V-prova', B4, 'de onde vem o antígeno tumoral', 17, 'palavras cruzadas da aula e Abbas; alfa-fetoproteína e CEA nas cruzadas',
    extra='The antigen need not be <b>new</b>: being made where or when it should not is enough<br>Alpha-fetoprotein and carcinoembryonic antigen are the oncofetal examples',
    itens=['CR1', 'CR2', 'CR0', 'F71im'],
    lacuna=L('o acervo tem marcadores tumorais como exame; falta a classificação por origem que a aula e as cruzadas cobram')),
