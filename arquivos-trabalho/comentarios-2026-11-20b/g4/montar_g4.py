"""G4 (rodada 20/11b, UC07): monta propostas-G4.json e similares-G4.json e roda os testes locais. Não escreve no Anki."""
import json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P.parents[1]))
from nebli.revisao_feedback import conferir, comandos_cumpridos, hash_campos, texto
from nebli.qualidade_comentarios import excesso_negrito, verso_com_hifen

R = {i['nid']: i for i in json.loads((P / 'RODADA.json').read_text())['itens']}
ST = 'style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto"'
def img(f): return f'<img src="{f}" {ST}>'
SEMV = 'sem_validacao: correção do executor, ainda sem X/gostei de Davi'
BUSCA = 'leitura do deck vivo da aula (notesInfo em lote dos subdecks AN03/AN04, 877 notas) procurando o mesmo defeito; varredura lateral fica com o principal'

def frente_sem_lacuna(t):
    return texto(re.sub(r'\{\{c\d+::.*?\}\}', '', t, flags=re.S))

P_ = []

# 1) 1792332212625 — "NEGRITO" + comando imagem
t1 = 'Os nervos abducente, facial e vestibulococlear (<u>VI, VII e VIII</u>) emergem, do medial para o lateral, do sulco {{c1::<b>bulbo-pontino</b>}}'
e1 = ('A <b>cerebellopontine angle</b> tumor compresses VII and VIII together, since they emerge side by side here<br><br>'
      + img('coment2011b-g4-nervos-vi-vii-viii.png') + '<br><br>')
P_.append(dict(nid=1792332212625, campos={'Text': t1, 'Extra': e1},
  comandos=['imagem'],
  comandos_evidencias={'imagem': {
    'motivo': 'A figura antiga (kh-nervus-vestibulocochlearis) era a base inteira do encéfalo com só o VIII em verde e o sulco minúsculo; entrou recorte focal do atlas Kenhub 397 (lado esquerdo, sem linhas de chamada) com o sulco e os três nervos rotulados em português.',
    'inspecao': 'Aberta com Read: 720x722, junção ponte-bulbo no centro; rótulos Abducente (VI), Facial (VII), Vestibulococlear (VIII) e Sulco bulbo-pontino em Arial Bold 30 px (~16 px a 390 px), ponto de cada rótulo sobre a raiz certa (VI junto à pirâmide, VII acima do VIII, lateral); sem legenda nem fonte embaixo; atlas 397 não aparece em nenhum card de estudo (findNotes).',
    'layout_alterado': True}},
  reescrito=True, modelo={'tipo': 'T5', 'nid': '1790981519924'},
  familia='negrito-pista-nome-uc07',
  causa='O card foi traduzido do Kenhub com o negrito herdado no primeiro nervo da lista (abducente (VI)), que não discrimina nada e deixa os outros dois nervos e o nome a lembrar sem destaque; a figura era a base inteira do encéfalo, com o alvo (sulco) ilegível.',
  prevencao={'gate': 'excesso_negrito', 'nao_mecanizavel': 'O gate só conta negrito; ver que o destaque caiu num item arbitrário da lista exige olhar o que ele discrimina.',
    'indicacao': 'Na tradução do Kenhub, o negrito vai para o nome a lembrar e o sublinhado para a pista inteira (os três nervos), nunca para o primeiro item de uma lista.',
    'exemplo': 'Os <b>nervos abducente (VI)</b>, facial (VII) e vestibulococlear (VIII) emergem do sulco {{c1::bulbo-pontino}} → Os nervos abducente, facial e vestibulococlear (<u>VI, VII e VIII</u>) emergem … do sulco {{c1::<b>bulbo-pontino</b>}}'},
  criterio_lateral={'texto': 'Negrito herdado num item arbitrário de uma lista (o primeiro de três nervos), em vez da pista sublinhada e do nome a lembrar', 'dimensao': 'negrito_sublinhado'},
  memoria={'como_melhorou': 'Pista (VI, VII, VIII) sublinhada, nome em negrito na lacuna, ordem medial→lateral na frente, verso com a consequência clínica e figura focal rotulada.',
    'evidencia': {'NEGRITO': 'destaque movido para pista e nome (padrão das edições de Davi 1794245993191 e 1794688823157)', 'comando:imagem': 'coment2011b-g4-nervos-vi-vii-viii.png'},
    'validacao_davi': SEMV},
  midia=['coment2011b-g4-nervos-vi-vii-viii.png'],
  revisao_feedback={'lacunas': [{'resposta': '<b>bulbo-pontino</b>',
      'pista': 'Os nervos abducente, facial e vestibulococlear ( VI, VII e VIII ) emergem, do medial para o lateral, do sulco',
      'alternativa': 'ângulo pontocerebelar',
      'porque_nao': 'O ângulo pontocerebelar não é um sulco e não recebe o VI, que sai junto à pirâmide; só o sulco bulbo-pontino dá saída aos três (Machado, p. 49).'}],
    'destaques': {'Text': [{'trecho': 'bulbo-pontino', 'funcao': 'Nome a lembrar em negrito dentro da lacuna, como nas edições de Davi; o olho cai nele ao virar.'}],
                  'Extra': [{'trecho': 'cerebellopontine angle', 'funcao': 'Gancho do verso: o lugar onde VII e VIII ficam juntos e por isso são comprimidos juntos.'}]},
    'clareza': 'Contexto (os três nervos com número) visível e sublinhado, ordem medial→lateral, lacuna só no nome do sulco; nenhuma palavra visível tem a raiz bulbo ou ponte; verso dá a consequência em uma linha.'}))

