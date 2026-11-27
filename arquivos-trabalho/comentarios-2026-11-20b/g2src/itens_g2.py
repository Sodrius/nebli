# ---------- deck 69 ----------
nid = 1793986733089
add(nid, {'Extra': 'Laminar flow keeps platelets in the center, away from the wall.<br>Platelets ignore intact endothelium but stick to exposed collagen through <b>von Willebrand factor</b>.<br><br>' + IMG('coment2011-hemostasia-primaria-4-5b.png') + '<br><br>'},
    'imagem', pt=[('turbulent', 'turbulento')], comandos=['imagem'],
    ev={'imagem': {'motivo': 'A figura da manhã (animação da lâmina 25, sem rótulos) foi trocada pelo Robbins 4-5B, hemostasia primária no local da lesão, vetorial em português', 'inspecao': 'Abri coment2011-hemostasia-primaria-4-5b.png (1992×892, 600 dpi): parede com endotélio interrompido, colágeno exposto, vWF pontilhado, plaqueta 1 aderindo, 3 liberando grânulos, 4-5 recrutamento e tampão; rótulos de 8 pt ficam com ~13-14 px a 390 px, legíveis; a figura não está em nenhum outro card do deck 69 (o painel A, vasoconstrição, é de 1793984250726)', 'layout_alterado': False}},
    modelo={'tipo': 'T1', 'nid': '1793984252802'},
    lac=[L('turbulent', 'pushes platelets from the center onto the exposed matrix', 'disturbed', 'disturbed ou não laminar é a mesma ideia com outra palavra; a frente pede o nome do padrão de fluxo que a aula opõe ao laminar, turbulento, e o verso o contrasta com o laminar')],
    des={'Text': D(('vasoconstriction', 'situa o gatilho do card: a constrição reflexa logo após a lesão'), ('matrix', 'marca o destino das plaquetas, a matriz exposta, que a figura mostra como colágeno')),
         'Extra': D(('von Willebrand factor', 'liga o verso à figura: a ponte entre plaqueta e colágeno exposto'))},
    clareza='Contexto (lesão e vasoconstrição) primeiro, ação (empurra plaquetas do centro para a matriz) visível e alvo único (turbulento); verso diz por que o fluxo laminar protege e como a plaqueta adere; figura mostra a adesão no colágeno exposto.',
    causa='Escape da manhã: o recorte da lâmina 25 era a animação de fluxo da trombose (tríade de Virchow), sem rótulo, com plaquetas empilhadas sobre endotélio íntegro, o que contradiz o verso ("ignore intact endothelium") e não mostra lesão nem matriz; foi aceita porque a conferência olhou nitidez e não pertinência ao texto do verso.',
    como='Figura do Robbins 4-5B que mostra plaquetas aderindo via vWF ao colágeno exposto; verso nomeia o vWF.', midia=['coment2011-hemostasia-primaria-4-5b.png'],
    memo_ev={'comando:imagem': 'Robbins 4-5B aberta e conferida'})

nid = 1793986744264
add(nid, {'Extra': IT[nid]['antes_campos']['Extra'].replace(IMG('pt69-fibrinolise-s6.png'), IMG('coment2011-sistema-fibrinolitico-4-11.png'))},
    'imagem', comandos=['imagem'], reescrito=False,
    ev={'imagem': {'motivo': 'Lâmina 6 (origem 411 px, ampliada e borrada, sem plasminogênio nem plasmina) trocada pelo Robbins 4-11, o sistema fibrinolítico, que a aula usa na lâmina 15', 'inspecao': 'Abri coment2011-sistema-fibrinolitico-4-11.png (1600×1158): linha de cima com trombina, tPA e urocinase, PAI bloqueando, plasminogênio virando plasmina sobre o coágulo de fibrina; linha de baixo com os produtos da degradação da fibrina; rótulos ~14 px a 390 px; figura ausente de outros cards do deck 69', 'layout_alterado': False}},
    causa='A pendência da manhã ficou porque só se procurou na lâmina 6 e no AnKing; a mesma aula tem a lâmina 15 com o sistema fibrinolítico, e o Robbins em PDF dá a versão vetorial nítida que a lâmina não tinha.',
    como='Figura real e nítida do sistema fibrinolítico (tPA → plasminogênio → plasmina → produtos da fibrina) no lugar do painel borrado.',
    midia=['coment2011-sistema-fibrinolitico-4-11.png'], memo_ev={'comando:imagem': 'Robbins 4-11 aberta e conferida'})

# ---------- deck 75 / Hi05 / BC40 ----------
nid = 1794420112829
a = IT[nid]['antes_campos']
add(nid, {'Extra': '<b>Em português</b><br>carcinoma = carcinoma epitelial maligno<br>sarcoma = sarcoma mesenquimal maligno<br><br>Both terms <u>generally</u> imply malignancy<br>Benign names end in <b>-oma</b>, malignant ones add carcinoma or sarcoma to the tissue<br><br>' + TABELA + '<br><br>'},
    'tabela', comandos=['imagem'],
    ev={'imagem': {'motivo': 'Davi pediu tabela de nomes: quadro real do Robbins (Tabela 7-1) com tecido, benigno e maligno, em HTML para manter letra de 18 px', 'inspecao': 'Tabela de 3 colunas com 6 tecidos (escamoso, glandular, gordura, cartilagem, osso, músculo liso), td e th com font-size:18px!important e largura 100%, como a tabela aprovada de 19/11 (glândulas salivares); não é <img>, por isso o gate de imagem pode pedir conferência humana', 'layout_alterado': True}},
    modelo={'tipo': 'T3', 'nid': '1795088287276'},
    lac=[L('epithelial', 'Carcinoma implies', 'glandular', 'glandular é só um dos epitélios; carcinoma também nomeia o escamoso e o transicional, por isso a única resposta que cobre todos é epitelial'),
         L('mesenchymal', 'whereas sarcoma denotes', 'connective tissue', 'tecido conjuntivo é parte do mesênquima, mas sarcoma também nomeia músculo e osso; mesenquimal é o termo da fonte que cobre todos')],
    des={'Text': D(('Carcinoma', 'objeto do primeiro lado do contraste, destaque original do AnKing preservado'), ('sarcoma', 'objeto do segundo lado do contraste, destaque original do AnKing preservado')),
         'Extra': D(('Em português', 'abre o bloco de tradução exigido para termo técnico que é resposta (F5)'), ('-oma', 'o sufixo que a regra de nomenclatura usa no benigno, chave para ler a tabela'))},
    clareza='Frente AnKing intacta (contraste carcinoma × sarcoma pela origem); verso traduz, explica a regra de sufixo e traz o quadro tecido a tecido que Davi pediu, legível a 390 px com letra de 18 px.',
    causa='O card ensinava a regra (epitelial × mesenquimal) sem os nomes que ela gera; o pedido de imagem da corrida não foi atendido porque se procurou figura, quando o conteúdo é uma tabela de nomes.',
    como='Tabela 7-1 do Robbins resumida no verso (6 tecidos, benigno × maligno) e a regra de sufixo em uma linha.',
    memo_ev={'comentario': 'tabela de nomes no verso'})

