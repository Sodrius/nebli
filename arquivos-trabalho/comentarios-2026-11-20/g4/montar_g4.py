"""G4 (rodada 20/11): monta propostas-G4.json, similares-G4.json, varredura-G4.json, relatorio-anking-G4.json.
Só prepara; nada escreve no Anki (Davi estuda; o principal aplica no fim)."""
import json, re
from pathlib import Path
P = Path(__file__).resolve().parents[1]
VIVO = {n['noteId']: {k: v['value'] for k, v in n['fields'].items()} for n in json.load(open(P/'g4-vivo.json'))}
AN06 = {n['noteId']: {k: v['value'] for k, v in n['fields'].items()} for n in json.load(open(P/'g4-an06.json'))}
AN01 = {n['noteId']: {k: v['value'] for k, v in n['fields'].items()} for n in json.load(open(P/'g4-uc07an01.json'))['notes']}
ST = 'display:block;width:100%;max-width:850px;height:auto;margin:12px auto'
def img(f, st=ST): return f'<img src="{f}" style="{st}">'
def troca_img(extra, novo):
    """Troca a(s) <img> do Extra por uma figura nova, preservando o texto."""
    t = re.sub(r'<img[^>]*>', '', extra)
    t = re.sub(r'(<br>\s*)+$', '', t.strip())
    return (t + '<br><br>' if t else '') + img(novo) + '<br><br>'

PROP, SIM, VAR, AK = [], [], {}, []
def item(nid, **k):
    d = dict(nid=nid, grupo='G4', campos={}, estado='corrigido', pendente_motivo='', comandos=[], comandos_evidencias={},
             reescrito=False, modelo={'tipo': '', 'nid': ''}, revisao_feedback=None, familia='', similares={'busca': '', 'nids': [], 'corrigidos': []},
             causa='', prevencao={'gate': '', 'nao_mecanizavel': '', 'indicacao': '', 'exemplo': ''},
             memoria={'como_melhorou': '', 'evidencia': {}, 'validacao_davi': 'sem_validacao'}, midia=[])
    d.update(k); PROP.append(d); return d

PREV_IMG = dict(gate='imagens_cards.imagens_legiveis', indicacao='Comando de imagem: abrir a figura, conferir que o alvo do card aparece nomeado ou destacado e legível a 390 px e que ela não repete figura de outro card do deck.',
                exemplo='coment1711-fossas.png em dois cards → fossas com a foto da aula rotulada (slide 24) e prega lateral com o recorte focal dos vasos epigástricos')
PREV_NEG = dict(gate='excesso_negrito', indicacao='Negrito no nome que importa (a resposta-chave ou a palavra que discrimina a linha), sublinhado na pista; nunca em palavra genérica como pares, camada, controle, responsável.',
                exemplo='Há {{c1::12}} <b>pares</b> de nervos cranianos → Há {{c1::12}} pares de nervos <b>cranianos</b>')
PREV_IOCOM = dict(gate='', nao_mecanizavel='Saber se o fato do comentário já está em outro card do deck exige ler as frentes e versos do deck e julgar equivalência; o gate só confere forma (nebli.io_comentario).',
                  indicacao='Comentário de IO da UC07: uma linha em português com um fato que nenhum card do deck já diz e que combina com a vista da figura; um negrito no termo-chave.',
                  exemplo='Espaço subdural: Hematoma aqui vem de ruptura de veias em ponte → Abre-se por clivagem na camada de células da borda dural')

# ---------- UC08 Anatomia 01 ----------
n = 1790972068062
item(n, campos={'Extra': 'Runs along the upper border of the <b>pancreas</b>, in the stomach bed behind the lesser sac<br><br>' + img('coment2011-kh-leito-gastrico-esplenica.jpg') + '<br><br>'},
     comandos=['imagem'], comandos_evidencias={'imagem': {'motivo': 'A figura antiga (an-splenic) mostrava o tronco celíaco por uma janela no omento menor sem o leito gástrico; a nova é o Kenhub com o estômago rebatido e a artéria esplênica rotulada correndo sobre o pâncreas, atrás do estômago.', 'inspecao': 'Aberta a 382 px: rótulos Splenic artery, Pancreas, Left kidney e Gastrosplenic ligament legíveis; estômago rebatido visível no alto; marca Kenhub preservada.', 'layout_alterado': True}},
     midia=['coment2011-kh-leito-gastrico-esplenica.jpg'], familia='imagem-alvo', causa='A figura escolhida em outubro mostrava o tronco celíaco e um destaque genérico, sem o leito gástrico atrás do estômago que explica por que a úlcera posterior erode a artéria esplênica.',
     prevencao=PREV_IMG, memoria={'como_melhorou': 'A figura passa a mostrar o trajeto da artéria esplênica atrás do estômago, sobre o pâncreas, que é a relação que explica a erosão pela úlcera posterior; o hífen do verso saiu.', 'evidencia': {'comando:imagem': 'recorte kh-bolsa-estruturas y330–880 inspecionado a 382 px'}, 'validacao_davi': 'sem_validacao'})
AK.append(dict(nid=n, fonte='Dorian (referência externa)', campo='Extra', antes=VIVO[n]['Extra'], depois=PROP[-1]['campos']['Extra'], motivo='Comando de imagem: figura que mostra o leito gástrico; hífen inicial removido (gate verso_com_hifen).'))

# ---------- UC08 Anatomia 02 ----------
n = 1790974689756
item(n, campos={'Extra': troca_img(VIVO[n]['Extra'], 'coment2011-kh-colo-descendente-retro.jpg')}, comandos=['imagem'],
     comandos_evidencias={'imagem': {'motivo': 'A figura do retroperitônio (khatlas-525) mostrava a parede posterior já sem o colo; a nova mostra o colo descendente em verde colado à parede posterior, com o coto do ascendente, que é o que torna o colo secundariamente retroperitoneal.', 'inspecao': 'Kenhub 680 px aberto: colo descendente destacado junto ao rim e à parede posterior; legível a 382 px; marca preservada.', 'layout_alterado': True}},
     midia=['coment2011-kh-colo-descendente-retro.jpg'], familia='imagem-alvo', causa='A figura de 16/11 era um atlas do retroperitônio com dezenas de rótulos e sem o colo no lugar, então não mostrava a fusão do colo à parede posterior.', prevencao=PREV_IMG,
     memoria={'como_melhorou': 'O verso agora mostra o colo descendente fixo na parede posterior, a relação que o nome secundariamente retroperitoneal descreve.', 'evidencia': {'comando:imagem': 'colon-descendens Kenhub inspecionado'}, 'validacao_davi': 'sem_validacao'})

# ---------- UC07 IO ramo lateral (bandeira vermelha) ----------
n = 1792328896320
item(n, estado='pendente', pendente_motivo='Aplicar os campos (IO refeito). A bandeira vermelha fica: card com bandeira 1 já nos backups de 05/11 a 17/11 e nenhum backup anterior tem a cor precedente; sem histórico confiável não se devolve.',
     campos={'Imagem': '<img src="coment2011-ramo-lateral-netter.jpg">', 'MascaraP': '<img src="coment2011-ramo-lateral-netter-q.png">', 'MascaraR': '<img src="coment2011-ramo-lateral-netter-r.png">'},
     midia=['coment2011-ramo-lateral-netter.jpg', 'coment2011-ramo-lateral-netter-q.png', 'coment2011-ramo-lateral-netter-r.png'], familia='io-legivel',
     causa='O recorte de 17/11 cortava os rótulos do Netter pela metade e deixava linhas de chamada soltas, com a etiqueta Ramo lateral longe da estrutura: o card ficou visualmente confuso.',
     prevencao=dict(gate='', nao_mecanizavel='Julgar se as linhas de chamada e rótulos remanescentes confundem exige olhar a figura composta; o gate de IO só confere arquivos e sobreposição.', indicacao='IO de figura de livro: ocultar o rótulo da própria fonte no lugar dele, mantendo a linha de chamada até a estrutura e um realce discreto da ponta.', exemplo='etiqueta Ramo lateral flutuando sobre o músculo → caixa sobre o rótulo Lateral branch do Netter, com círculo na ponta do ramo'),
     memoria={'como_melhorou': 'A pergunta agora usa o rótulo e a linha de chamada originais do Netter, com a resposta no lugar do rótulo e a ponta circulada.', 'evidencia': {'bandeira-vermelha': 'flags=1 em todos os backups disponíveis (05/11, 08/11, 09/11, 10/11, 12/11, 17/11); cor anterior inexistente nos registros', 'conteudo': 'composições q/r inspecionadas a 382 px'}, 'validacao_davi': 'sem_validacao'})