# 2) 1792343756253 — comando imagem
t2 = 'O <b>nervo hipoglosso</b> emerge do bulbo entre a <u>pirâmide</u> e a {{c1::oliva}}'
e2 = ('Like a spinal ventral root, this purely <b>somatic motor</b> nerve leaves near the midline, through the preolivary sulcus<br><br>'
      + img('coment2011b-g4-hipoglosso-oliva.png') + '<br><br>')
P_.append(dict(nid=1792343756253, campos={'Text': t2, 'Extra': e2},
  comandos=['imagem'],
  comandos_evidencias={'imagem': {
    'motivo': 'A figura antiga (kh-hypoglossal-nerve) mostrava o trajeto do XII no pescoço, sem bulbo, pirâmide nem oliva; entrou o recorte da lupa do Kenhub (sulco pré-olivar em verde) com pirâmide, oliva, sulco e nervo rotulados em português.',
    'inspecao': 'Aberta com Read: 720x767, face anterior do bulbo ampliada; as radículas do XII saem do sulco verde entre a pirâmide (medial) e a oliva (lateral); rótulos Nervo hipoglosso, Pirâmide, Oliva, Sulco lateral anterior em 30 px (~16 px a 390 px); sem fonte embaixo. A figura-base é a mesma do IO do sulco pré-olivar, mas este recorte focal rotulado não está em outro card.',
    'layout_alterado': True}},
  reescrito=True, modelo={'tipo': 'T5', 'nid': '1792659604802'},
  familia='figura-errada-uc07-texto',
  causa='A figura foi escolhida pelo slug do nervo (hypoglossal-nerve), que no Kenhub é o trajeto cervical; o card fala da emergência no bulbo. Além disso, se origina confunde origem real (núcleo no assoalho do IV ventrículo) com origem aparente.',
  prevencao={'gate': '', 'nao_mecanizavel': 'Saber se a figura mostra o segmento do nervo que a frente cita (emergência × trajeto) exige ler a frente e olhar a figura juntos.',
    'indicacao': 'Card de emergência de nervo craniano leva figura da face do tronco com o sulco de saída e os dois vizinhos da frente rotulados, nunca a figura do trajeto periférico do nervo.',
    'exemplo': 'kh-hypoglossal-nerve.jpg (pescoço) → coment2011b-g4-hipoglosso-oliva.png (pirâmide, oliva, sulco e radículas)'},
  criterio_lateral={'texto': 'Figura escolhida pelo nome da estrutura mostra outro segmento dela (trajeto periférico) e não a relação que a frente cobra (emergência entre dois vizinhos)', 'dimensao': 'imagem'},
  memoria={'como_melhorou': 'Figura da relação cobrada, emerge no lugar de se origina, verso com o porquê da posição (coluna motora somática).',
    'evidencia': {'comando:imagem': 'coment2011b-g4-hipoglosso-oliva.png'}, 'validacao_davi': SEMV},
  midia=['coment2011b-g4-hipoglosso-oliva.png'],
  revisao_feedback={'lacunas': [{'resposta': 'oliva', 'pista': 'O nervo hipoglosso emerge do bulbo entre a pirâmide e a',
      'alternativa': 'fissura mediana anterior',
      'porque_nao': 'A fissura mediana fica medial à pirâmide, separando as duas pirâmides; o vizinho lateral do sulco de saída do XII só pode ser a oliva.'}],
    'destaques': {'Text': [{'trecho': 'nervo hipoglosso', 'funcao': 'Objeto do card em negrito: diz ao bater o olho de que nervo se trata.'}],
                  'Extra': [{'trecho': 'somatic motor', 'funcao': 'O porquê da posição: nervo motor somático sai perto da linha média, como raiz ventral.'}]},
    'clareza': 'Contexto (bulbo) e o vizinho medial sublinhado ficam visíveis; a lacuna cobra só o vizinho lateral; emerge corrige a imprecisão de origem; verso explica por que sai ali.'}))