nid = 1794420124327
add(nid, {'Text': '<div data-nebli-organizacao="true">Abnormal growth, by what is lost:<br><br>- <b>dysplasia</b>: tissue {{c1::architecture}}<br>- <b>anaplasia</b>: cell {{c1::differentiation}}</div>',
          'Extra': 'Dysplastic cells lose their orderly layering, but if the irritant stops the epithelium can <b>regress</b><br>Anaplastic cells look like no adult tissue (pleomorphic, dark nuclei), the hallmark of <b>malignant</b> tumors<br><br>'},
    'organizador', pt=[('architecture', 'arquitetura'), ('differentiation', 'diferenciação')], comandos=['comentario', 'escrita'],
    ev={'comentario': {'motivo': 'Verso reescrito com o porquê de cada lado: displasia é perda de ordem do tecido e pode regredir; anaplasia é perda de diferenciação de cada célula e marca malignidade'},
        'escrita': {'motivo': 'Título vago ("Two different abnormalities") e linhas longas com qualificador (not invasive) trocados por título com o eixo e pista de uma palavra (tissue × cell), como no Modelo 1794420136378'}},
    modelo={'tipo': 'T4', 'nid': '1794420136378'},
    lac=[L('architecture', 'tissue', 'maturation', 'perda de maturação também aparece na displasia, mas o que define displasia na fonte é a desorganização arquitetural do tecido; maturação vira parte do verso'),
         L('differentiation', 'cell', 'polarity', 'polaridade é atributo do tecido, não da célula isolada; anaplasia é por definição a perda de diferenciação celular')],
    des={'Text': D(('dysplasia', 'nome da primeira linha, separa a linha do tecido da linha da célula'), ('anaplasia', 'nome da segunda linha, separa o critério celular do tecidual')),
         'Extra': D(('regress', 'o desfecho que diferencia displasia: reversível se o estímulo para'), ('malignant', 'o desfecho que diferencia anaplasia: marca de malignidade'))},
    clareza='Título diz o eixo (o que se perde), cada linha tem nome em negrito e pista de uma palavra (tissue × cell), lacuna de uma palavra; verso explica por que uma regride e a outra marca câncer.',
    causa='Organizador antigo com título sem eixo, linhas de frase (disordered ... of the tissue, not invasive) e verso que falava do patologista sem dizer o porquê da diferença; ficou fora do padrão uma palavra por aspecto que Davi editou na mesma aula.',
    como='Título com o eixo, pista tecido × célula, verso com reversibilidade × malignidade.',
    memo_ev={'comando:comentario': 'verso com o porquê', 'comando:escrita': 'título e linhas no padrão do Modelo 1794420136378'})

nid = 1794420130030
ex = IT[nid]['antes_campos']['Extra']
marca = '(to make lipids/phospholipids)</div>'
assert marca in ex
novo = ex.replace(marca, marca + '<br>A dividing cell needs <b>building blocks</b> more than ATP, so it keeps glucose carbon for lipids, nucleotides and amino acids instead of burning it to CO₂<br><br><b>Em português</b><br>oxidative phosphorylation = fosforilação oxidativa<br>glycolysis = glicólise<br>')
add(nid, {'Extra': novo}, 'anking',
    modelo={'tipo': 'T1', 'nid': '1792753611767'},
    lac=[L('mitochondrial oxidative phosphorylation', 'cancer cells shift glucose metabolism from', 'aerobic respiration', 'respiração aeróbia é o nome geral; a fonte e a aula opõem glicólise à fosforilação oxidativa mitocondrial, a etapa que gera quase todo o ATP'),
         L('glycolysis', 'toward', 'fermentation', 'fermentação lática é só o fim da mesma via; o efeito Warburg é chamado glicólise aeróbia porque ocorre mesmo com oxigênio')],
    des={'Text': D(('Warburg effect', 'nome do fenômeno, destaque original do AnKing preservado'), ('glucose metabolism', 'situa o que muda, destaque original do AnKing preservado')),
         'Extra': D(('glucose', 'destaque original do AnKing: o que a célula tumoral capta a mais'), ('glutamine', 'destaque original do AnKing: segundo combustível captado'), ('citrate', 'destaque original do AnKing: o que vai para lipídios'), ('building blocks', 'o porquê pedido: a célula que divide precisa de matéria-prima, não de ATP'), ('Em português', 'abre o bloco de tradução das respostas em inglês (F5)'))},
    clareza='Frente AnKing intacta; o verso ganha, acima da figura e sem hífen, a linha que explica por que a célula tumoral troca ATP por intermediários de síntese, e a tradução das duas respostas.',
    causa='O verso da cópia AnKing trazia o que muda (mais glicose, glutamina, citrato) sem dizer por que a célula escolhe uma via que rende menos ATP; Davi pediu o porquê.',
    como='Linha causal: a célula em divisão precisa de esqueletos de carbono (lipídios, nucleotídeos, aminoácidos), que a glicólise preserva.',
    memo_ev={'comentario': 'porquê no verso'})