# ---------- UC07 AN01 cerebelo ----------
n = 1792330252735
item(n, campos={'Extra': 'Ligado aos núcleos vestibulares, o lobo <b>floculonodular</b> cuida do equilíbrio e dos movimentos oculares<br><br>' + img('kh-flocculonodular-lobe.jpg') + '<br><br>'},
     comandos=['imagem'], comandos_evidencias={'imagem': {'motivo': 'A figura antiga destacava o cerebelo inteiro, sem mostrar lobo nenhum; a nova destaca o lobo floculonodular na vista anterior, que é a resposta do card.', 'inspecao': 'kh-flocculonodular-lobe aberto: nódulo e flóculos em verde, legível a 382 px; não usado no deck da aula 01.', 'layout_alterado': True}},
     familia='negrito-deck-uc07-an01', similares={'busca': 'Deck UC07 Anatomia 01 inteiro (191 cards, 159 notas) lido por nid procurando negrito em palavra genérica ou critério inteiro em negrito', 'nids': list(AN01), 'corrigidos': []},
     causa='Os cards do Kenhub em texto foram importados com o negrito em palavras de estrutura da frase (pares, camada, controle, responsável, componentes) e não no que discrimina; a figura do cerebelo era genérica.',
     prevencao=PREV_NEG, memoria={'como_melhorou': 'Verso passa a explicar por que o lobo floculonodular importa (vestíbulo, equilíbrio, olhos) com a figura dele; o negrito do deck foi tirado das palavras genéricas em 13 notas.', 'evidencia': {'comentario': 'varredura do deck em varredura-G4.json', 'comando:imagem': 'kh-flocculonodular-lobe inspecionado'}, 'validacao_davi': 'sem_validacao'})

# ---------- UC07 AN06 IO ----------
n = 1792351068777
item(n, campos={'Imagem': '<img src="coment2011-petroso-sup.jpg">', 'MascaraP': '<img src="coment2011-petroso-sup-q.png">', 'MascaraR': '<img src="coment2011-petroso-sup-r.png">',
                'Extra': 'Corre na crista da parte petrosa, levando sangue do <b>seio cavernoso</b> ao transverso'},
     midia=['coment2011-petroso-sup.jpg', 'coment2011-petroso-sup-q.png', 'coment2011-petroso-sup-r.png'], familia='io-kenhub-uc07-an06',
     similares={'busca': 'Todos os 50 IO Kenhub do deck UC07 Anatomia 06 (tag da aula): máscaras na mídia (nome exato), render de 19/11 a 390 px e comentário contra os 43 cards de texto do deck', 'nids': [k for k, v in AN06.items() if 'MascaraP' in v], 'corrigidos': []},
     causa='Em 19/11 as máscaras faltavam (restauradas pelo Codex). O alvo deste seio fica num detalhe ampliado pequeno e o comentário de vários IO repetia fatos que já são cloze de outros cards do deck.',
     prevencao=PREV_IOCOM, memoria={'como_melhorou': 'O detalhe ampliado com o seio petroso ocupa agora a largura do card (marca Kenhub mantida), e os comentários do deck que repetiam outros cards foram trocados por fatos novos.', 'evidencia': {'comentario': 'q8/r8 conferidos na mídia; render 19/11 com máscara carregada; recorte 743×379 composto e inspecionado a 382 px'}, 'validacao_davi': 'sem_validacao'})
n = 1792572870733
item(n, campos={'Extra': 'Corre na margem fixa do tentório, no sulco transverso do <b>osso occipital</b>'}, familia='io-kenhub-uc07-an06',
     similares=PROP[-1]['similares'], causa=PROP[-1]['causa'], prevencao=PREV_IOCOM,
     memoria={'como_melhorou': 'IO conferido (máscaras q8/r8 presentes, seta e destaque verdes no seio, render a 390 px com máscara); o comentário que repetia o card transverso → sigmoide virou o sulco ósseo onde ele corre.', 'evidencia': {'comentario': 'composição q8/r8 inspecionada; io-render-metricas de 19/11 com mascara=true nos dois lados'}, 'validacao_davi': 'sem_validacao'})

# ---------- UC07 AN06 seios (AnKing Bootcamp) ----------
n = 1792351070557
ex = VIVO[n]['Extra']
item(n, campos={'Extra': troca_img(ex, 'khatlas-3030-en.jpg').replace(ST, 'display:block;width:100%;max-width:1400px;height:auto;margin:12px auto')},
     midia=[], familia='imagem-tamanho',
     causa='A figura do atlas era inserida com max-width 850 e largura fixa de 1039 px, e metade dela era espaço e rótulos fora do seio reto: o alvo ficava pequeno.',
     prevencao=PREV_IMG, memoria={'como_melhorou': 'Figura inteira do atlas, sem recorte (o recorte cortava rótulos), agora com largura total e sem o teto de 850 px/largura fixa de 1039 px; os três rótulos do card continuam.', 'evidencia': {'comentario': 'estilo trocado para width 100% até 1400 px; rótulos inteiros conferidos'}, 'validacao_davi': 'sem_validacao'})
AK.append(dict(nid=n, fonte='AnKing (Bootcamp Neurology)', campo='Extra', antes=ex, depois=PROP[-1]['campos']['Extra'], motivo='aumentar imagem (Davi): recorte e largura total; texto preservado'))