# 3) 1792345641471 — comando imagem
t3 = 'A face <u>ventral</u> do <b>tálamo</b> é limitada pelo sulco {{c1::hipotalâmico}}'
e3 = ('Just above it, the two thalami are often joined across the third ventricle by the <b>interthalamic adhesion</b><br><br>'
      + img('coment2011b-g4-sulco-hipotalamico.png') + '<br><br>')
P_.append(dict(nid=1792345641471, campos={'Text': t3, 'Extra': e3},
  comandos=['imagem'],
  comandos_evidencias={'imagem': {
    'motivo': 'A figura antiga (kh-thalamus) destacava o tálamo inteiro em vista que não mostra o sulco; entrou o recorte do atlas Kenhub 3000 (diencéfalo em corte mediano) com tálamo, sulco hipotalâmico, hipotálamo e aderência intertalâmica rotulados em português.',
    'inspecao': 'Aberta com Read: 720x723, parede do III ventrículo; o ponto do sulco cai na linha que separa a superfície medial do tálamo (acima, com a aderência) da área pontilhada do hipotálamo (abaixo); rótulos de 30 px (~16 px a 390 px); linhas inglesas apagadas; atlas 3000 não está em card de estudo e é diferente da figura de 1794491811593 (atlas 3255).',
    'layout_alterado': True}},
  reescrito=True, modelo={'tipo': 'T5', 'nid': '1791023354943'},
  familia='raiz-entrega-uc07',
  causa='A frase do Kenhub foi traduzida inteira, com que o separa do hipotálamo depois da lacuna: hipotálamo visível entrega hipotalâmico pela raiz. Como o comando era só de imagem, o teste de tapar a lacuna não foi feito em rodadas anteriores.',
  prevencao={'gate': '', 'nao_mecanizavel': 'Raiz da resposta em outra palavra da frente (hipotálamo → hipotalâmico) só aparece tapando a lacuna e lendo palavra por palavra.',
    'indicacao': 'Card aberto por comando de imagem também passa pelo teste de tapar a lacuna; oração explicativa que repete a raiz da resposta sai da frente.',
    'exemplo': 'limitada pelo sulco {{c1::hipotalâmico}}, que o separa do hipotálamo → limitada pelo sulco {{c1::hipotalâmico}}'},
  criterio_lateral={'texto': 'Frente traduzida do Kenhub com oração final que contém a raiz da resposta (hipotálamo visível, lacuna hipotalâmico)', 'dimensao': 'lacuna'},
  memoria={'como_melhorou': 'Raiz entregue removida, negrito no objeto e sublinhado na face, verso com fato novo (aderência), figura do sulco.',
    'evidencia': {'comando:imagem': 'coment2011b-g4-sulco-hipotalamico.png'}, 'validacao_davi': SEMV},
  midia=['coment2011b-g4-sulco-hipotalamico.png'],
  revisao_feedback={'lacunas': [{'resposta': 'hipotalâmico', 'pista': 'A face ventral do tálamo é limitada pelo sulco',
      'alternativa': 'sulco limitante',
      'porque_nao': 'O sulco limitante fica no assoalho do IV ventrículo (tronco); na parede do III ventrículo o limite ventral do tálamo é o sulco hipotalâmico (Kenhub, tálamo txt:2).'}],
    'destaques': {'Text': [{'trecho': 'tálamo', 'funcao': 'Objeto do card em negrito; a face ventral sublinhada é a pista que leva ao sulco de baixo.'}],
                  'Extra': [{'trecho': 'interthalamic adhesion', 'funcao': 'Fato novo do verso, nomeado na figura, logo acima do sulco cobrado.'}]},
    'clareza': 'Frente curta com objeto e face; sem hipotálamo visível; resposta depende de saber o que fica abaixo do tálamo; verso não repete o card 1794491811593.'}))