nid = 1794420133831
add(nid, {'Extra': '- They then release collagenase to cleave the basement membrane to mediate invasion into extracellular matrix<br><br>Tumor cells first loosen from each other by losing <b>E-cadherin</b><br>Integrins on laminin give them a grip, while <b>proteases</b> cut the membrane and expose new binding sites that pull them forward<br><br><b>Em português</b><br>laminin = laminina<br><br>'},
    'anking', comandos=['comentario'],
    ev={'comentario': {'motivo': 'Verso trocado: a linha original do AnKing (colagenase) volta e o NEBLI explica por que a ligação à laminina importa na sequência da invasão (soltura, aderência, proteólise, migração)'}},
    modelo={'tipo': 'T2', 'nid': '1792786399910'},
    lac=[L('Laminin', 'which basement-membrane glycoprotein can tumor cells bind via integrins?', 'fibronectin', 'fibronectina é sobretudo da matriz intersticial; a glicoproteína da membrana basal ligada por integrinas nessa etapa, na fonte, é a laminina')],
    des={'Text': D(('invasion through the basement membrane', 'situa a etapa da cascata metastática em que o card se passa')),
         'Extra': D(('E-cadherin', 'o passo anterior da invasão: as células se soltam umas das outras'), ('proteases', 'o passo seguinte: a enzima que abre a membrana'), ('Em português', 'abre o bloco de tradução da resposta (F5)'))},
    clareza='Frente igual; o verso agora conta a sequência da invasão (E-caderina perdida, integrina na laminina, proteases) e mantém a linha original do AnKing, respondendo por que a ligação vem antes da migração.',
    causa='Na cópia AnKing reescrita, o verso original (colagenase depois da laminina) foi trocado por uma frase genérica sobre proteólise; o card perdeu o lugar da laminina na sequência da invasão.',
    como='Linha AnKing restaurada e sequência da invasão em duas linhas.',
    memo_ev={'comando:comentario': 'verso com a sequência'})

nid = 1794420135379
add(nid, {'Text': '<div data-nebli-organizacao="true">What each cell cycle checkpoint looks for in the DNA:<br><br>- <b>G1/S</b>: {{c1::damage}}<br>- <b>G2/M</b>: unfinished {{c1::replication}}</div>'},
    'organizador', pt=[('damage', 'dano'), ('replication', 'replicação')], comandos=['escrita'],
    ev={'escrita': {'motivo': 'Título de substantivos empilhados (Main DNA check of each cell cycle checkpoint) virou frase com verbo; "complete replication" virou "unfinished replication", o que o ponto G2/M de fato detecta'}},
    modelo={'tipo': 'T4', 'nid': '1794420136378'},
    lac=[L('damage', 'G1/S', 'mutations', 'o ponto G1/S detecta quebras e lesões, não lê a sequência; mutação já fixada não é vista, por isso a resposta é dano, como na figura 3-7 do Robbins (controle de dano ao DNA)'),
         L('replication', 'unfinished', 'synthesis', 'síntese de DNA é o mesmo processo com outro nome; a frente aceita, mas a fonte chama de DNA não duplicado, e o verso e o irmão 1794544516414 usam replicação')],
    des={'Text': D(('G1/S', 'rótulo da primeira linha, o ponto antes de copiar o DNA'), ('G2/M', 'rótulo da segunda linha, o ponto antes de dividir')), 'Extra': []},
    clareza='Título em frase natural com o eixo (o que cada ponto procura no DNA), rótulo G1/S × G2/M em negrito, lacuna de uma palavra e pista "unfinished" que só a replicação incompleta completa.',
    causa='Escape da manhã: a correção encurtou as pistas (uma palavra por aspecto), mas manteve o título "Main DNA check of each cell cycle checkpoint", que lido em voz alta não é frase, e "complete replication", estranho porque o ponto procura replicação incompleta; o pedido "conforme o que te passei" incluía escrita natural (B6), não só tamanho.',
    como='Frase-título com verbo e pista que descreve o defeito detectado.',
    memo_ev={'comando:escrita': 'título em frase natural'})

nid = 1794420140579
add(nid, {'Text': '<div data-nebli-organizacao="true"><b>TNM staging</b>:<br><br>T: primary tumor ({{c1::size}})<br>N: lymph nodes ({{c1::involvement}})<br>M: metastasis ({{c1::distant}})</div>',
          'Extra': '<b>T</b>: TX not assessable, T0 no tumor found, T1 to T4 by size and local extent<br><b>N</b>: NX not assessable, N0 no nodal cancer, N1 to N3 by number and location of nodes with cancer<br><b>M</b>: M0 no distant spread, M1 distant metastasis<br><br><b>Em português</b><br>staging = estadiamento<br>lymph node involvement = comprometimento linfonodal<br>distant metastasis = metástase à distância<br><br>'},
    'organizador',
    modelo={'tipo': 'T4', 'nid': '1794420136378'},
    lac=[L('size', 'T: primary tumor', 'extent', 'T mede tamanho e extensão local; Davi pediu uma palavra por critério, e tamanho é a palavra do AnKing (Tumor size); extensão fica no verso'),
         L('involvement', 'N: lymph nodes', 'number', 'o número de linfonodos é uma parte do N, que também pesa a localização; comprometimento (Node involvement, no AnKing) cobre os dois e o verso detalha'),
         L('distant', 'M: metastasis', 'spread', 'spread repete metástase; distant é o que separa M de N, já que o N também é disseminação, mas regional')],
    des={'Text': D(('TNM staging', 'título que diz o eixo do organizador, as três letras do estadiamento')),
         'Extra': D(('T', 'abre a linha da escala do tumor primário, para achar cada letra ao bater o olho'), ('N', 'abre a linha da escala linfonodal'), ('M', 'abre a linha da escala de metástase'), ('Em português', 'abre o bloco de tradução das respostas (F5)'))},
    clareza='Cada letra com pista curta e lacuna de uma palavra; N agora cobra comprometimento, o que a letra mede, sem "regional" visível que entregaria distant por oposição; verso traz a escala certa de cada letra, como no AnKing original.',
    causa='Escape da manhã: para caber em uma palavra, o N virou "regional", que não é o que a letra mede (presença, número e local de linfonodos com câncer) e ainda entregava distant por oposição; e o verso perdeu a escala TX/T0/T1-4, NX/N0/N1-3, M0/M1 do AnKing original, que é "o certo" que Davi pediu de volta.',
    como='N com comprometimento; escala de cada letra restaurada do AnKing no verso.',
    memo_ev={'comentario': 'N corrigido e escala no verso'})