# ---------- UC07 AN01 reserva via eferente ----------
n = 1792588686967
txt = 'Na <b>via eferente visceral</b>, o primeiro neurônio sai do SNC e o corpo do segundo fica num {{c1::gânglio}} <u>fora do SNC</u>, de onde seu axônio segue até a víscera'
ext = 'In the somatic pathway a single motor neuron runs from the CNS to skeletal muscle<br><br>' + img('nebli-0911-cadeia-autonoma.jpg') + '<br><br>'
item(n, campos={'Text': txt, 'Extra': ext}, comandos=['comentario', 'escrita', 'multiplos'], reescrito=True, modelo={'tipo': 'T2', 'nid': '1793889229410'},
     comandos_evidencias={'comentario': {'motivo': 'Verso trocado: em vez de repetir a frente, contrasta com a via somática de um neurônio e diz por que o gânglio existe (divergência).'},
                          'escrita': {'motivo': 'Frente reescrita em frase (como Davi pediu em 17/11), sem a lacuna SNC e sem a lacuna gânglio autônomo, que saía do cognato pré-ganglionar.'},
                          'multiplos': {'motivo': 'Comando múltiplo cumprido pela frente reescrita, pelo verso novo e pela figura em largura total.'}},
     revisao_feedback={'lacunas': [{'resposta': 'gânglio', 'pista': 'o corpo do segundo fica num', 'alternativa': 'núcleo', 'porque_nao': 'Núcleo é agrupamento de corpos dentro do SNC, e a frente diz que este fica fora do SNC.'}],
                       'destaques': {'Text': [{'trecho': 'via eferente visceral', 'funcao': 'Situa o card na via visceral, que é o que separa esta cadeia de dois neurônios da via somática.'}], 'Extra': []},
                       'clareza': 'Contexto (via eferente visceral), ação (primeiro neurônio sai, segundo fica fora do SNC) e alvo (gânglio) em ordem natural, sem o cognato pré-ganglionar.'},
     familia='lacuna-cognato', causa='A frente cobrava SNC e gânglio autônomo com pré-ganglionar e pós-ganglionar visíveis: a segunda lacuna saía da raiz da palavra e a primeira era trivial.',
     prevencao=dict(gate='', nao_mecanizavel='Reconhecer cognato entre palavra visível e resposta (pré-ganglionar → gânglio) exige julgar raiz e afixo; o revisor faz pelo teste da derivação do APRENDIZADO-REVISOR.', indicacao='Tapar a lacuna e procurar a raiz da resposta em outra palavra da frente; se pré-ganglionar ou bulbopontino está visível, a lacuna não pode ser gânglio ou bulbopontino.', exemplo='o neurônio pré-ganglionar faz sinapse no {{c1::gânglio autônomo}} → o corpo do segundo neurônio fica num {{c1::gânglio}} fora do SNC'),
     memoria={'como_melhorou': 'A frente cobra só o gânglio a partir do mecanismo (segundo neurônio fora do SNC), sem cognato, e o verso contrasta com a via somática.', 'evidencia': {'comando:comentario,escrita,multiplos': 'frente, verso e figura alterados; lacuna tapada e confrontada com núcleo'}, 'validacao_davi': 'sem_validacao'})

n = 1792588687068
txt = 'No <b>giro frontal inferior</b> do cérebro, o ramo do sulco lateral que separa a parte triangular da opercular é o {{c1::ascendente}}.'
item(n, campos={'Text': txt}, comandos=['escrita'], reescrito=True, modelo={'tipo': 'T5', 'nid': '1790972069911'},
     comandos_evidencias={'escrita': {'motivo': 'A frente passa a dizer onde está (giro frontal inferior do cérebro) antes do ramo, como Davi pediu em 24/10, e mantém o critério que separa ascendente de anterior.'}},
     revisao_feedback={'lacunas': [{'resposta': 'ascendente', 'pista': 'separa a parte triangular da opercular', 'alternativa': 'anterior', 'porque_nao': 'O ramo anterior separa a parte orbital da triangular; entre a triangular e a opercular só passa o ascendente.'}],
                       'destaques': {'Text': [{'trecho': 'giro frontal inferior', 'funcao': 'Mostra de cara onde o card se passa, a região que tem os dois ramos e as três partes.'}]},
                       'clareza': 'Lido do nada, diz que é o cérebro e qual giro; o critério triangular × opercular leva a um único ramo.'},
     familia='contexto-ausente', causa='A frente partia do sulco lateral sem dizer em que região os ramos ficam, e lida do nada não situava a figura no cérebro.',
     prevencao=dict(gate='', nao_mecanizavel='Saber se o contexto basta para o card ser lido do nada exige julgamento do leitor; o gate não mede isso.', indicacao='Card de topografia começa pela região onde o achado fica (giro, lobo, órgão) e só depois nomeia o detalhe.', exemplo='O ramo do sulco lateral entre as partes triangular e opercular → No giro frontal inferior do cérebro, o ramo do sulco lateral que separa…'),
     memoria={'como_melhorou': 'O card abre no giro frontal inferior do cérebro, então é reconhecível sozinho; a pista triangular × opercular continua discriminando.', 'evidencia': {'comando:escrita': 'frente alterada; lacuna tapada e confrontada com anterior'}, 'validacao_davi': 'sem_validacao'})

# ---------- UC08 BC10 ----------
n = 1792659592302
ex = VIVO[n]['Extra']
item(n, campos={'Extra': 'Neural crest cells migrate into the developing gut and become enteric neurons and glia<br>The myenteric plexus lies between the circular and longitudinal muscle layers<br><br>' + img('coment2011-kh-plexo-mienterico.jpg') + '<br><br>'},
     comandos=['imagem'], comandos_evidencias={'imagem': {'motivo': 'O esquema SVG desenhado pelo executor (proibido) saiu; entrou a micrografia real do Kenhub com o plexo mientérico destacado entre as camadas musculares.', 'inspecao': 'myenteric-plexus Kenhub 680 px aberto: plexo em verde no detalhe ampliado, entre feixes musculares; legível a 382 px.', 'layout_alterado': True}},
     midia=['coment2011-kh-plexo-mienterico.jpg'], familia='imagem-desenhada', causa='Em 27/10 a figura pedida foi um esquema desenhado pelo executor, que a regra proíbe e que não mostrava o plexo real.',
     prevencao=dict(gate='imagens_cards.imagens_legiveis', indicacao='Figura sempre real (livro, lâmina, AnKing, Kenhub, Histology Guide); esquema desenhado pelo executor nunca entra.', exemplo='nebli-neural-crest-enteric-20261027.svg → micrografia Kenhub do plexo mientérico'),
     memoria={'como_melhorou': 'O verso mostra o plexo de verdade, entre as duas camadas musculares, e o texto diz de onde vêm seus neurônios.', 'evidencia': {'comando:imagem': 'figura aberta'}, 'validacao_davi': 'sem_validacao'})
AK.append(dict(nid=n, fonte='AnKing (Zanki Reproductive)', campo='Extra', antes=ex, depois=PROP[-1]['campos']['Extra'], motivo='comando de imagem: SVG desenhado trocado por micrografia real; verso em duas linhas'))

n = 1792659602979
ex = VIVO[n]['Extra']
item(n, campos={'Extra': 'Made mainly by S cells of the <b>duodenal</b> mucosa when acid arrives from the stomach<br>Acts mainly on pancreatic <b>duct</b> cells, whose bicarbonate neutralizes that acid<br><br>' + img('coment2011-celulas-s-duodeno.png') + '<br><br>'},
     comandos=['imagem'], comandos_evidencias={'imagem': {'motivo': 'O card não tinha figura; entrou o recorte do duodeno da figura de células secretoras (Andrew Powell, do AnKing) com as células S e a secretina.', 'inspecao': 'Recorte 696×405 aberto: Duodenum, S cells → Secretin legíveis a 382 px; recorte de região diferente da figura inteira usada em outro card do deck.', 'layout_alterado': True}},
     midia=['coment2011-celulas-s-duodeno.png'], familia='verso-onde', causa='O verso dizia o que a secretina faz, mas não deixava claro onde ela é produzida e onde age principalmente, que era o que Davi queria lembrar.',
     prevencao=dict(gate='', nao_mecanizavel='Saber qual pergunta o verso deixa no ar exige ler o card como aluno; o gate mede só tamanho e forma.', indicacao='Verso de hormônio diz em uma linha onde é feito (célula e órgão) e em outra onde age principalmente, com negrito nesses dois lugares.', exemplo='Acid entering the duodenum stimulates S cells… → Made mainly by S cells of the duodenal mucosa… / Acts mainly on pancreatic duct cells…'),
     memoria={'como_melhorou': 'O verso agora responde onde (mucosa duodenal, células S; ductos pancreáticos) com figura do duodeno.', 'evidencia': {'comentario': 'verso alterado', 'comando:imagem': 'recorte inspecionado'}, 'validacao_davi': 'sem_validacao'})
AK.append(dict(nid=n, fonte='AnKing (Zanki GI)', campo='Extra', antes=ex, depois=PROP[-1]['campos']['Extra'], motivo='comentário de Davi “falta colocar aonde principalmente”; figura do próprio acervo AnKing (recorte)'))