# 4) 1792347673417 — comando escrita
t4 = 'Os núcleos da base processam <b>recompensa e motivação</b> pelo estriado {{c1::<b>ventral</b>}}, onde fica o <u>núcleo accumbens</u>'
e4 = ('Movement, learning and eye movements use loops through the <b>dorsal</b> striatum, the caudate and putamen<br><br>'
      + img('coment2011b-g4-estriado-ventral.png') + '<br><br>')
P_.append(dict(nid=1792347673417, campos={'Text': t4, 'Extra': e4},
  comandos=['escrita'],
  comandos_evidencias={'escrita': {
    'motivo': 'A frente era uma lista de cinco funções com a lacuna na última (motivação), que admitia emoção, cognição ou aprendizado; virou uma relação (recompensa e motivação passam pela parte ventral do estriado, onde fica o accumbens) com lacuna única ventral × dorsal.'}},
  reescrito=True, modelo={'tipo': 'T1', 'nid': '1792695019413'},
  familia='lista-de-funcoes-uc07',
  causa='Card gerado do resumo do Kenhub (Function: planning… motivation) traduzido como lista, com a lacuna no último item: não explica por que os núcleos da base fazem algo além do movimento e a lacuna tem várias respostas.',
  prevencao={'gate': '', 'nao_mecanizavel': 'Ver que uma lista de funções não explica nada e que o último item tem concorrentes exige leitura; não há marcador lexical.',
    'indicacao': 'Linha de resumo do Kenhub que enumera funções vira uma relação estrutura → função (qual parte faz o quê) com lacuna na parte, nunca lista com lacuna no último item.',
    'exemplo': 'participam do planejamento …, do processamento de recompensa e da {{c1::motivação}} → processam recompensa e motivação pelo estriado {{c1::ventral}}, onde fica o núcleo accumbens'},
  criterio_lateral={'texto': 'Frente que enumera 4 ou mais funções e põe a lacuna no último item da lista, sem dizer por que a estrutura faz aquilo', 'dimensao': 'profundidade'},
  memoria={'como_melhorou': 'Lista virou relação parte → função com contraste ventral × dorsal no verso e figura com caudado, putâmen e accumbens.',
    'evidencia': {'comando:escrita': 'frente reescrita a partir de Kenhub núcleos da base txt:5, resumo:Function e resumo:Pathways'}, 'validacao_davi': SEMV},
  midia=['coment2011b-g4-estriado-ventral.png'],
  revisao_feedback={'lacunas': [{'resposta': 'ventral', 'pista': 'onde fica o núcleo accumbens',
      'alternativa': 'dorsal',
      'porque_nao': 'O estriado dorsal é caudado + putâmen (alças motora, de aprendizado e oculomotora); o accumbens e o tubérculo olfatório formam o estriado ventral, límbico (Kenhub txt:4-5).'}],
    'destaques': {'Text': [{'trecho': 'recompensa e motivação', 'funcao': 'A função que discrimina este card dos outros do deck (não o tema); o olho cai no que a parte ventral faz.'}, {'trecho': 'ventral', 'funcao': 'Nome a lembrar em negrito na lacuna; o accumbens sublinhado é a pista que decide ventral × dorsal.'}],
                  'Extra': [{'trecho': 'dorsal', 'funcao': 'O vizinho que confunde: a outra metade do estriado e o que ela faz.'}]},
    'clareza': 'Frente diz o que (recompensa, motivação) e por onde (parte do estriado), lacuna numa palavra com um só concorrente, excluído pelo accumbens; verso dá o lado dorsal.'}))