nid = 1794420143627
add(nid, {'Text': 'In <b>US women</b>, <b>breast cancer</b> has the most new cases. Which cancer kills the most?<br><br>{{c1::Lung cancer}}',
          'Extra': 'Lung cancer is found late, without effective screening, while breast cancer is often caught early by <b>mammography</b><br>Incidence counts new cases, mortality counts deaths, case fatality counts deaths among the diagnosed<br><br>' + IMG('coment2011-mulheres-incidencia-obitos-7-21.png') + '<br><br>'},
    'imagem', pt=[('lung cancer', 'câncer de pulmão')], comandos=['imagem'],
    ev={'imagem': {'motivo': 'Recorte de 500 px da lâmina ampliado 3× (borrado, sem cabeçalho) trocado pelo Robbins 7-21 renderizado a 600 dpi, só a mulher, incidência em cima e óbitos embaixo', 'inspecao': 'Abri coment2011-mulheres-incidencia-obitos-7-21.png (1200×1523): cabeçalho A. ESTIMATIVA DA INCIDÊNCIA DE CÂNCER, mama 26% e pulmão 14%; cabeçalho B. ESTIMATIVA DE ÓBITOS POR CÂNCER, pulmão 26% acima de mama 15%; rótulos ~25 px a 390 px. A figura é de 2008 e a lâmina de 2019; a ordem (mama lidera casos, pulmão lidera óbitos) é a mesma, por isso o ano saiu da frente', 'layout_alterado': True}},
    modelo={'tipo': 'T5', 'nid': '1791625434333'},
    lac=[L('Lung cancer', 'breast cancer has the most new cases. Which cancer kills the most?', 'breast cancer', 'mama lidera os casos novos, mas não os óbitos; a frente pergunta pela outra classificação, e na figura o pulmão (26%) está acima da mama (15%)')],
    des={'Text': D(('US women', 'restringe a população: no Brasil a mama também lidera óbitos, por isso a frente diz EUA'), ('breast cancer', 'o líder de incidência que serve de contraste à resposta')),
         'Extra': D(('mammography', 'o porquê da diferença: rastreio eficaz detecta a mama cedo, o pulmão não'))},
    clareza='Frente diz população e o contraste incidência × mortalidade, sem ano que não bata com a figura; verso explica por que o pulmão mata mais e mantém as definições; figura nítida com os cabeçalhos.',
    causa='Escape da manhã: a figura de 500 px foi ampliada 3× (borrada) e cortada sem os cabeçalhos, por isso o verso precisou de metatexto ("Top: new cases. Bottom: deaths"); a conferência viu números legíveis no arquivo grande, não a nitidez real, e não procurou a figura equivalente no Robbins.',
    como='Robbins 7-21 vetorial, só mulheres, cabeçalhos visíveis; verso sem metatexto e com o porquê.',
    midia=['coment2011-mulheres-incidencia-obitos-7-21.png'], memo_ev={'comando:imagem': 'Robbins 7-21 aberta e conferida'})

nid = 1794420146313
add(nid, {'Extra': 'Both repair <b>double-strand DNA breaks</b> by homologous recombination, so without them mutations pile up<br>One mutant allele is inherited, and cancer starts when the <b>second hit</b> is acquired<br><br>'},
    'anking', comandos=['comentario'],
    ev={'comentario': {'motivo': 'Verso com hífen e só a regra dos dois golpes trocado por duas linhas: o que BRCA1/2 fazem (reparo de quebra dupla por recombinação homóloga) e por que um alelo herdado basta para o risco'}},
    modelo={'tipo': 'T5', 'nid': '1791625434333'},
    lac=[L('BRCA1 and BRCA2', 'two single most important gene mutations associated with hereditary breast cancer', 'TP53', 'TP53 germinativo (Li-Fraumeni) também dá câncer de mama, mas é raro; a frente pede as duas mutações mais importantes, BRCA1 e BRCA2')],
    des={'Text': D(('gene mutations', 'destaque original do AnKing: o que se pergunta'), ('hereditary breast cancer', 'destaque original do AnKing: o contexto hereditário')),
         'Extra': D(('double-strand DNA breaks', 'o porquê: a função perdida que leva às mutações'), ('second hit', 'o porquê do risco herdado: falta só um golpe'))},
    clareza='Frente AnKing intacta; o verso responde o que os genes fazem e por que herdar um alelo mutado basta para o risco, sem hífen no início.',
    causa='O verso NEBLI da cópia AnKing só enunciava a regra dos dois golpes, com hífen, e não dizia o que BRCA1/2 fazem nem por que a perda leva a câncer.',
    como='Função de reparo e lógica dos dois golpes, uma linha cada.',
    memo_ev={'comando:comentario': 'verso com função e porquê'})