# ---------- UC07 AN03 tronco ----------
n = 1792696995880
item(n, campos={'Extra': troca_img(VIVO[n]['Extra'], 'coment2011-sulco-intermedio-posterior-bulbo.jpg')}, comandos=['imagem'],
     comandos_evidencias={'imagem': {'motivo': 'A figura destacava só o fascículo cuneiforme; a nova é a mesma vista posterior do Kenhub com seta e rótulo Sulco intermédio posterior na borda entre grácil e cuneiforme.', 'inspecao': 'Composição aberta a 382 px: seta termina na borda medial do fascículo cuneiforme (verde), rótulo legível; marca Kenhub preservada.', 'layout_alterado': True}},
     midia=['coment2011-sulco-intermedio-posterior-bulbo.jpg'], familia='imagem-alvo', causa='A figura mostrava a estrutura vizinha (fascículo cuneiforme) e não o sulco cobrado.', prevencao=PREV_IMG,
     memoria={'como_melhorou': 'O verso aponta o próprio sulco entre os dois fascículos.', 'evidencia': {'comando:imagem': 'composição inspecionada'}, 'validacao_davi': 'sem_validacao'})

n = 1792696998605
txt = '<u>Sem sulco lateral</u>, a <b>ponte</b> vira pedúnculo cerebelar {{c1::<b>médio</b>}} a partir da emergência do nervo {{c1::<b>trigêmeo</b>}}'
ext = 'The trigeminal root is only a conventional landmark between pons and peduncle<br><br>' + img('coment2011-ponte-trigemeo-921.jpg') + '<br><br>'
item(n, campos={'Text': txt, 'Extra': ext}, comandos=['escrita'], reescrito=True, modelo={'tipo': 'T5', 'nid': '1790972069911'},
     comandos_evidencias={'escrita': {'motivo': 'A frente cobrava bulbopontino e pontomesencefálico com ponte, bulbo e mesencéfalo escritos (cognato); agora ensina o limite lateral da ponte, que não sai das palavras visíveis, e os sulcos vão ao verso.'}},
     revisao_feedback={'lacunas': [{'resposta': '<b>médio</b>', 'pista': 'vira pedúnculo cerebelar', 'alternativa': 'inferior', 'porque_nao': 'O pedúnculo inferior vem do bulbo e o superior vai ao mesencéfalo; o que continua a ponte é o médio.'},
                                   {'resposta': '<b>trigêmeo</b>', 'pista': 'a partir da emergência do nervo', 'alternativa': 'facial', 'porque_nao': 'O facial emerge no sulco bulbopontino, abaixo da ponte; na face lateral da ponte só emerge o trigêmeo.'}],
                       'destaques': {'Text': [{'trecho': 'ponte', 'funcao': 'Marca de cara de que estrutura se fala, já que o card é sobre o limite dela.'},
                                              {'trecho': 'médio', 'funcao': 'Nome a lembrar em destaque, como nas edições de Davi; a pista (sem sulco lateral) fica sublinhada.'},
                                              {'trecho': 'trigêmeo', 'funcao': 'Nervo que marca o limite, o segundo nome a lembrar da mesma relação.'}], 'Extra': []},
                       'clareza': 'Contexto (face lateral da ponte, sem sulco), ação (continua como pedúnculo a partir de um nervo) e alvo (trigêmeo, médio) num único fato, mesmo índice.'},
     familia='lacuna-cognato', causa='Os nomes dos sulcos são formados pelas palavras ponte, bulbo e mesencéfalo que a frente já mostrava, então a lacuna saía por cognato e o card não ensinava a topografia da ponte.',
     prevencao=PROP[-5]['prevencao'] if False else dict(gate='', nao_mecanizavel='Cognato entre palavra visível e resposta exige julgar raiz; vale o teste da derivação do APRENDIZADO-REVISOR.', indicacao='Tapar a lacuna e procurar a raiz da resposta em outra palavra da frente; se pré-ganglionar ou bulbopontino está visível, a lacuna não pode ser gânglio ou bulbopontino.', exemplo='a ponte é separada do bulbo pelo sulco {{c1::bulbopontino}} → a partir do nervo {{c1::trigêmeo}} ela continua como pedúnculo cerebelar {{c1::médio}}'),
     midia=['coment2011-ponte-trigemeo-921.jpg'],
     memoria={'como_melhorou': 'O card ensina o limite lateral da ponte (trigêmeo, pedúnculo médio), que não sai por cognato; os sulcos bulbopontino e pontomesencefálico já têm frente própria no deck (1792332212625, 1792696993857, 1792332206475 e o IO 1792244778141).', 'evidencia': {'comando:escrita': 'frente reescrita; duas lacunas tapadas e confrontadas'}, 'validacao_davi': 'sem_validacao'})

# ---------- UC08 BC10 fístulas ----------
n = 1794322623244
txt = '<b>Hindgut fistulas</b>, when the <u>urorectal septum</u> fails, connect the rectum to:<br><br>Male: {{c1::<b>urethra</b>}} or {{c1::<b>bladder</b>}}<br>Female: {{c1::<b>vagina</b>}}'
ext = 'These organs come from the urogenital sinus, the front half of the cloaca that the septum should seal off<br>In girls the opening can also be the vestibule<br><br>' + img('bc10-cloaca-septacao.png') + '<br><br>'
item(n, campos={'Text': txt, 'Extra': ext}, comandos=['escrita'], reescrito=True, modelo={'tipo': 'T4', 'nid': '1792659588301'},
     comandos_evidencias={'escrita': {'motivo': 'A frase com três respostas soltas virou organizador por sexo com a causa (septo urorretal) visível; o negrito saiu do contexto e foi para os nomes a lembrar.'}},
     revisao_feedback={'lacunas': [{'resposta': 'urethra', 'pista': 'Male:', 'alternativa': 'prostate', 'porque_nao': 'A fístula liga a luz do reto a uma luz derivada do seio urogenital; a próstata é glândula, não luz que receba a fístula.'},
                                   {'resposta': 'bladder', 'pista': 'Male:', 'alternativa': 'ureter', 'porque_nao': 'O ureter vem do ducto mesonéfrico, não do seio urogenital que a septação separa do reto.'},
                                   {'resposta': 'vagina', 'pista': 'Female:', 'alternativa': 'vestibule', 'porque_nao': 'O vestíbulo também ocorre, mas a fonte da aula lista a fístula retovaginal; o verso registra o vestíbulo para não induzir erro.'}],
                       'destaques': {'Text': [{'trecho': 'Hindgut fistulas', 'funcao': 'Título que diz o eixo do organizador: fístulas do intestino posterior.'},
                                              {'trecho': 'urethra', 'funcao': 'Nome a lembrar, em destaque como nas edições de Davi do mastócito e do cerebelo.'},
                                              {'trecho': 'bladder', 'funcao': 'Nome a lembrar na linha masculina, o órgão que distingue retovesical.'},
                                              {'trecho': 'vagina', 'funcao': 'Nome a lembrar na linha feminina, o que separa as duas linhas.'}], 'Extra': []},
                       'clareza': 'Título com o eixo, causa sublinhada (septo urorretal) e uma linha por sexo; as respostas são órgãos derivados do seio urogenital.'},
     familia='negrito-resposta', causa='O negrito estava em Hindgut fistulas e rectum (contexto) e as três respostas vinham numa frase única, sem a causa e sem separar sexo.',
     prevencao=PREV_NEG, memoria={'como_melhorou': 'Organizador por sexo, causa visível e destaque nos nomes; o vestíbulo fica no verso.', 'evidencia': {'comentario': 'negrito analisado trecho a trecho', 'comando:escrita': 'frente reescrita'}, 'validacao_davi': 'sem_validacao'})