# 5) 1792348018117 — comando escrita
t5 = ('Principal papel de cada giro do <b>lobo límbico</b>:<br><br>'
      '<u>Emoção</u>: giro do {{c1::<b>cíngulo</b>}}<br>'
      '<u>Memória</u>: giro {{c1::<b>para-hipocampal</b>}}')
e5 = ('The cingulate links the anterior thalamus to the hippocampus in the Papez circuit<br>'
      'The parahippocampal gyrus holds the <b>entorhinal cortex</b>, gateway to the hippocampus<br><br>'
      + img('coment2011b-g4-lobo-limbico-giros.png') + '<br><br>')
P_.append(dict(nid=1792348018117, campos={'Text': t5, 'Extra': e5},
  comandos=['escrita'],
  comandos_evidencias={'escrita': {
    'motivo': 'A frente era uma lista de quatro funções com a lacuna na última (memória), que admitia emoção ou aprendizado; virou organizador função → giro, com um critério por linha e o nome do giro na lacuna.'}},
  reescrito=True, modelo={'tipo': 'T4', 'nid': '1794420136378'},
  familia='lista-de-funcoes-uc07',
  causa='Mesma origem do card dos núcleos da base: resumo do Kenhub (Limbic lobe: modulation of emotions…, memory) traduzido como lista com lacuna no último item, sem ligar cada função à parte do lobo que a faz.',
  prevencao={'gate': '', 'nao_mecanizavel': 'Ver que uma lista de funções não explica nada e que o último item tem concorrentes exige leitura; não há marcador lexical.',
    'indicacao': 'Linha de resumo do Kenhub que enumera funções vira uma relação estrutura → função (qual parte faz o quê) com lacuna na parte, nunca lista com lacuna no último item.',
    'exemplo': 'O lobo límbico modula as emoções, …, o aprendizado e a {{c1::memória}} → Emoção, sobre o corpo caloso: giro do {{c1::cíngulo}} / Memória: giro {{c1::para-hipocampal}}'},
  criterio_lateral={'texto': 'Frente que enumera 4 ou mais funções e põe a lacuna no último item da lista, sem dizer por que a estrutura faz aquilo', 'dimensao': 'profundidade'},
  memoria={'como_melhorou': 'Lista virou organizador função → giro (2 lacunas, um índice), verso com o porquê de cada giro e figura com os dois giros rotulados.',
    'evidencia': {'comando:escrita': 'frente reescrita a partir de Kenhub visão geral do cérebro resumo:Limbic lobe e resumo:Limbic association area'}, 'validacao_davi': SEMV},
  midia=['coment2011b-g4-lobo-limbico-giros.png'],
  revisao_feedback={'lacunas': [
     {'resposta': '<b>cíngulo</b>', 'pista': 'Emoção : giro do',
      'alternativa': 'giro paraterminal',
      'porque_nao': 'O paraterminal (área septal) é pequeno e o título pede o papel principal; a fonte (Kenhub, área de associação límbica) põe emoção no giro do cíngulo; risco de segunda resposta registrado.'},
     {'resposta': '<b>para-hipocampal</b>', 'pista': 'Memória : giro',
      'alternativa': 'giro denteado',
      'porque_nao': 'O giro denteado é da formação hipocampal, não um dos três giros do lobo límbico do título (paraterminal, cíngulo, para-hipocampal); entre eles, memória é do para-hipocampal.'}],
    'destaques': {'Text': [
       {'trecho': 'lobo límbico', 'funcao': 'Universo do organizador em negrito no título, que diz o eixo (giro → função).'},
       {'trecho': 'cíngulo', 'funcao': 'Nome a lembrar em negrito na lacuna; a função sublinhada (Emoção) é a pista da linha.'},
       {'trecho': 'para-hipocampal', 'funcao': 'Nome a lembrar em negrito na lacuna; Memória sublinhada é a pista da linha.'}],
     'Extra': [{'trecho': 'entorhinal cortex', 'funcao': 'Gancho do porquê: o córtex entorrinal é a entrada do hipocampo, por isso memória.'}]},
    'clareza': 'Título diz o eixo (papel principal, não exclusivo), linha vazia, pista só de função (uma palavra sublinhada), sem posição que entregue o cíngulo; sem hipocampo visível na frente; verso com o elo de cada giro no circuito de Papez.'}))

