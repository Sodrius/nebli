 # ──────────────── B6 · a virada terapêutica (lâminas 24-28; transcrição p. 52) ────────────────
 au('estimulo-cronico', 'A tumor that survives <b>elimination</b> keeps the response going <u>without ever winning</u>, and regulation is the normal answer to a stimulus that is {{c1::chronic}}',
    'A-aula', B6, 'como a evasão vira característica do câncer', 24, 'lâmina 24: a cronicidade como terreno da imunorregulação',
    extra='The brake was built for a response that <b>should have ended</b><br>The tumor inherits it without having created it',
    itens=['L24'],
    lacuna=L('o acervo não liga estímulo crônico a imunorregulação no contexto tumoral')),
 au('mudanca-de-alvo', 'The change of paradigm that won the 2018 Nobel was to stop aiming at the tumor and aim at the <b>immunoregulatory</b> mechanisms, which {{c1::releases}} the lymphocyte that was already there',
    'V-pilar', B6, 'a virada que organiza a terapia moderna', 25, 'lâmina 25: Allison e Honjo',
    extra='Nothing new is added: the <b>brake</b> is taken off<br>That is why the response can be fast and also autoimmune',
    itens=['L25'],
    lacuna=L('o AnKing tem os inibidores de checkpoint como fármacos; falta o princípio que os une')),
 au('balanco-de-sinais', ORG('On the <b>T cell</b>, reading B7 of the dendritic cell:<br><br>'
    '<u>CD28</u>: {{c1::activates}}<br>'
    '<u>CTLA-4</u>: {{c1::inhibits}}<br>'
    '<u>PD-1, LAG-3</u>: {{c2::inhibit}}<br>'
    '<u>ICOS, OX-40</u>: {{c2::activate}}'),
    'A-aula', B6, 'o balanço que decide se o linfócito age', 26, 'lâmina 26: a lista dos dois lados',
    extra='CTLA-4 and CD28 compete for the <b>same ligand</b> on the dendritic cell<br>What decides is the <b>sum</b>, not one pair' + IMG('pt81-balanco-sinais.png'),
    itens=['L26'],
    lacuna=L('o acervo tem CD28 e CTLA-4 separados; falta o quadro do balanço que a aula usa')),
 au('checkpoint-dois-pontos', 'Anti-<b>CTLA-4</b> acts where the T cell is <u>being activated</u> in the lymph node, while anti-<b>PD-1</b> acts where it already arrived, inside the {{c1::tumor}}',
    'A-aula', B6, 'por que há dois alvos e não um', 26, 'prova P4 2024 Q1.8, que compara os dois',
    extra='Same principle, <b>different stage</b>: start the response or keep it working<br>Both raise the risk of autoimmunity',
    itens=['P59q18'],
    lacuna=L('o acervo trata os dois como a mesma classe; a prova cobra o que os separa')),
 au('niveis-e-estrategias', ORG('<b>Escape level</b> and what is tried against it:<br><br>'
    '<u>Presentation</u>: {{c1::vaccines}}<br>'
    '<u>Expansion</u>: {{c1::monoclonal antibodies}}'),
    'A-aula', B6, 'o mapa da terapia pelos dois primeiros níveis', 27, 'lâmina 27: as estratégias por nível do escape',
    extra='<b>Em português</b><br>monoclonal antibodies = anticorpos monoclonais<br><br>Each level of escape has <b>its own</b> point of attack' + IMG('pt81-niveis-escape.png'),
    itens=['L27'],
    lacuna=L('o acervo lista as terapias por classe de fármaco; a aula as organiza pelo mecanismo que corrigem')),
 au('terceiro-nivel-car-t', 'When the escape is at the <u>vessel</u> and the lymphocyte never arrives, the answer is to open the way with <b>anti-VEGF</b> or to deliver the effector cell ready-made, as {{c1::CAR-T}} cells',
    'A-aula', B6, 'a estratégia do terceiro nível do escape', 28, 'lâmina 28: a recirculação como alvo',
    extra='<b>Em português</b><br>CAR-T = linfócito T com receptor de antígeno quimérico<br><br>These T cells carry a <b>ready-made receptor</b>, skipping activation' + IMG('pt81-recirculacao-terapia.png'),
    itens=['L28'],
    lacuna=L('o AnKing tem CAR-T como terapia; falta o problema que ela resolve, que é a chegada do linfócito')),
 au('pulmao-mudou', '<b>Anti-PD-1</b> and anti-PD-L1 changed the <u>natural history</u> of several tumors, lung cancer among them, and the limit that remains is the {{c1::cost}}',
    'A-aula', B6, 'o resultado clínico e o que ainda limita', 25, 'transcrição p. 52: o exemplo e a ressalva',
    extra='The response comes from the lymphocyte that was <b>already in the tumor</b><br>That is why it can appear within weeks',
    itens=['F2p52'],
    lacuna=L('nenhum card do acervo registra o impacto clínico nem a barreira de custo que o professor levanta')),
 # ──────────────── cards de prova e de vocabulário ────────────────
 au('antigeno-peptideo', 'A <b>cytotoxic T cell</b> killed the neoplastic intestinal cells and spared the normal ones because what it reads is the <u>peptide</u> presented in {{c1::class I MHC}}, not the molecule itself',
    'A-aula', B4, 'por que o CD8 poupa a célula normal', 17, 'prova P3 2015 Q2.5, com gabarito',
    extra='<b>Em português</b><br>peptide = peptídeo<br><br>Both cells carry class I; only the tumor loads an <b>abnormal peptide</b> on it',
    itens=['P48q25', 'P50q10'],
    lacuna=L('o acervo tem apresentação em classe I; falta a leitura que a prova pede, de especificidade pelo peptídeo')),
 au('antigenos-tumorais', ORG('Where a <b>tumor antigen</b> comes from:<br><br>'
    '<u>Gene changed</u>: {{c1::mutated}}<br>'
    '<u>Made in excess</u>: {{c1::overexpressed}}<br>'
    '<u>Fetal gene back on</u>: {{c2::oncofetal}}<br>'
    '<u>Brought by virus</u>: {{c2::viral}}'),
    'A-aula', B4, 'de onde vem o antígeno tumoral', 17, 'palavras cruzadas da aula e Abbas; alfa-fetoproteína e CEA nas cruzadas',
    extra='The antigen need not be <b>new</b>: being made where it should not is enough<br>Alpha-fetoprotein and CEA are the oncofetal ones',
    itens=['CR1', 'CR2', 'CR0', 'F71im'],
    lacuna=L('o acervo tem marcadores tumorais como exame; falta a classificação por origem que a aula e as cruzadas cobram')),