# ---------- UC07 AN04 sulco hipotalâmico ----------
n = 1794491811593
item(n, campos={'Text': VIVO[n]['Text'].replace('Na <b>parede lateral do III ventrículo</b>', 'Na parede lateral do <b>III ventrículo</b>'), 'Extra': troca_img(VIVO[n]['Extra'], 'coment2011-diencefalo-sulco-hipotalamico.jpg')}, comandos=['imagem'],
     reescrito=True, modelo={'tipo': 'T5', 'nid': '1790972069911'},
     revisao_feedback={'lacunas': [{'resposta': 'hipotalâmico', 'pista': 'vai do aqueduto cerebral ao forame interventricular', 'alternativa': 'limitante', 'porque_nao': 'O sulco limitante fica no assoalho do IV ventrículo; na parede lateral do III, do aqueduto ao forame interventricular, corre o sulco hipotalâmico.'}],
                       'destaques': {'Text': [{'trecho': 'III ventrículo', 'funcao': 'Situa o card na cavidade certa; a linha inteira em negrito virou só o nome da cavidade.'}], 'Extra': []},
                       'clareza': 'Contexto (parede lateral do III ventrículo), trajeto do aqueduto ao forame e alvo no fim; o verso diz o que fica acima e abaixo.'},
     comandos_evidencias={'imagem': {'motivo': 'A figura antiga era a parede do III ventrículo isolada, sem orientação; a nova é o corte sagital do encéfalo com tálamo acima e hipotálamo abaixo rotulados, a relação que o sulco marca.', 'inspecao': 'Recorte 1010×595 do khatlas-3255 aberto a 382 px: Thalamus, Hypothalamus, Interthalamic adhesion, Midbrain legíveis; região diferente do uso inteiro no deck.', 'layout_alterado': True}},
     midia=['coment2011-diencefalo-sulco-hipotalamico.jpg'], familia='imagem-alvo', causa='A figura isolada da parede do III ventrículo não deixava ver onde ficam tálamo e hipotálamo, que é o que dá sentido ao sulco.', prevencao=PREV_IMG,
     memoria={'como_melhorou': 'O verso mostra a vista medial onde o sulco separa tálamo de hipotálamo, como o texto do verso explica.', 'evidencia': {'comando:imagem': 'recorte inspecionado'}, 'validacao_davi': 'sem_validacao'})

# ---------- UC07 AN06 hemorragias (autoral; bom card) ----------
n = 1794495625017
txt = '<b>Espaços meníngeos</b>, o que sangra em cada um:<br><br>Artéria <u>meníngea média</u>: {{c1::<b>epidural</b>}}<br><u>Veias-ponte</u>: {{c1::<b>subdural</b>}}<br><u>Aneurisma</u> do polígono de Willis: {{c1::<b>subaracnóideo</b>}}'
ext = 'Artery outside the dura, veins crossing the dura–arachnoid interface, aneurysms inside the CSF space<br><br>' + img('coment2011-hemorragias-empilhado.png') + '<br><br>'
item(n, campos={'Text': txt, 'Extra': ext}, reescrito=True, modelo={'tipo': 'T4', 'nid': '1793784423639'},
     revisao_feedback={'lacunas': [{'resposta': 'epidural', 'pista': 'Artéria meníngea média', 'alternativa': 'subdural', 'porque_nao': 'A artéria corre no sulco do crânio, fora da dura, então o sangue descola a dura do osso e fica epidural.'},
                                   {'resposta': 'subdural', 'pista': 'Veias-ponte', 'alternativa': 'subaracnóideo', 'porque_nao': 'As veias-ponte rompem ao cruzar da aracnoide para a dura, e o sangue fica entre as duas, fora do líquor.'},
                                   {'resposta': 'subaracnóideo', 'pista': 'Aneurisma do polígono de Willis', 'alternativa': 'intraparenquimatoso', 'porque_nao': 'O polígono de Willis fica no espaço subaracnóideo da base, então o aneurisma sangra no líquor, não dentro do encéfalo.'}],
                       'destaques': {'Text': [{'trecho': 'Espaços meníngeos', 'funcao': 'Título que nomeia o eixo comum das três linhas: o espaço onde o sangue fica.'},
                                              {'trecho': 'epidural', 'funcao': 'Nome a lembrar; ao virar o card o olho cai na resposta da linha da artéria.'},
                                              {'trecho': 'subdural', 'funcao': 'Nome a lembrar na linha das veias-ponte, distinto do epidural pela fonte venosa.'},
                                              {'trecho': 'subaracnóideo', 'funcao': 'Nome a lembrar na linha do aneurisma, o espaço com líquor.'}], 'Extra': []},
                       'clareza': 'Título com o eixo, a fonte do sangramento sublinhada como pista em cada linha e o espaço na lacuna; o verso explica por que cada fonte cai naquele espaço.'},
     midia=['coment2011-hemorragias-empilhado.png'], familia='negrito-resposta',
     causa='O destaque estava só no título e o verso dizia onde o vaso fica sem dizer por que o sangue cai naquele espaço; a tabela de quatro colunas ficava minúscula no celular.',
     prevencao=PREV_NEG, memoria={'como_melhorou': 'Pista (fonte) sublinhada, resposta (espaço) em negrito, verso com o porquê de cada linha e a tabela reorganizada em três linhas legíveis (epidural, subdural, subaracnóideo).', 'evidencia': {'comentario': 'aumentar imagem: tabela empilhada inspecionada a 382 px; negrito analisado; comentário reescrito'}, 'validacao_davi': 'aprovado: “bom card” (ideia do organizador), com pedido de imagem, negrito e comentário'})

n = 1794495630217
ex = VIVO[n]['Extra']
novo = re.sub(r'(<br>\s*)+$', '', ex) + '<br><br>They are the superior cerebral veins that cross the subdural interface to reach the superior sagittal sinus<br><br>' + img('coment2011-veias-ponte-648.jpg') + '<br><br>'
item(n, campos={'Extra': novo}, midia=['coment2011-veias-ponte-648.jpg'], familia='imagem-alvo',
     causa='A figura do AnKing mostra o hematoma em crescente, mas não as veias que rompem; o card cobra as veias-ponte e não havia imagem delas.', prevencao=PREV_IMG,
     memoria={'como_melhorou': 'Além da figura original do AnKing (preservada), entra o recorte do atlas com as veias cerebrais superiores chegando ao seio sagital superior sob a dura rebatida.', 'evidencia': {'comentario': 'recorte khatlas-648 (região diferente do card do seio sagital) inspecionado a 382 px'}, 'validacao_davi': 'sem_validacao'})
AK.append(dict(nid=n, fonte='AnKing (Zanki Neuro Pathology)', campo='Extra', antes=ex, depois=novo, motivo='Davi: “COLOCAR IMAGEM DESSAS VEIAS TB”; figura AnKing preservada, segunda figura e uma linha acrescentadas'))

# ---------- UC08 AN13 peritônio ----------
def troca(n, f, motivo, inspecao, causa, como):
    item(n, campos={'Extra': troca_img(VIVO[n]['Extra'], f)}, comandos=['imagem'], midia=[f], familia='imagem-alvo-peritonio',
         comandos_evidencias={'imagem': {'motivo': motivo, 'inspecao': inspecao, 'layout_alterado': True}}, causa=causa, prevencao=PREV_IMG,
         similares={'busca': 'Mídia de todas as 118 notas com a tag da aula 13 (peritônio) contada por arquivo para achar figura repetida', 'nids': [1794688538288, 1794688538535, 1794688986933, 1794850943019, 1794688547763, 1794747092227, 1794688543090, 1794688545432, 1794688535188, 1794688540912, 1794688547189, 1794688547510, 1794688536712, 1794850942873, 1790972070012, 1794688534688, 1794688823157], 'corrigidos': [1794688538288, 1794688986933, 1794850943019, 1794688547763, 1794747092227, 1794688543090]},
         memoria={'como_melhorou': como, 'evidencia': {'comando:imagem': inspecao}, 'validacao_davi': 'sem_validacao'})