for p in P_:
    p.update(grupo='G4', estado='corrigido', pendente_motivo='',
             similares={'busca': BUSCA, 'nids': [], 'corrigidos': []})
    p['revisao_feedback']['sha256'] = hash_campos(p['campos'])

# similares vistos ao ler o deck (sem campos: decisão do principal)
SIM = [
 {'nid': 1792348012268, 'campos': {}, 'criterio': 'Frente que enumera 4 ou mais funções e põe a lacuna no último item da lista, sem dizer por que a estrutura faz aquilo',
  'motivo': 'Lobo frontal: lista de seis funções com lacuna em fala (último item); a fala já é cobrada por 7+ cards de Broca no deck, então a reescrita provavelmente é retirar (suspenso, 0 revisões). Decisão do principal.'},
 {'nid': 1792345304070, 'campos': {}, 'criterio': 'Frente que enumera 4 ou mais funções e põe a lacuna no último item da lista, sem dizer por que a estrutura faz aquilo',
  'motivo': 'Tálamo: retransmissão límbica, sensitiva e {{motoras}}; lacuna no último item da lista e triplicado com 1792345642130 (mesma frase, {{motores}}) e 1792345972196. Escolher um e retirar os outros.'},
 {'nid': 1792345642130, 'campos': {}, 'criterio': 'Frente que enumera 4 ou mais funções e põe a lacuna no último item da lista, sem dizer por que a estrutura faz aquilo',
  'motivo': 'Duplicata de 1792345304070 (mesma lista, mesma lacuna).'},
 {'nid': 1792347676817, 'campos': {}, 'criterio': 'Frente traduzida do Kenhub com oração final que contém a raiz da resposta (hipotálamo visível, lacuna hipotalâmico)',
  'motivo': 'O núcleo subtalâmico se localiza no {{subtálamo}}: a raiz da resposta está no sujeito; o papel funcional já é cobrado por 1792347675467, 1794421452250 e 1794421451968. Candidato a retirar.'},
 {'nid': 1792345311296, 'campos': {}, 'criterio': 'Frente traduzida do Kenhub com oração final que contém a raiz da resposta (hipotálamo visível, lacuna hipotalâmico)',
  'motivo': 'A maior divisão do subtálamo é o núcleo {{subtalâmico}}: subtálamo visível entrega a resposta; mesmo destino do anterior.'},
]

ok = True
for p in P_:
    nid = p['nid']; antes = R[nid]['antes_campos']
    depois = dict(antes); depois.update(p['campos'])
    e1_ = conferir(p['campos'], p['revisao_feedback'])
    e2_ = comandos_cumpridos(antes, depois, p['comandos'], p['comandos_evidencias'])
    e3_ = excesso_negrito(p['campos']['Text'])
    e4_ = verso_com_hifen(p['campos']['Extra'])
    pal = len(texto(re.sub(r'\{\{c\d+::(.*?)(::.*?)?\}\}', r'\1', p['campos']['Text'])).split()) + len(texto(re.sub('<img[^>]*>', '', p['campos']['Extra'])).split())
    print(nid, 'conferir', e1_, 'comandos', e2_, 'excesso', e3_, 'hifen', e4_, 'palavras', pal)
    ok &= not (e1_ or e2_ or e3_ or e4_)
    for m in p['midia']:
        assert (P / 'img' / m).is_file(), m
(P / 'propostas-G4.json').write_text(json.dumps(P_, ensure_ascii=False, indent=1))
(P / 'similares-G4.json').write_text(json.dumps(SIM, ensure_ascii=False, indent=1))
print('OK' if ok else 'FALHAS')