# ---------- deck 70 ----------
add(1794491888736, {}, 'imagem', estado='pendente', reescrito=False,
    pend='imagem: nenhuma figura real legível mostra os três estágios. Olhei de novo as 34 lâminas da aula 70 (lâmina 4 é só texto; lâmina 16 é fluxograma de 1051 px com letra de ~7 px a 390 px), o Robbins Bases cap. 4 pp. 150-153 (só a Fig. 4-20, vias da sepse, sem estágios) e o AnKing (6 buscas: shock progressive, irreversible shock, compensated shock, stages of shock, lactic acidosis shock, autoregulation coronary: nenhuma figura de estágio). Frente e verso conferidos, sem mudança.',
    causa='O conteúdo (estágios por evento tecidual) não tem figura real no material da UC; a pendência da manhã se mantém com as fontes reolhadas.',
    como='', memo_ev={'comando:imagem': 'pendente por falta de figura real'})

nid = 1794491889244
add(nid, {'Text': 'During <b>compensated shock</b>, <u>coronary and cerebral</u> vessels <b>keep their flow</b> because they respond little to {{c1::<b>sympathetic</b>}} vasoconstriction'},
    'negrito', pt=[('sympathetic', 'simpático')], pend='imagem: sem figura real legível da preservação do fluxo coronário e cerebral (lâminas 1-34 da aula 70, Robbins cap. 4 e AnKing reolhados; os AnKing de autorregulação coronária não têm figura); a tag de imagem fica.',
    modelo={'tipo': 'T1', 'nid': '1791625434983'},
    lac=[L('sympathetic', 'respond little to', 'adrenergic', 'adrenérgico é sinônimo prático; a lâmina e o verso falam do tônus simpático, e o par com metabólitos locais no verso deixa a resposta única')],
    des={'Text': D(('compensated shock', 'situa o estágio: só na fase compensada essa redistribuição salva órgãos'), ('keep their flow', 'o efeito que o card explica, para o olho cair nele antes da causa'), ('sympathetic', 'a resposta, em negrito dentro da lacuna como nas edições de Davi')),
         'Extra': D(('local metabolites', 'o porquê no verso: o que manda nessas arteríolas no lugar do simpático'))},
    clareza='Estágio, órgãos poupados (sublinhado) e efeito (negrito) visíveis; a lacuna cobra o sistema ao qual essas arteríolas respondem pouco; verso dá os metabólitos locais e o rim como primeira vítima.',
    causa='O único negrito era a própria resposta dentro da lacuna, exatamente o “uma palavra só por cloze” da fala de Davi sobre o deck 70; a correção de 19-20/11 tirou o tema do negrito mas não pôs negrito no estágio e no efeito.',
    como='Negrito no estágio e no efeito, como os AnKing do deck.',
    memo_ev={'comentario': 'negrito fora da lacuna'})

nid = 1794491889492
add(nid, {'Text': 'In <b>progressive shock</b>, hypoxic cells make <b>lactic acid</b>, and the <u>falling pH</u> blunts the {{c1::<b>vasomotor</b>}} response, so <b>arterioles dilate</b> and blood pools'},
    'negrito', pt=[('vasomotor', 'vasomotora')], pend='imagem: a lâmina 16 (fluxograma de isquemia → ácido lático, origem 1051 px) fica com letra de ~7 px a 390 px mesmo recortada, e o Robbins cap. 4 não tem figura da acidose no choque progressivo; AnKing sem figura (buscas acima); a tag de imagem fica.',
    modelo={'tipo': 'T1', 'nid': '1791631347467'},
    lac=[L('vasomotor', 'blunts the', 'vasoconstrictor', 'resposta vasoconstritora diz o mesmo efeito por outro nome; a aula diz "redução da resposta vasomotora", e a consequência visível (arteríolas dilatam) fecha a ideia')],
    des={'Text': D(('progressive shock', 'situa o estágio, o que separa este card dos de choque compensado'), ('lactic acid', 'o primeiro elo da cadeia, o produto da hipóxia'), ('vasomotor', 'a resposta, em negrito dentro da lacuna'), ('arterioles dilate', 'a consequência que fecha a cadeia e explica o sangue represado')),
         'Extra': D(('DIC', 'a consequência seguinte, que liga ao resto do deck'))},
    clareza='Cadeia hipóxia → ácido lático → pH baixo → resposta vasomotora perdida → dilatação; cada elo-chave destacado, sem destaque no tema solto; lacuna única.',
    causa='O deck inteiro saiu com o negrito restrito à resposta ou ao tema (shock) e menos destaques que os AnKing vizinhos, que marcam 2 a 3 termos por frente; a varredura de 19-20/11 só tirou o tema e não acrescentou o elo do mecanismo.',
    como='Negrito nos elos da cadeia (ácido lático, arteríolas dilatam).',
    simil={'busca': BUSCA, 'nids': [1794491879844, 1794491887415, 1794491892634, 1794491892893, 1794491893394, 1794491893892, 1794491896069, 1794491896739, 1794491902268, 1794491903314, 1794491903564], 'corrigidos': [1794491879844, 1794491887415, 1794491892634, 1794491892893, 1794491893394, 1794491893892, 1794491896069, 1794491896739, 1794491902268, 1794491903314, 1794491903564]},
    memo_ev={'comentario': 'negrito no deck 70, 11 similares'})

nid = 1794491889743
add(nid, {'Text': 'In <b>irreversible shock</b>, death follows even after <u>flow is restored</u>, and <b>acute tubular necrosis</b> with {{c1::<b>anuria</b>}} marks it',
          'Extra': 'Long ischemia kills <b>tubular cells</b>, which slough and plug the tubules, so urine stops<br>Lysosomal enzymes, a depressed myocardium and gut bacteria keep injuring cells<br><br>'},
    'verso', pt=[('anuria', 'anúria')], comandos=['comentario'],
    ev={'comentario': {'motivo': 'Verso que listava danos sem explicar a resposta trocado por uma linha que diz por que a urina para (necrose tubular, células descamadas obstruem os túbulos) e uma que mantém os motivos da irreversibilidade'}},
    modelo={'tipo': 'T1', 'nid': '1793984255474'},
    lac=[L('anuria', 'acute tubular necrosis with', 'oliguria', 'oligúria é a saída mais comum da necrose tubular, mas a aula (transcrição: "entra num quadro de anúria") marca este estágio pela parada total da urina')],
    des={'Text': D(('irreversible shock', 'situa o estágio terminal do choque'), ('acute tubular necrosis', 'a lesão que produz a resposta'), ('anuria', 'a resposta, em negrito dentro da lacuna')),
         'Extra': D(('tubular cells', 'o porquê: são elas que morrem e obstruem o túbulo'))},
    clareza='Estágio, por que é irreversível (morte mesmo com fluxo restaurado) e a lesão renal visíveis; lacuna no sinal clínico; verso explica a anúria e os mecanismos que seguem ferindo; 44 palavras.',
    causa='O verso falava de enzimas, óxido nítrico e bactérias, mas não da resposta do card (por que a necrose tubular leva à anúria), e com 33 palavras e dois-pontos no meio.',
    como='Primeira linha do verso explica a anúria; segunda mantém o que torna o estágio irreversível.',
    memo_ev={'comando:comentario': 'porquê da anúria'})