troca(1794688538288, 'coment2011-omento-maior-prometheus.png', 'A figura dos ligamentos do estômago (repetida em outro card) não mostrava a fixação no colo; o recorte sagital do Prometheus da aula mostra estômago, ligamento gastrocólico, colo transverso e omento maior rotulados.',
      'Recorte da lâmina 15 (Prometheus, plano sagital mediano) aberto a 382 px: rótulos Estômago, Ligamento gastrocólico, Colo transverso, Omento maior legíveis; marcação vermelha do slide removida.',
      'A figura era a mesma do organizador de ligamentos do estômago e, vista de frente, não mostrava o omento descendo e voltando ao colo transverso.', 'O verso mostra em corte sagital o omento maior saindo do estômago e se prendendo ao colo transverso.')
troca(1794688986933, 'coment2011-kh-gastrocolico-mesocolo.jpg', 'A figura inteira da bolsa (repetida no card das paredes) tinha 20 rótulos; o recorte mostra só o colo transverso com Transverse mesocolon e Gastrocolic ligament rotulados.',
      'Recorte y800–1330 do Kenhub aberto a 382 px: Transverse mesocolon, Gastrocolic ligament, Transverse colon, Greater omentum legíveis; marca preservada.',
      'A mesma figura de 20 rótulos servia a dois cards e o colo transverso ficava num canto, pequeno.', 'O verso foca o colo transverso com as duas pregas cobradas rotuladas.')
troca(1794850943019, 'coment2011-kh-bolsa-paredes.jpg', 'A figura inteira de 20 rótulos virou o recorte da metade de cima: bolsa aberta com parede posterior do estômago, forame omental, pâncreas, ligamento gastroesplênico e baço, o que a frente e o verso citam.',
      'Recorte y40–872 do Kenhub aberto a 382 px: Posterior wall of stomach, Omental foramen, Gastrosplenic ligament, Pancreas legíveis; região diferente do recorte do colo transverso (1794688986933); restam segmentos curtos de linhas-guia no canto inferior esquerdo.',
      'Vista de frente com o estômago rebatido não mostra paredes anterior, posterior e superior; o corte sagital é o que mostra.', 'O verso mostra a bolsa em corte com o estômago e o omento menor na frente, o pâncreas atrás e o fígado em cima.')
troca(1794688547763, 'coment1711-fossas.png', 'A foto (vasos epigástricos inferiores e anel inguinal profundo rotulados) é a certa para este card; o defeito era a mesma foto no organizador das fossas, que agora tem a foto das três fossas. O recorte focal foi descartado porque deixava linhas-guia sem rótulo.',
      'Foto BlueLink inteira aberta a 382 px: Inferior epigastric vessels, Deep inguinal ring, Round ligament e Rectus abdominis com rótulo completo; única no deck depois da troca do organizador.',
      'A mesma foto servia ao organizador das fossas e a este card, e os vasos ficavam pequenos no meio de rótulos de outras estruturas.', 'O verso mantém a foto dos vasos que a prega lateral recobre, agora única no deck; a repetição foi resolvida no organizador das fossas.')
PROP[-1]['comandos_evidencias']['imagem'].update(ja_atendido_conferido=True, layout_alterado=False)
troca(1794747092227, 'coment2011-fossas-cadaver.png', 'A foto antiga mostrava vasos e anel, não as fossas; a foto de cadáver da lâmina 24 tem as três fossas rotuladas (supravesical, inguinal medial, inguinal lateral).',
      'Recorte da lâmina 24 (foto da Profa. Castelucci) aberto a 382 px: os três rótulos de fossa legíveis com setas; diferente do Netter usado nas IO das fossas.',
      'A figura selecionada mostrava recessos e vasos, não as fossas, e repetia a do card da prega lateral.', 'O verso mostra as três fossas rotuladas na peça da aula.')
n = 1794688543090
item(n, campos={'Extra': 'Breathing draws the fluid up to the diaphragm, where gaps between its mesothelial cells open into lymphatics<br>That is why peritonitis often ends in a subphrenic abscess<br><br>' + img('coment2011-kh-diafragma-face-abdominal.jpg') + '<br><br>'},
     comandos=['comentario', 'imagem'], midia=['coment2011-kh-diafragma-face-abdominal.jpg'], familia='imagem-alvo-peritonio',
     comandos_evidencias={'comentario': {'motivo': 'O verso repetia o card das células de defesa; agora explica por que o diafragma absorve (respiração aspira o líquido, estomas abrem nos linfáticos) e a consequência clínica.'},
                          'imagem': {'motivo': 'O esquema de drenagem (repetido em outro card) virou a face abdominal do diafragma do Kenhub, a superfície que absorve.', 'inspecao': 'Kenhub diaphragm 680 px aberto: face inferior do diafragma em verde, legível a 382 px; marca preservada.', 'layout_alterado': True}},
     causa='O verso falava de leucócitos (assunto de outro card) e a figura de drenagem era a mesma do card do recesso hepatorrenal, sem mostrar a superfície que absorve.',
     prevencao=PREV_IMG, memoria={'como_melhorou': 'Verso com o mecanismo da absorção diafragmática e a figura da superfície onde ela ocorre.', 'evidencia': {'comando:comentario': 'verso trocado', 'comando:imagem': 'figura inspecionada'}, 'validacao_davi': 'sem_validacao'})
n = 1794688544613
txt = 'Como banha todas as vísceras, o <b>líquido peritoneal</b> <u>patrulha a cavidade</u> com {{c1::macrófagos}} e {{c1::linfócitos}}'
ext = 'It is a plasma filtrate like interstitial fluid: water, proteins and electrolytes<br>Neutrophils pour in only when peritonitis starts<br><br>'
item(n, campos={'Text': txt, 'Extra': ext}, comandos=['comentario', 'escrita'], reescrito=True, modelo={'tipo': 'T5', 'nid': '1792659604802'},
     comandos_evidencias={'comentario': {'motivo': 'O verso deixou de repetir ascite e passou a dar a composição (que saiu da frente) e o vizinho que confunde (neutrófilo só na peritonite).'},
                          'escrita': {'motivo': 'A frente começava por um parêntese de composição; agora diz por que há células (o líquido banha as vísceras) e cobra as duas células.'}},
     revisao_feedback={'lacunas': [{'resposta': 'macrófagos', 'pista': 'patrulha a cavidade', 'alternativa': 'neutrófilos', 'porque_nao': 'No líquido normal quase não há neutrófilos; eles chegam só na peritonite, como o verso diz, e a lâmina 18 lista macrófagos e linfócitos.'},
                                   {'resposta': 'linfócitos', 'pista': 'patrulha a cavidade', 'alternativa': 'eosinófilos', 'porque_nao': 'Eosinófilo não é célula residente do líquido peritoneal normal; a fonte da aula cita macrófagos e linfócitos.'}],
                       'destaques': {'Text': [{'trecho': 'líquido peritoneal', 'funcao': 'Mostra de cara o objeto do card, o líquido que banha as serosas.'}], 'Extra': []},
                       'clareza': 'Começa pela razão (banha todas as vísceras), diz a ação (patrulha a cavidade) e cobra as duas células residentes no mesmo índice.'},
     familia='escrita-parentese', causa='A frente abria com um parêntese de composição e dizia células de defesa sem o porquê; o verso falava de ascite, assunto lateral.',
     prevencao=dict(gate='', nao_mecanizavel='Saber se a frente abre pelo porquê ou por uma lista entre parênteses é julgamento de escrita; o lint mede tamanho e pontuação, não ordem.', indicacao='Frente começa pelo porquê ou pelo contexto em frase; composição e listas entre parênteses vão ao verso.', exemplo='Parecido com o líquido intersticial (água, proteínas, eletrólitos), o líquido peritoneal… → Como banha todas as vísceras, o líquido peritoneal patrulha a cavidade com…'),
     memoria={'como_melhorou': 'Frente com o porquê e as duas células; composição e vizinho que confunde no verso.', 'evidencia': {'comando:comentario,escrita': 'frente e verso alterados; lacunas tapadas e confrontadas'}, 'validacao_davi': 'sem_validacao'})
n = 1794688823157
txt = '<b>Mesos</b>, pela relação anatômica:<br><br>Suspende as alças do <u>delgado</u>: {{c1::<b>mesentério</b>}}<br>Divide o abdômen em <u>dois andares</u>: {{c1::<b>mesocolo transverso</b>}}<br>Prende a alça da <u>fossa ilíaca esquerda</u>: {{c1::<b>mesocolo sigmoide</b>}}'
item(n, campos={'Text': txt}, reescrito=True, modelo={'tipo': 'T4', 'nid': '1793784423639'},
     revisao_feedback={'lacunas': [{'resposta': 'mesentério', 'pista': 'Suspende as alças do', 'alternativa': 'mesocolo', 'porque_nao': 'Mesocolo prende partes do colo; o que suspende as alças do delgado é o mesentério.'},
                                   {'resposta': 'mesocolo transverso', 'pista': 'Divide o abdômen em', 'alternativa': 'omento maior', 'porque_nao': 'O omento maior pende do estômago à frente das alças; a raiz que separa supra e inframesocólico é o mesocolo transverso.'},
                                   {'resposta': 'mesocolo sigmoide', 'pista': 'Prende a alça da', 'alternativa': 'mesoapêndice', 'porque_nao': 'O mesoapêndice fica na fossa ilíaca direita e prende o apêndice; a alça da fossa ilíaca esquerda é o sigmoide.'}],
                       'destaques': {'Text': [{'trecho': 'Mesos', 'funcao': 'Título que nomeia o eixo: as pregas que prendem víscera à parede posterior.'},
                                              {'trecho': 'mesentério', 'funcao': 'Nome a lembrar em destaque, como nas edições de Davi; a pista da linha fica sublinhada.'},
                                              {'trecho': 'mesocolo transverso', 'funcao': 'Nome a lembrar da linha dos dois andares, o que separa a cavidade.'},
                                              {'trecho': 'mesocolo sigmoide', 'funcao': 'Nome a lembrar da linha da fossa ilíaca esquerda.'}]},
                       'clareza': 'Título com o eixo, uma linha por meso com a pista anatômica sublinhada e o nome em negrito dentro da lacuna.'},
     familia='negrito-resposta', causa='Em 17/11 o negrito foi para as pistas (delgado, dois andares, fossa ilíaca esquerda) e Davi reprovou de novo: nas edições dele o negrito vai no nome que importa e a pista fica sublinhada.',
     prevencao=PREV_NEG, memoria={'como_melhorou': 'Mesmo padrão das edições de Davi (1793784423639, 1794245993191): pista sublinhada, nome a lembrar em negrito.', 'evidencia': {'comentario': 'negrito analisado trecho a trecho'}, 'validacao_davi': 'reprovado: “negrito” repetido após a correção de 17/11'})
n = 1794688539561
IOST = 'display:block;width:100%;max-width:100%;height:auto'
item(n, campos={'Image': f'<img style="{IOST}" src="coment2011-gastrofrenico-cadaver.png">', 'Question Mask': f'<img style="{IOST}" src="coment2011-gastrofrenico-q.svg">',
                'Answer Mask': f'<img style="{IOST}" src="coment2011-gastrofrenico-a.svg">', 'Original Mask': f'<img style="{IOST}" src="coment2011-gastrofrenico-o.svg">'},
     comandos=['escrita'], midia=['coment2011-gastrofrenico-cadaver.png', 'coment2011-gastrofrenico-q.svg', 'coment2011-gastrofrenico-a.svg', 'coment2011-gastrofrenico-o.svg'], familia='io-kenhub',
     comandos_evidencias={'escrita': {'io_kenhub': True, 'motivo': 'E em IO = trocar a figura; o Kenhub local não tem o ligamento gastrofrênico, então, pela decisão de Davi de 20/11 (F-20261120-CLAUDE-10, figura de outra fonte), o IO passou do esquema do slide para a peça de cadáver da aula (lâmina 11, Profa. Castelucci), com a máscara sobre o rótulo da fonte e a seta até o alfinete vermelho no ligamento.',
                                      'inspecao': 'Frente e verso compostos e abertos a 382 px: na frente, caixa vermelha sobre o rótulo e seta terminando no alfinete vermelho entre fundo gástrico e diafragma; no verso, rótulo Ligamento gastrofrênico legível no lugar da caixa.', 'layout_alterado': True}},
     causa='O IO foi montado sobre o esquema do slide com o rótulo fora da figura e a seta longa; a regra pede Kenhub, que não tem esta estrutura, e o esquema não mostra o ligamento real.',
     prevencao=dict(gate='', nao_mecanizavel='A existência da estrutura no acervo Kenhub só se verifica procurando; não há índice completo de estruturas do abdome.', indicacao='E em IO sem a estrutura no Kenhub: usar a peça real da aula ou atlas, máscara sobre o rótulo da própria fonte e seta terminando na estrutura; conferir ponta e os dois lados.', exemplo='esquema do slide 10 com caixa longe → foto de cadáver do slide 11 com o alfinete no ligamento gastrofrênico'),
     memoria={'como_melhorou': 'A pergunta agora aponta o ligamento na peça real da aula (alfinete entre fundo e diafragma), e a resposta aparece no rótulo da própria fonte.', 'evidencia': {'comando:escrita': 'composições q/a inspecionadas a 382 px; ponta no alfinete vermelho'}, 'validacao_davi': 'sem_validacao'})

# ---------- similares: negrito UC07 AN01 ----------
NEG = {1792330083060: ('<b>componentes anatômicos</b> do sistema nervoso periférico', 'componentes anatômicos do <b>sistema nervoso periférico</b>'),
       1792330085487: ('<b>pares</b> de nervos cranianos e {{c2::31}} pares de nervos espinais', 'pares de nervos <b>cranianos</b> e {{c2::31}} pares de nervos <b>espinais</b>'),
       1792330088703: ('Os <b>dois tipos principais</b> de plexo', 'Os dois tipos principais de <b>plexo</b>'),
       1792330091911: ('a <b>camada</b> de tecido conjuntivo que envolve a superfície externa', 'a camada de tecido conjuntivo que envolve a <b>superfície externa</b>'),
       1792330247311: ('é <b>responsável</b> por funções superiores', 'é responsável por <b>funções superiores</b>'),
       1792330248910: ('participa do <b>controle</b> de funções vitais automáticas', 'participa do controle de <b>funções vitais automáticas</b>'),
       1792330250536: ('Os <b>dois hemisférios</b> do cérebro são conectados por um grande feixe de substância branca', 'Os dois hemisférios do cérebro são conectados por um grande feixe de <b>substância branca</b>'),
       1792330250885: ('<b>Cada hemisfério cerebral</b> tem cinco lobos', 'Cada hemisfério cerebral tem <b>cinco lobos</b>'),
       1792330251211: ('<b>não</b> é visível', '<b>não é visível</b>'),
       1793966747232: ('<b>Qual estrutura a seta indica?</b>', 'Qual estrutura a seta indica?')}