nid = 1794491893642
add(nid, {'Text': 'Microbial products in <b>sepsis</b> activate the plasma cascade that also <u>opsonizes and lyses microbes</u>, the {{c1::<b>complement</b>}} system, whose fragments activate the <b>endothelium</b>',
          'Extra': IT[nid]['antes_campos']['Extra'] + IMG('coment2011-sepse-complemento-4-20.png') + '<br><br>'},
    'imagem', pt=[('complement', 'complemento')], comandos=['imagem'],
    ev={'imagem': {'motivo': 'Recorte do Robbins 4-20 em português, vetorial, só o ramo do complemento (endotoxina → ativação do complemento → C3 → C3a → ativação endotelial)', 'inspecao': 'Abri coment2011-sepse-complemento-4-20.png (1617×1059): caixa Endotoxina e outros produtos microbianos, seta para Ativação do complemento, C3 clivado em C3a, seta Direta e indireta para a célula endotelial, rótulo Ativação endotelial; texto ~16 px a 390 px. O card 1794491893142 usa a figura inteira em inglês (pt70-robbins-sepse.png); este é outro recorte, focal, do mesmo esquema', 'layout_alterado': False}},
    modelo={'tipo': 'T1', 'nid': '1792695019413'},
    lac=[L('complement', 'the plasma cascade that also opsonizes and lyses microbes', 'coagulation', 'a coagulação também é cascata plasmática ativada na sepse, mas não opsoniza nem lisa micróbios; só o complemento cumpre a pista sublinhada')],
    des={'Text': D(('sepsis', 'situa o processo; aqui com segundo destaque no alvo do efeito'), ('complement', 'a resposta, em negrito dentro da lacuna'), ('endothelium', 'o alvo do efeito dos fragmentos, que a figura mostra')),
         'Extra': []},
    clareza='Contexto (sepse), pista funcional sublinhada (opsoniza e lisa) que exclui a coagulação, resposta única; verso diz o que C3a e C5a fazem; figura focal do ramo do complemento.',
    causa='A pendência da manhã ficou porque só se olhou a lâmina 13 (600 px, borrada); o Robbins em PDF tem a mesma figura vetorial e em português, que recortada no ramo do complemento fica nítida.',
    como='Figura focal do complemento na sepse; negrito no alvo (endotélio).', midia=['coment2011-sepse-complemento-4-20.png'],
    memo_ev={'comando:imagem': 'Robbins 4-20 recortado'})

nid = 1794491894143
add(nid, {'Text': 'After an early <u>burst of cortisol</u>, sepsis often leads to <b>relative</b> {{c1::<b>adrenal insufficiency</b>}}',
          'Extra': 'Stressed cortical cells use up their stored <b>lipids</b>, so cortisol synthesis cannot keep pace with demand<br>DIC can also destroy both glands by hemorrhage (<b>Waterhouse-Friderichsen</b>)<br><br>'},
    'verso', pt=[('adrenal insufficiency', 'insuficiência adrenal')], comandos=['comentario'],
    ev={'comentario': {'motivo': 'Verso que só reafirmava a frente (efeito do cortisol inadequado) trocado pelo porquê: o córtex gasta seus lipídios e não acompanha a demanda; a hemorragia por CID é a outra via'}},
    modelo={'tipo': 'T1', 'nid': '1793984255474'},
    lac=[L('adrenal insufficiency', 'sepsis often leads to relative', 'hypocortisolism', 'hipocortisolismo descreve o mesmo estado pelo hormônio; o termo da aula e do Robbins é insuficiência adrenal relativa, e "relative" visível fixa essa expressão')],
    des={'Text': D(('relative', 'a palavra que discrimina: a glândula produz, mas menos do que o estresse exige'), ('adrenal insufficiency', 'a resposta, em negrito dentro da lacuna')),
         'Extra': D(('lipids', 'o porquê: o estoque que o córtex consome para fazer corticoides'), ('Waterhouse-Friderichsen', 'nome da outra via, a destruição hemorrágica'))},
    clareza='Sequência temporal (pico de cortisol, depois falta) visível; "relative" em negrito diz por que não é falência absoluta; verso explica o esgotamento lipídico e cita a hemorragia adrenal.',
    causa='O verso dizia que o efeito do cortisol pode ser inadequado, o que repete a frente, e citava a hemorragia como fato solto; não respondia por que a adrenal deixa de acompanhar.',
    como='Porquê no verso (lipídios do córtex) ligado ao card de depleção lipídica do deck.',
    memo_ev={'comando:comentario': 'porquê no verso'})

nid = 1794491894392
add(nid, {'Text': 'In septic shock, a <u>physiologic dose</u> of <b>corticosteroids</b> corrects relative adrenal insufficiency, but a <u>high dose</u> deepens {{c1::<b>immunosuppression</b>}}',
          'Extra': 'Vessels need cortisol to respond to <b>catecholamines</b>, so replacing it restores tone<br>Septic patients already lose <b>lymphocytes</b>, so more suppression invites new infections<br><br>'},
    'verso', pt=[('immunosuppression', 'imunossupressão')], comandos=['comentario'],
    ev={'comentario': {'motivo': 'Verso reescrito com o porquê de cada dose: cortisol é necessário para o vaso responder às catecolaminas; o séptico já perdeu linfócitos, por isso a dose alta agrava'}},
    modelo={'tipo': 'T3', 'nid': '1792697136054'},
    lac=[L('immunosuppression', 'but a high dose deepens', 'infection risk', 'risco de infecção é a consequência, que vai ao verso; a frente pede o estado que a dose alta aprofunda, a imunossupressão que a sepse já tem')],
    des={'Text': D(('corticosteroids', 'o agente do card, para o olho achar de que se trata'), ('immunosuppression', 'a resposta, em negrito dentro da lacuna')),
         'Extra': D(('catecholamines', 'o porquê da dose fisiológica: o vaso só responde a elas com cortisol'), ('lymphocytes', 'o porquê da dose alta: a imunidade já está reduzida'))},
    clareza='Contraste dose fisiológica × alta sublinhado, agente em negrito; verso explica por que cada dose faz o que faz, 44 palavras com a frente.',
    causa='O verso repetia a frente (repor cortisol corrige; dose alta suprime) sem o mecanismo (efeito permissivo sobre catecolaminas) nem por que o séptico já está imunossuprimido.',
    como='Porquê de cada dose em uma linha.',
    memo_ev={'comando:comentario': 'porquê no verso'})

nid = 1794491894709
add(nid, {'Text': 'In sepsis, many <b>lymphocytes</b> die by {{c1::<b>apoptosis</b>}}, and macrophages that <u>engulf them without inflammation</u> release <b>IL-10</b>, deepening immunosuppression',
          'Extra': 'Necrotic cells would spill their contents and inflame instead<br>Fewer lymphocytes and more IL-10 leave the patient open to <b>secondary infections</b><br><br>'},
    'descritivo', pt=[('apoptosis', 'apoptose')], comandos=['escrita'],
    ev={'escrita': {'motivo': 'Frente descritiva (linfócitos morrem por apoptose) passou a explicar o como: a fagocitose silenciosa das células apoptóticas faz o macrófago liberar IL-10, o que aprofunda a imunossupressão (Robbins, efeitos imunossupressores das células apoptóticas)'}},
    modelo={'tipo': 'T1', 'nid': '1791631347467'},
    lac=[L('apoptosis', 'engulf them without inflammation', 'necrosis', 'necrose também mata linfócitos no choque, mas derrama conteúdo e inflama; a pista sublinhada (engolidas sem inflamação) só vale para apoptose, e o verso diz isso')],
    des={'Text': D(('lymphocytes', 'quem morre, o sujeito do mecanismo'), ('apoptosis', 'a resposta, em negrito dentro da lacuna'), ('IL-10', 'o produto que liga a morte celular à imunossupressão')),
         'Extra': D(('secondary infections', 'a consequência clínica que fecha a cadeia'))},
    clareza='Agora a frente diz como a apoptose gera imunossupressão (fagocitose sem inflamação → IL-10); a pista sublinhada separa apoptose de necrose; verso dá o contraste e a consequência; 41 palavras.',
    causa='Escape da manhã: a correção cuidou só do negrito (fala anterior) e manteve a frase descritiva "many lymphocytes die by apoptosis", o mesmo "die by apoptosis" genérico do Anti 1791629587772; a lacuna saía por exclusão e a frente não dizia como isso leva à imunossupressão (A1b).',
    como='Elo apoptose → fagocitose silenciosa → IL-10 na frente; necrose × apoptose no verso.',
    memo_ev={'comando:escrita': 'frente explicativa', 'comentario': 'descritivo resolvido'})

nid = 1794491900919
ex = IT[nid]['antes_campos']['Extra']
ex = ex.replace('<img src="pt70-civd-patogenese.png" style="display:block;width:100%!important;max-width:850px!important;height:auto!important;max-height:none!important;margin:auto">', IMG('coment2011-civd-pdf-14-27.png') + '<br><br>')
assert 'coment2011-civd-pdf' in ex
add(nid, {'Text': 'In DIC, <b>plasmin</b> activated by the clots produces {{c1::<b>fibrin degradation</b>}} products that <u>also block clotting</u>', 'Extra': ex},
    'imagem', pt=[('fibrin degradation products', 'produtos de degradação da fibrina')], comandos=['imagem'],
    ev={'imagem': {'motivo': 'O fluxograma inteiro da lâmina (694 px, letra pequena) repetia a figura de 1794491899516; trocado pelo ramo da fibrinólise do Robbins 14-27, vetorial', 'inspecao': 'Abri coment2011-civd-pdf-14-27.png (1192×1276): Ativação de plasmina → Fibrinólise → Produtos de degradação da fibrina → Inibição de trombina, agregação plaquetária e polimerização de fibrina; texto ~20 px a 390 px; o ramo Proteólise foi apagado do recorte para não deixar texto cortado. Mesmo esquema que a lâmina de 1794491899516, mas só o ramo cobrado aqui', 'layout_alterado': True}},
    modelo={'tipo': 'T1', 'nid': '1791631347467'},
    lac=[L('fibrin degradation', 'plasmin activated by the clots produces', 'D-dimer', 'D-dímero é um dos produtos de degradação da fibrina; a frente pede a classe inteira, "products that also block clotting", e o verso explica o efeito')],
    des={'Text': D(('plasmin', 'o agente que gera os produtos, a pista do mecanismo'), ('fibrin degradation', 'a resposta, em negrito dentro da lacuna')),
         'Extra': D(('fibrin degradation products', 'repete o nome completo para fixar a classe que bloqueia a coagulação'))},
    clareza='Agente (plasmina) e efeito paradoxal (também bloqueiam a coagulação) visíveis; resposta única; figura mostra exatamente o ramo da fibrinólise até a inibição da coagulação.',
    causa='A figura era o fluxograma inteiro da CID, igual ao do card 1794491899516 e pequeno; o alvo do card (produtos da fibrina inibindo a coagulação) ocupava um canto com letra ilegível no celular.',
    como='Recorte focal do ramo da fibrinólise; negrito no agente.', midia=['coment2011-civd-pdf-14-27.png'],
    memo_ev={'comando:imagem': 'Robbins 14-27 recortado'})