for nid, (a, b) in NEG.items():
    t = AN01[nid]['Text']; assert t.count(a) == 1, (nid, a)
    SIM.append(dict(nid=nid, campos={'Text': t.replace(a, b)}, motivo='Negrito saiu da palavra genérica e foi para o termo que discrimina a resposta (Davi: “esse deck todo tá com negrito zuado”).', criterio='negrito em palavra genérica ou na pergunta inteira', similar_de=1792330252735))
for nid in (1793889229464, 1794790683589, 1794790683639):
    t = AN01[nid]['Text']
    t2 = t
    for a, b in (('<b>Ver a trajetória</b>', '<b>Ver</b> a trajetória'), ('<b>Planejar a ação</b>', '<b>Planejar</b> a ação'), ('<b>Comando voluntário</b>', '<b>Comando</b> voluntário'), ('<b>Coordenar o movimento</b>', '<b>Coordenar</b> o movimento')):
        t2 = t2.replace(a, b)
    assert t2 != t
    SIM.append(dict(nid=nid, campos={'Text': t2}, motivo='Critério inteiro em negrito em cada linha (excesso_negrito); fica só o verbo que separa as linhas.', criterio='linha de organizador com critério inteiro em negrito', similar_de=1792330252735))
for nid, t in AN01.items():
    VAR[str(nid)] = {'avaliacoes': 1, 'decisao': 'corrigido' if nid in NEG or nid in (1793889229464, 1794790683589, 1794790683639) else 'bom'}

# ---------- similares: comentários dos IO da UC07 AN06 ----------
IOC = {1792244842792: 'Fenda mediana entre os dois <b>tálamos</b> e o hipotálamo',
       1792338033014: 'Atravessa o mesencéfalo cercado pela <b>substância cinzenta periaquedutal</b>',
       1792344606194: 'Seu assoalho é a <b>fossa romboide</b>, formada pela ponte e pelo bulbo',
       1792345648666: 'Lâmina dupla estendida entre o corpo caloso e o <b>fórnix</b>',
       1792345658073: 'Entra no ventrículo lateral pela <b>fissura corióidea</b>, ao longo do fórnix',
       1792348883408: 'Pende da <b>tela corióidea</b> no teto do terceiro ventrículo',
       1792351060502: 'Entram no seio sagital superior em <b>ângulo oblíquo</b>, contra o fluxo do seio',
       1792351073200: 'Fica sobre a <b>protuberância occipital interna</b> (tórcula de Herófilo)',
       1792351099302: 'Formada pela união das duas <b>veias cerebrais internas</b>, sob o esplênio',
       1792439719056: 'De fora para dentro: <b>dura-máter</b>, aracnoide e pia-máter',
       1792439723323: 'Continua-se com a <b>dura-máter espinal</b> no forame magno',
       1792446784067: 'Abre-se no <b>ângulo pontocerebelar</b>, onde aflora um tufo de plexo corióideo',
       1792446785645: 'Alarga-se em <b>cisternas</b> onde o encéfalo se afasta do crânio',
       1792572870740: 'Abre-se por clivagem na camada de <b>células da borda dural</b>',
       1792572870741: 'Avascular, fica encostada na dura pela <b>pressão do líquor</b>',
       1792572870734: 'Corre na junção da <b>foice do cérebro</b> com o tentório',
       1792572870735: 'Corre na <b>margem livre inferior</b> da foice do cérebro',
       1792572870739: 'Sua sensibilidade vem sobretudo do <b>nervo trigêmeo</b>',
       1792572870704: 'Cavidade em <b>C</b> dentro de cada hemisfério, acompanhando o núcleo caudado',
       1792572870743: 'Acompanha os vasos para dentro do córtex, formando o <b>espaço perivascular</b>',
       1792438782175: 'Tem a <b>cabeça do núcleo caudado</b> na parede lateral',
       1792341676005: 'Ramo da <b>artéria maxilar</b> que entra no crânio pelo forame espinhoso',
       1792446793093: 'Maior cisterna, entre cerebelo e bulbo: local da punção <b>suboccipital</b>'}
for nid, linha in IOC.items():
    SIM.append(dict(nid=nid, campos={'Extra': linha}, motivo='Comentário do IO repetia fato que é cloze de outro card do deck, era vago ou não combinava com a figura (pia-máter craniana com ligamento denticulado); trocado por fato novo, em português, com um negrito.',
                    criterio='comentário de IO que repete card do deck ou não combina com a vista', similar_de=1792351068777, antes=AN06[nid]['Extra']))
for nid, f in AN06.items():
    if 'MascaraP' in f:
        VAR[str(nid)] = {'avaliacoes': 1, 'decisao': 'corrigido' if nid in IOC or nid in (1792351068777, 1792572870733) else 'bom (máscaras presentes; comentário com fato próprio)'}
# ---------- similares: figuras repetidas no peritônio (aula 13) ----------
AN13 = {n['noteId']: {k: v['value'] for k, v in n['fields'].items()} for n in json.load(open(P/'g4-an13.json'))}
REP = {1794688535188: ('coment2011-pregas-sagital-kh.jpg', 'kh-bolsa-relacoes também em 1794688540912 (que fica com ela); organizador de mesos/omentos/ligamentos ganha o corte sagital do Kenhub com o peritônio em azul formando cada prega'),
       1794688547189: ('coment2011-kh-prega-umbilical-mediana.jpg', 'coment1711-pregas também em 1794688547510 (que fica com ela); prega mediana ganha o Kenhub com o ligamento umbilical mediano (úraco) em verde'),
       1794688536712: ('coment2011-kh-colica-media.jpg', 'fig08-mesocolo também em 1794850942873; card das cólicas médias ganha o Kenhub com a artéria cólica média em verde dentro do mesocolo transverso'),
       1794850942873: ('coment2011-kh-raiz-mesocolo-transverso.jpg', 'fig08-mesocolo também em 1794688536712; card da raiz ganha o Kenhub com a raiz do mesocolo transverso em verde cruzando pâncreas e duodeno'),
       1790972070012: ('coment2011-kh-mesenterio-raiz.jpg', 'cadaver-mesenterio em 3 notas; este card (raiz oblíqua da flexura duodenojejunal à junção ileocecal) ganha o Kenhub com o mesentério e sua raiz em verde'),
       1794688534688: ('coment2011-kh-arterias-jejunais-mesenterio.jpg', 'cadaver-mesenterio em 3 notas; card da lâmina dupla que leva vasos ganha o Kenhub com as artérias jejunais correndo dentro do mesentério')}
for nid, (f, why) in REP.items():
    SIM.append(dict(nid=nid, campos={'Extra': troca_img(AN13[nid]['Extra'], f)}, motivo='Figura repetida no deck (' + why + '). Aberta a 382 px: alvo destacado e legível; marca Kenhub preservada.',
                    criterio='mesma figura em dois ou mais cards do deck do peritônio', similar_de=1794747092227, midia=[f]))
    VAR[str(nid)] = {'avaliacoes': 2, 'decisao': 'corrigido'}
for nid in (1794688540912, 1794688547510, 1794688823157):
    VAR[str(nid)] = {'avaliacoes': 2, 'decisao': 'bom: fica com a figura, agora única no deck'}

json.dump(PROP, open(P/'propostas-G4.json', 'w'), ensure_ascii=False, indent=1)
json.dump(SIM, open(P/'similares-G4.json', 'w'), ensure_ascii=False, indent=1)
json.dump(VAR, open(P/'varredura-G4.json', 'w'), ensure_ascii=False, indent=1)
json.dump(AK, open(P/'relatorio-anking-G4.json', 'w'), ensure_ascii=False, indent=1)
json.dump([], open(P/'novas-G4.json', 'w'))
print(len(PROP), 'propostas;', len(SIM), 'similares;', len(VAR), 'na varredura;', len(AK), 'AnKing')