nid = 1794491901417
add(nid, {'Text': 'In <b>endotoxemia</b>, IL-1 and TNF raise <b>tissue factor</b> and lower endothelial {{c1::thrombomodulin}}, switching off the <b>protein C</b> brake',
          'Extra': IT[nid]['antes_campos']['Extra'] + '<br><br>' + IMG('coment2011-endotoxina-trombomodulina-s27.png') + '<br><br>'},
    'imagem', pt=[('thrombomodulin', 'trombomodulina')], comandos=['imagem'],
    ev={'imagem': {'motivo': 'Lâmina 27 da aula (Patogênese), vetorial, recortada no ramo monócito → IL-1/TNF → ↑fator tecidual e ↓trombomodulina → proteína C desligada', 'inspecao': 'Abri coment2011-endotoxina-trombomodulina-s27.png (2329×1817, 400 dpi): caixas Ativação de Monócitos, ↑ IL-1 e TNF-α, ↑ Fatores Teciduais, ↓ Trombomodulina e Sistema anti-coagulante Proteína C com X; texto em negrito de ~16 px a 390 px; um fragmento de caixa vizinha foi apagado; figura não usada em outro card do deck 70', 'layout_alterado': False}},
    modelo={'tipo': 'T1', 'nid': '1791625434983'},
    lac=[L('thrombomodulin', 'switching off the protein C brake', 'EPCR', 'o receptor endotelial de proteína C também ajuda, mas a aula e a figura nomeiam a trombomodulina, que liga a trombina e ativa a proteína C')],
    des={'Text': D(('endotoxemia', 'situa o gatilho, o que separa este card dos outros de CID'), ('tissue factor', 'o lado pró-coagulante que sobe'), ('protein C', 'o freio que se perde, a consequência da resposta')),
         'Extra': D(('protein C', 'retoma o freio para explicar o que ele inativa'))},
    clareza='Gatilho, citocinas, o que sobe e o que cai, e o freio desligado, numa frase; resposta única pela pista proteína C; figura da própria aula com exatamente essa sequência.',
    causa='Card de cadeia de sinais sem figura, embora a lâmina 27 da aula mostre exatamente essa cadeia; ninguém a recortou porque o deck usou o fluxograma geral da CID.',
    como='Lâmina 27 recortada no ramo da trombomodulina.', midia=['coment2011-endotoxina-trombomodulina-s27.png'],
    memo_ev={'comando:imagem': 'lâmina 27 recortada'})

# ---------- similares (deck 70, negrito só na lacuna) ----------
SIM = {
 1794491879844: 'Shock lowers systemic <b>blood pressure</b> through a fall in either <u>cardiac output</u> or {{c1::<b>effective circulating volume</b>}}',
 1794491887415: 'In shock, a faster heart offsets a smaller <b>stroke volume</b>, but a <u>very fast heart</u> has a shorter {{c1::<b>diastole</b>}} and <b>fills less</b>',
 1794491892634: '<b>Septic shock</b> is the leading <u>cause of death</u> in {{c1::<b>intensive care</b>}} units, with mortality of <b>25 to 50%</b>',
 1794491892893: '<b>Septic shock</b> needs a {{c1::<b>disseminated</b>}} infection by gram-positive bacteria, gram-negative bacteria or fungi',
 1794491893394: '<b>Septic shock</b> is sepsis with persistent {{c1::<b>hypotension</b>}} <u>despite fluid resuscitation</u>',
 1794491893892: 'In sepsis, stress-driven glucose production and <b>insulin resistance</b> raise <u>blood glucose</u>, impairing {{c1::<b>neutrophil</b>}} chemotaxis and phagocytosis.',
 1794491896069: 'In septic shock, prolonged <b>hypoperfusion</b> kills cells by {{c1::<b>necrosis</b>}}. Their released <u>damage signals</u> drive <b>inflammation</b> and further impair perfusion.',
 1794491896739: 'In septic shock, an acute <u>splenic infiltrate</u> of {{c1::<b>neutrophils</b>}} <b>softens the spleen</b> as released enzymes damage its supporting framework.',
 1794491902268: 'In DIC the <b>endothelial injury</b> continues, but <b>new vascular lesions</b> cannot be sealed because <u>platelets and factors</u> have been {{c1::consumed}}',
 1794491903314: 'Consumed platelets and factors in DIC cause <b>diffuse bleeding</b>, where <u>pinpoint</u> hemorrhages are {{c1::<b>petechiae</b>}} and <u>larger</u> ones {{c1::<b>ecchymoses</b>}}',
 1794491903564: 'The <b>microscopic hallmark</b> of DIC is <u>fibrin thrombi</u> in the {{c1::<b>capillaries</b>}} of lung, brain, kidney and heart',
}
VIVO = {n['noteId']: n for n in json.load(open('/private/tmp/claude-501/-Users-davisousa-NEBLI/dd0ca955-549d-49d3-a83a-a11457772140/scratchpad/deck70.json'))}
for snid, novo in SIM.items():
    antigo = VIVO[snid]['fields']['Text']['value']
    tira = lambda s: re.sub(r'</?(b|u)>', '', s)
    assert tira(antigo).strip() == tira(novo).strip(), (snid, antigo)
    sims.append({'nid': snid, 'campos': {'Text': novo},
                 'motivo': 'Deck 70 (fala de Davi em 1794491889492: pouco negrito, menos que o AnKing, uma palavra só por cloze): o único negrito era a resposta na lacuna; acrescentados 1 a 2 negritos fora da lacuna no agente, condição ou efeito, texto inalterado',
                 'criterio': CL['negrito']['texto']})
