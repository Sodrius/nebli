"""G2 (tumores: UC03 Pt75, UC02 Hi05, BC40, Pt11) — gera as propostas da rodada 20/11 sem tocar no Anki."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent
P = R.parent
sys.path.insert(0, str(P.parents[1]))
from nebli.revisao_feedback import texto, hash_campos, conferir

VIVO = {n['nid']: n for ns in json.load(open(R/'decks-vivo.json')).values() for n in ns}
RODADA = {i['nid']: i for i in json.load(open(P/'RODADA.json'))['itens']}
ST = 'style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto"'
def img(f): return f'<img src="{f}" {ST}>'
def pt(*pares): return '<b>Em português</b><br>' + '<br>'.join(f'{a} = {b}' for a, b in pares) + '<br><br>'

def campos_vivos(nid):
    return dict(RODADA[nid]['antes_campos']) if nid in RODADA else dict(VIVO[nid]['fields'])

def fb(text, extra, lac, bt, be, clareza):
    """Monta o parecer por ocorrência e confere com nebli.revisao_feedback.conferir."""
    resp = re.findall(r'\{\{c\d+::(.*?)(?:::.*?)?\}\}', text, re.S)
    assert len(resp) == len(lac), (text[:60], len(resp), len(lac))
    lacunas = [dict(resposta=texto(r), pista=p, alternativa=a, porque_nao=q) for r, (p, a, q) in zip(resp, lac)]
    bT = [texto(x) for x in re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>', text, re.I | re.S)]
    bE = [texto(x) for x in re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>', extra, re.I | re.S)]
    assert len(bT) == len(bt), ('Text bold', bT, bt); assert len(bE) == len(be), ('Extra bold', bE, be)
    par = dict(lacunas=lacunas, destaques=dict(Text=[dict(trecho=t, funcao=f) for t, f in zip(bT, bt)],
                                            Extra=[dict(trecho=t, funcao=f) for t, f in zip(bE, be)]), clareza=clareza)
    par['sha256'] = hash_campos({'Text': text, 'Extra': extra})
    erros = conferir({'Text': text, 'Extra': extra}, par)
    assert not erros, (text[:70], erros)
    return par

FPT = 'Bloco Em português é o rótulo da tradução, padrão do deck, separa o glossário do porquê'
PROP, SIM, REL, VAR = [], [], [], {}

def origem(nid):
    tags = VIVO.get(nid, {}).get('tags', [])
    return next((t.split('::')[-1] for t in tags if 'origem::' in t), '?')

def add(nid, campos=None, estado='corrigido', comandos=(), ev=None, reescrito=False, modelo=None, rf=None, familia='',
        busca='', nids=(), corrigidos=(), causa='', gate='', nao_mec='', indicacao='', exemplo='', como='', evid=None,
        valid='sem_validacao', midia=(), pend=''):
    antes = campos_vivos(nid)
    campos = campos or {}
    for k, v in campos.items():
        assert v != antes.get(k), (nid, k, 'sem mudança')
    PROP.append(dict(nid=nid, grupo='G2', campos=campos, estado=estado, pendente_motivo=pend, comandos=list(comandos),
        comandos_evidencias=ev or {}, reescrito=reescrito, modelo=modelo or {'tipo': '', 'nid': ''}, revisao_feedback=rf,
        familia=familia, similares=dict(busca=busca, nids=list(nids), corrigidos=list(corrigidos)), causa=causa,
        prevencao=dict(gate=gate, nao_mecanizavel=nao_mec, indicacao=indicacao, exemplo=exemplo),
        memoria=dict(como_melhorou=como, evidencia=evid or {}, validacao_davi=valid), midia=list(midia)))
    if origem(nid) == 'AnKing' and campos:
        REL.append(dict(nid=nid, fonte=next((t for t in VIVO[nid]['tags'] if t.startswith('NEBLI::source::')), ''),
                        antes={k: antes.get(k, '') for k in campos}, depois=campos, motivo=como or causa))

def sim(nid, campos, motivo, criterio):
    antes = campos_vivos(nid)
    for k, v in campos.items():
        assert v != antes.get(k), (nid, k)
    SIM.append(dict(nid=nid, campos=campos, motivo=motivo, criterio=criterio))
    if origem(nid) == 'AnKing':
        REL.append(dict(nid=nid, fonte=next((t for t in VIVO[nid]['tags'] if t.startswith('NEBLI::source::')), ''),
                        antes={k: antes.get(k, '') for k in campos}, depois=campos, motivo=motivo))

# ---------- famílias e prevenção comuns ----------
BUSCA_DECK = ('inventário vivo das 256 notas com tag da Pt75 e da Hi05 (decks-vivo.json), frente e verso lidos por nid, '
              'critérios: lacuna > 2 palavras ou frase inteira, organizador > 3 lacunas, cue de organizador longo, '
              'termo sem bloco Em português, negrito ausente/ruim, verso só descritivo')
ORG = dict(familia='organizador-uma-palavra', gate='forma_das_lacunas',
           indicacao='Em organizador, cada linha tem cue de uma ou duas palavras e a lacuna guarda uma palavra (no máximo duas) que lembra a ideia inteira; qualificadores saem',
           exemplo='- carcinomas, mostly: {{c1::lymphatic}} / ovarian carcinoma, classically: seeding of body {{c1::cavities}} → - carcinomas: {{c1::lymphatic}} / - ovarian carcinoma: {{c1::cavities}} (1794420136378, edição de Davi)')
TRAD = dict(familia='traducao-termo', nao_mec='Decidir se o termo é técnico e qual a tradução brasileira correta exige julgamento; a presença do bloco é conferível, mas não a sua correção',
            indicacao='Card cuja resposta é termo técnico em inglês leva no verso o bloco Em português com termo = tradução, como na nomenclatura da Pt75',
            exemplo='growth fraction sem tradução → Em português / growth fraction = fração de crescimento (1794420131528)')
PQ = dict(familia='verso-porque', nao_mec='Se o verso explica o porquê do fato da frente é julgamento semântico do revisor; contagem de palavras não prova explicação',
          indicacao='Verso de card com comando de comentário responde por que o fato da frente acontece, em 1 a 3 linhas, sem conduta clínica lateral',
          exemplo='Locally destructive, but rarely metastasize → + The brain has no conventional lymphatic drainage... (1794420139328)')
IMG = dict(familia='imagem-tumor', nao_mec='A pertinência e a legibilidade da figura só se verificam abrindo-a; o gate de figura repetida e de legibilidade cobre parte, o alvo exige olhar',
           indicacao='Comando de imagem em card de patologia tumoral: figura real (Robbins, lâmina da aula, AnKing) que mostre exatamente o achado cobrado, aberta antes e legível a 390 px',
           exemplo='card de displasia sem figura → Robbins 7-10A, epitélio inteiro atípico com membrana basal íntegra (1794420123078)')
NEG = dict(familia='negrito-nomenclatura', gate='excesso_negrito',
           indicacao='Na nomenclatura benigno/maligno, o negrito vai no tecido de origem (a pista que gera os dois nomes) e o sublinhado em benign/malignant, como no card de gordura',
           exemplo='Tumors of {{c2::glandular}} epithelium → Tumors of <b>{{c2::glandular}}</b> epithelium (1794420111630, padrão 1794420113629)')
LONGA = dict(familia='lacuna-frase', gate='forma_das_lacunas',
             indicacao='Pergunta autoral de raciocínio não guarda a frase-resposta inteira numa lacuna: o raciocínio fica visível e a lacuna cobra o termo de 1 ou 2 palavras',
             exemplo='{{c1::The tumor with 20,000 viable cells (50% vs 5%)}} → growth fraction is higher in the tumor with {{c1::20,000}} viable cells (1795115396790)')

# =============== ITENS DA RODADA ===============
nid = 1792240574547
ex = 'With <i>removal</i> of the irritant<br>Metaplasia reprograms stem or reserve cells to make a sturdier epithelium without damaging their DNA, so they can make the original cell type again<br>If the irritant persists, dysplasia can follow, as in Barrett esophagus<br><br>'
add(nid, {'Extra': ex}, comandos=['comentario'], ev={'comentario': {'motivo': 'O verso passou a dizer por que a metaplasia é reversível (reprogramação de célula-tronco sem lesão do DNA) e o que acontece se o estímulo persiste'}},
    busca=BUSCA_DECK + '; Pt11 por tag', nids=[1792240571243, 1792240574794, 1794420141876], corrigidos=[1794420141876],
    causa='O verso AnKing só dizia a condição (remover o irritante) e não o mecanismo que torna a metaplasia reversível, então o card se decora sem entender',
    como='Antes o verso só nomeava a condição. Agora explica que a célula-tronco é reprogramada sem dano ao DNA e liga a persistência à displasia.',
    evid={'comando:comentario': 'Extra novo com o mecanismo da reversibilidade, 2 linhas, sem conduta'}, **PQ)

nid = 1794420110608
t = 'Three common <b>pathology terms</b>:<br><br><b>Tumor</b>: a {{c1::mass}} in its <u>descriptive</u> sense<br><b>Neoplasia</b>: abnormal, relatively {{c1::autonomous}} proliferation<br><b>Cancer</b>: a {{c1::malignant}} neoplasm'
e = campos_vivos(nid)['Extra']
rf = fb(t, e, [('in its descriptive sense', 'swelling', 'swelling é a origem latina do mesmo sentido descritivo; recuperar uma ou outra mostra a mesma ideia, não um conceito diferente'),
               ('abnormal, relatively proliferation', 'uncontrolled', 'uncontrolled é o vizinho unregulated do card de características; a definição da aula usa autonomia, independência dos sinais de crescimento'),
               ('neoplasm', 'invasive', 'invasivo é uma propriedade do câncer, não sua definição; câncer é definido como neoplasia maligna')],
        ['situa o universo do card: são termos de patologia, não de clínica', 'rótulo da linha que discrimina o primeiro termo', 'rótulo da segunda linha, separa neoplasia de tumor', 'rótulo da terceira linha, separa câncer dos outros dois'],
        [FPT], 'Contexto no título, um rótulo em negrito por linha e a lacuna numa palavra; o sublinhado em descriptive aponta que tumor aqui é só massa.')
add(nid, {'Text': t}, reescrito=True, modelo={'tipo': 'T4', 'nid': '1792659588301'}, rf=rf,
    busca=BUSCA_DECK, nids=[1794420110910, 1794420111381, 1795088286217], corrigidos=[],
    causa='Organizador sem negrito nos rótulos das linhas: o olho não achava o que separa tumor, neoplasia e câncer, e o título não dizia o universo',
    como='Negrito passou do nada para um rótulo por linha (Tumor, Neoplasia, Cancer) e o universo no título; sublinhado em descriptive, a pista do primeiro termo.',
    evid={'comentario': 'negrito e sublinhado redistribuídos: 1 por linha + título; lacunas inalteradas'},
    familia='negrito-organizador', gate='excesso_negrito', indicacao='Organizador de termos: negrito no rótulo de cada linha (a palavra que separa uma da outra) e sublinhado no atributo que leva à resposta, nunca a linha inteira',
    exemplo='Tumor: a {{c1::mass}} → <b>Tumor</b>: a {{c1::mass}} in its <u>descriptive</u> sense (1794420110608)')

nid = 1794420110910
a = campos_vivos(nid)
t = a['Text'].replace('<b>Neoplasia</b> is <u>new tissue growth</u> which has three <u>characteristics</u> that distinguish it from hyperplasia and repair:',
                      '<b>Neoplasia</b> is new tissue growth which has three characteristics that distinguish it from <u>hyperplasia and repair</u>:')
e = a['Extra'].replace('<u>To contrast with hyperplasia, for example:</u>', 'To contrast with hyperplasia, for example:') \
    .replace('hyperplasia of the uterus is regulated', 'hyperplasia of the uterus is <b>regulated</b>') \
    .replace('hyperplasia of all the different types of cells', 'hyperplasia of <b>all the different types of cells</b>') \
    .replace('the uterus returns to normal size', 'the uterus <b>returns to normal size</b>')
assert t != a['Text'] and e.count('<b>') == 3
rf = fb(t, e, [('distinguish it from hyperplasia and repair', 'uncontrolled', 'sinônimo do mesmo conceito; o contraste com a hiperplasia regulada é o que a lacuna cobra'),
               ('distinguish it from hyperplasia and repair', 'progressive', 'progressivo descreve crescimento, não a impossibilidade de voltar ao normal que separa da hiperplasia'),
               ('Generally speaking, it is', 'polyclonal', 'policlonal é a hiperplasia, o oposto; o sublinhado aponta o contraste')],
        ['situa o objeto do card, a neoplasia, primeiro lugar para o olho'],
        ['contraste com unregulated: a hiperplasia uterina é regulada', 'contraste com monoclonal: na hiperplasia todos os tipos celulares crescem', 'contraste com irreversible: o útero volta ao tamanho normal'],
        'O sublinhado saiu de palavras genéricas e foi para hyperplasia and repair, o contraste que induz as três respostas; no verso, o negrito mostra a contrapartida de cada lacuna.')
add(nid, {'Text': t, 'Extra': e}, reescrito=False, rf=rf, busca=BUSCA_DECK, nids=[1792240571243, 1795138017738], corrigidos=[],
    causa='Sublinhado em new tissue growth e characteristics, palavras que não ajudam a lembrar nenhuma das três respostas; o contraste com a hiperplasia ficava apagado',
    como='O sublinhado foi para o contraste (hyperplasia and repair) e o verso destaca a contrapartida de cada característica.',
    evid={'comentario': 'Text e Extra com destaques reposicionados, conteúdo AnKing preservado'}, valid='aprovado: “MAS BOM CARD” (conteúdo)',
    familia='negrito-organizador', gate='excesso_negrito', indicacao='Sublinhado vai no contraste que induz as lacunas, não em palavras genéricas do enunciado como characteristics',
    exemplo='<u>new tissue growth</u> ... <u>characteristics</u> → distinguish it from <u>hyperplasia and repair</u> (1794420110910)')

nid = 1794420111630
a = campos_vivos(nid)
t = a['Text'].replace('Tumors of {{c2::glandular}} epithelium', 'Tumors of <b>{{c2::glandular}}</b> epithelium')
rf = fb(t, a['Extra'], [('epithelium are known as', 'surface', 'epitélio de superfície gera papiloma, não adenoma; adeno- nomeia glândula'),
                        ('when benign', 'papillomas', 'papiloma é o benigno de projeções digitiformes, não de glândula'),
                        ('when malignant', 'carcinomas', 'carcinoma é o termo amplo; o de origem glandular é adenocarcinoma')],
        ['tecido de origem, a pista que gera adeno- nos dois nomes; mesmo padrão do card de gordura do deck'],
        [FPT, 'endocérvice como exemplo de epitélio glandular que reveste o cisto'], 'Mesmo formato dos irmãos da nomenclatura: negrito no tecido, sublinhado em benign/malignant, lacuna nos nomes.')
add(nid, {'Text': t}, reescrito=False, rf=rf, busca=BUSCA_DECK,
    nids=[1794420113629, 1794420114233, 1794420115125, 1794420115482, 1794420115832, 1794420116179],
    corrigidos=[1794420114233, 1794420115125, 1794420115482, 1794420115832, 1794420116179],
    causa='Na tradução da nomenclatura só o card de gordura recebeu negrito no tecido; os outros seis ficaram sem destaque e o olho não acha a pista',
    como='Negrito no tecido de origem (glandular), igual ao card de gordura, e o mesmo nos cinco irmãos sem destaque.',
    evid={'comentario': 'negrito no tecido; 5 similares corrigidos em similares-G2.json'}, **NEG)
for s in [1794420114233, 1794420115125, 1794420115482, 1794420115832, 1794420116179]:
    tt = campos_vivos(s)['Text']
    tt2 = re.sub(r'Tumors of (\{\{c2::[^}]+\}\})', r'Tumors of <b>\1</b>', tt, count=1)
    sim(s, {'Text': tt2}, 'Mesmo defeito de 1794420111630: tecido de origem sem negrito; padrão do card de gordura 1794420113629', NEG['indicacao'])

nid = 1794420112229
a = campos_vivos(nid)
t = 'Epithelial tumors whose cells cover {{c2::finger-like projections}} around <b>fibrovascular cores</b> are called {{c1::papilloma}} if <u>benign</u> and {{c1::papillary carcinoma}} if <u>malignant</u>'
rf = fb(t, a['Extra'], [('around fibrovascular cores are called', 'villi', 'vilosidade é o termo do adenoma viloso do cólon, glandular; papila é a projeção digitiforme com eixo fibrovascular'),
                        ('if benign', 'adenoma', 'adenoma forma glândulas; a frente descreve projeções digitiformes'),
                        ('if malignant', 'adenocarcinoma', 'adenocarcinoma é o maligno glandular; o arranjo em papilas dá carcinoma papilífero')],
        ['eixo de tecido conjuntivo com vaso, o traço histológico que define a papila e induz os nomes'],
        [FPT, 'exofítico, o crescimento para fora da superfície', 'o eixo de tecido conjuntivo que sustenta a projeção', 'o vaso que corre dentro do eixo da papila'],
        'A frente diz o que se vê (projeções sobre eixo fibrovascular) e cobra os dois nomes no mesmo índice; o c2 pede a morfologia a partir dos nomes.')
add(nid, {'Text': t}, comandos=['escrita'], ev={'escrita': {'motivo': 'Frente reescrita numa frase: morfologia visível, papilloma e papillary carcinoma no mesmo índice, c2 na morfologia; acabou a entrega pela raiz papillary'}},
    reescrito=True, modelo={'tipo': 'T3', 'nid': '1792175047836'}, rf=rf, busca=BUSCA_DECK, nids=[1795088286569, 1795115396774], corrigidos=[],
    causa='Duas frases e o nome papillary visível no c1 entregavam papilloma e papillary carcinoma pela raiz; o c2 era entregue pelos nomes',
    como='Uma frase com a morfologia visível e os dois nomes ocultos juntos; o c2 agora cobra a morfologia a partir dos nomes.',
    evid={'comando:escrita': 'tapada a lacuna c1, a frente não contém mais papillary; alternativa villi excluída'},
    familia='raiz-entrega', gate='', nao_mec='Detectar resposta derivável por raiz entre lacunas de índices diferentes exige julgamento morfológico do termo; o revisor aplica o teste da derivação',
    indicacao='Com c1 e c2 na mesma frase, tapar cada índice e conferir se a raiz da resposta aparece visível no outro (papillary → papilloma)',
    exemplo='{{c2::papillary}} pattern... {{c1::papilloma}} → cells cover {{c2::finger-like projections}}... {{c1::papilloma}} (1794420112229)')

nid = 1794420112580
a = campos_vivos(nid)
t = a['Text'].replace('{{c1::Renal cell carcinoma}}', '{{c2::Renal cell carcinoma}}').replace('{{c1::Choriocarcinoma}}', '{{c2::Choriocarcinoma}}')
rf = fb(t, a['Extra'], [('Urothelium:', 'transitional cell carcinoma', 'sinônimo antigo do mesmo tumor, citado no verso; não é outra resposta'),
                        ('Hepatocytes:', 'hepatoblastoma', 'hepatoblastoma é tumor embrionário da infância, não o carcinoma do hepatócito adulto'),
                        ('Renal tubular epithelium:', 'Wilms tumor', 'Wilms vem do blastema metanéfrico, não do epitélio tubular maduro'),
                        ('Gestational trophoblast:', 'hydatidiform mole', 'mola é proliferação benigna ou de baixo potencial; o maligno é coriocarcinoma')],
        ['título que diz o eixo: linhagem para nome do carcinoma'], [FPT],
        'Organizador de quatro linhas passou a dois grupos de duas lacunas, como Davi pediu; critério de linhagem visível em cada linha.')
add(nid, {'Text': t}, reescrito=True, modelo={'tipo': 'T4', 'nid': '1792753605841'}, rf=rf, busca=BUSCA_DECK,
    nids=[1794420116782, 1794544518090, 1794420118303, 1794420132280], corrigidos=[1794420116782, 1794544518090],
    causa='Quatro lacunas no mesmo índice num organizador: carga alta por card, acima do limite de três que Davi fixou em 16/11',
    como='Índices 2 a 2 (c1 urotelial e hepatocelular, c2 renal e coriocarcinoma).',
    evid={'comentario': 'c1/c2 2 a 2; cria o card c2 novo, nenhum card esvazia'},
    familia='organizador-2a2', gate='forma_das_lacunas', indicacao='Organizador com 4 lacunas vira dois índices de duas, sem esvaziar índice existente (só acrescenta c2)',
    exemplo='4× {{c1::}} → c1, c1, c2, c2 (1794420112580)')

nid = 1794420116530
a = campos_vivos(nid)
t = 'A <b>lymphoid malignancy</b> presenting mainly as a <u>tissue mass</u> is called {{c1::lymphoma}}, and one mainly in <u>bone marrow and blood</u> is called {{c1::leukemia}}'
rf = fb(t, a['Extra'], [('presenting mainly as a tissue mass is called', 'lymphoid sarcoma', 'termo em desuso; a fonte e o AnKing nomeiam a apresentação em massa como linfoma'),
                        ('mainly in bone marrow and blood is called', 'myeloma', 'mieloma é a neoplasia de plasmócito, não o nome geral da apresentação em medula e sangue')],
        ['universo do card: neoplasia de linfócito, antes do critério de apresentação'], [FPT],
        'Uma frase com o mesmo critério (onde predomina) nos dois lados e as duas respostas no mesmo índice; a segunda frase sem lacuna saiu.')
add(nid, {'Text': t}, comandos=['escrita'], ev={'escrita': {'motivo': 'Frente em uma frase: tecido × medula e sangue, linfoma e leucemia ocultos no mesmo índice'}},
    reescrito=True, modelo={'tipo': 'T3', 'nid': '1792166970014'}, rf=rf, busca=BUSCA_DECK, nids=[1794420116782, 1795138018244], corrigidos=[],
    causa='Duas frases, a segunda sem lacuna e com leukemic visível, e negrito em tissue mass e bone marrow and blood como se fossem o objeto',
    como='Contraste numa frase, os dois nomes no mesmo índice, negrito no universo e sublinhado nos critérios.',
    evid={'comando:escrita': 'tapando c1, nenhum dos dois nomes fica visível'},
    familia='contraste-uma-frase', gate='', nao_mec='Saber se a segunda frase traz conteúdo cobrado ou só ressalva exige leitura; o gate só mede tamanho',
    indicacao='Par que se opõe pelo mesmo critério fica numa frase com as duas respostas no mesmo índice (C4b), sem frase solta sem lacuna',
    exemplo='...called {{c1::lymphoma}}. Predominant bone marrow ... leukemic presentation. → ...{{c1::lymphoma}}, and one mainly in bone marrow and blood ... {{c1::leukemia}} (1794420116530)')

nid = 1794420118303
a = campos_vivos(nid)
t = a['Text'].replace('- {{c1::invasion}}', '- {{c2::invasion}}').replace('- {{c1::metastasis}}', '- {{c2::metastasis}}')
e = ('Metastasis proves malignancy, and local invasion is the next most reliable sign<br>'
     'Top: encapsulated fibroadenoma, sharply demarcated. Bottom: invasive carcinoma infiltrating the breast<br><br>'
     + img('coment2011-benigno-maligno-macro.jpg') + '<br><br>')
rf = fb(t, e, [('and anaplasia', 'polarity', 'polaridade é um dos traços da diferenciação, não o critério que a frente lista com anaplasia'),
               ('Features that separate benign from malignant tumors:', 'size', 'tamanho não separa benigno de maligno; o critério é a velocidade de crescimento'),
               ('Features that separate benign from malignant tumors:', 'encapsulation', 'cápsula é a forma visível de não invadir; o critério da lista é invasão'),
               ('Features that separate benign from malignant tumors:', 'recurrence', 'recidiva é consequência clínica; o critério morfológico é metástase')],
        ['primeiro lado do contraste, o tumor benigno', 'segundo lado do contraste, o tumor maligno'], [],
        'Lista de quatro critérios dividida em dois índices de dois; verso diz qual critério decide e como ler a figura.')
add(nid, {'Text': t, 'Extra': e}, comandos=['imagem'], ev={'imagem': {'motivo': 'Figura real nova: Robbins 7-12 (fibroadenoma encapsulado) sobre 7-14 (carcinoma ductal invasivo), mostra crescimento expansivo × infiltrativo', 'inspecao': 'Abri as duas peças: cápsula lisa e limite nítido no fibroadenoma; bordas estreladas infiltrando a mama no carcinoma; 720 px de largura, legível a 390 px'}},
    reescrito=True, modelo={'tipo': 'T4', 'nid': '1792753605841'}, rf=rf, busca=BUSCA_DECK, nids=[1794420119603, 1794420133076, 1794420133328], corrigidos=[],
    causa='Organizador de critérios benigno × maligno sem nenhuma figura, num assunto visual (cápsula, infiltração), e com quatro lacunas no mesmo índice',
    como='Figura macroscópica benigno × maligno e índices 2 a 2; verso sem ponto e vírgula.',
    evid={'comando:imagem': 'coment2011-benigno-maligno-macro.jpg (Robbins 7-12 + 7-14), aberta e conferida'}, midia=['coment2011-benigno-maligno-macro.jpg'], **IMG)

nid = 1794420119603
a = campos_vivos(nid)
e = a['Extra'] + ('<br>Top: fibroadenoma, a fibrous capsule (right) separates tumor from breast. Bottom: invasive carcinoma cords spreading through the stroma<br><br>'
                  + img('coment2011-capsula-invasao-micro.jpg') + '<br><br>')
add(nid, {'Extra': e}, comandos=['imagem'], ev={'imagem': {'motivo': 'Figura real nova no verso: Robbins 7-13 (cápsula do fibroadenoma) sobre 7-15 (carcinoma invadindo o estroma)', 'inspecao': 'Abri: cápsula fibrosa à direita limitando o tumor; cordões de carcinoma entre o estroma e a gordura; 720 px, legível a 390 px'}},
    busca=BUSCA_DECK, nids=[1794420118303, 1794420125127, 1795138018493], corrigidos=[],
    causa='Card histológico sobre invasão sem nenhuma figura histológica que mostre limite íntegro × invasão',
    como='Duas micrografias do mesmo par (fibroadenoma e carcinoma da mama) mostram ausência e presença de invasão.',
    evid={'comando:imagem': 'coment2011-capsula-invasao-micro.jpg, aberta'}, midia=['coment2011-capsula-invasao-micro.jpg'], **IMG)

nid = 1794420121046
a = campos_vivos(nid)
e = ('- Anaplastic nuclei can reach 1:1 (normal 1:4 to 1:6)<br>Top: thyroid adenoma, small uniform nuclei in ample cytoplasm. Bottom: anaplastic tumor, large dark nuclei filling the cells<br><br>'
     + img('coment2011-nc-benigno-maligno.jpg') + '<br><br>')
add(nid, {'Extra': e}, busca=BUSCA_DECK, nids=[1794420120603, 1794420120356, 1794420124079], corrigidos=[],
    causa='Figura AnKing de 800 × 253 px com três painéis lado a lado: cada painel fica com ~130 px no celular, sem dar para ver a relação núcleo/citoplasma',
    como='Duas micrografias Robbins (7-5 adenoma de tireoide, 7-9 tumor anaplásico) empilhadas a 720 px: benigno com núcleo pequeno e maligno com núcleo enorme.',
    evid={'comentario': 'Abri coment2011-nc-benigno-maligno.jpg: núcleos pequenos e uniformes em cima, núcleos grandes, hipercromáticos e pleomórficos embaixo; 720 px'},
    midia=['coment2011-nc-benigno-maligno.jpg'], **IMG)

nid = 1794420121780
e = (pt(('cytokeratin', 'citoqueratina'), ('immunohistochemistry', 'imuno-histoquímica'))
     + '<div>e.g., SCC of the head and neck, cervical cancer, lung, skin, esophagus</div>'
     + 'Cytokeratins are the intermediate filaments of epithelial cells, and a carcinoma keeps making them even when poorly differentiated<br>'
     + 'So the stain shows epithelial origin when morphology cannot, while vimentin marks mesenchymal tumors<br><br>')
add(nid, {'Extra': e}, busca=BUSCA_DECK + '; Junqueira 4.ª ed. p. 86 (Histologia aplicada: tumores epiteliais)', nids=[1794420122028], corrigidos=[1794420122028],
    causa='O verso só listava exemplos de carcinoma; faltava por que a citoqueratina identifica a origem epitelial',
    como='Verso explica que o tumor mantém o filamento intermediário da sua linhagem, por isso a coloração revela a origem quando a morfologia não revela (Junqueira).',
    evid={'comentario': 'porquê no verso, fonte Junqueira p. 86'}, **PQ)

nid = 1794420123078
a = campos_vivos(nid)
e = (pt(('dysplasia', 'displasia'), ('stromal invasion', 'invasão do estroma'))
     + a['Extra'] + 'Here atypical cells fill the whole thickness of a squamous epithelium with no orderly maturation, yet the basement membrane is intact: carcinoma in situ, the severe end of dysplasia<br><br>'
     + img('coment2011-displasia-espessura.jpg') + '<br><br>')
add(nid, {'Extra': e}, comandos=['imagem'], ev={'imagem': {'motivo': 'Figura real: Robbins 7-10A, epitélio escamoso inteiro substituído por células atípicas com membrana basal íntegra', 'inspecao': 'Abri: perda da maturação da base à superfície, núcleos atípicos em toda a espessura, limite com o estroma liso; 721 × 475 px, legível a 390 px'}},
    busca=BUSCA_DECK, nids=[1794420123578, 1794420124582, 1794420125378, 1794420124829], corrigidos=[1794420123578],
    causa='Definição morfológica de displasia sem figura: maturação desordenada e atipia são achados visuais',
    como='Micrografia de pequeno aumento que mostra a desordem em toda a espessura sem invasão, com tradução.',
    evid={'comando:imagem': 'coment2011-displasia-espessura.jpg aberta'}, midia=['coment2011-displasia-espessura.jpg'], **IMG)

nid = 1794420123578
a = campos_vivos(nid)
e = (pt(('dysplasia', 'displasia'), ('precancerous', 'pré-canceroso')) + a['Extra']
     + '<br>High power: nuclei vary in size and shape, are dark and crowded, and mitoses appear above the basal layer<br><br>'
     + img('coment2011-displasia-atipia.jpg') + '<br><br>')
add(nid, {'Extra': e}, comandos=['imagem'], ev={'imagem': {'motivo': 'Figura real: Robbins 7-10B, grande aumento da displasia com pleomorfismo e mitoses fora da base', 'inspecao': 'Abri: núcleos de tamanhos diferentes, hipercromáticos, mitoses acima da camada basal; 721 × 475 px; recorte diferente do card irmão (pequeno aumento)'}},
    busca=BUSCA_DECK, nids=[1794420123078, 1794420123829, 1794420124079], corrigidos=[],
    causa='Card de displasia sem figura dos traços citados no verso (pleomorfismo, núcleo, orientação)',
    como='Micrografia de grande aumento que mostra os traços celulares descritos no verso.',
    evid={'comando:imagem': 'coment2011-displasia-atipia.jpg aberta'}, midia=['coment2011-displasia-atipia.jpg'], **IMG)

nid = 1794420124582
add(nid, estado='visto', reescrito=False, busca=BUSCA_DECK, nids=[1794420123078, 1794420125378], corrigidos=[],
    causa='Elogio de Davi a uma edição dele: o organizador tinha critérios descritivos em cada linha, que ele cortou deixando só a sequência de nomes',
    como='Sem mudança nesta rodada; a edição de Davi vira Modelo §T2 (sequência de nomes, lacuna nos passos).',
    evid={'comentario': 'VISTO: edição de Davi registrada em modelos-G2.md'}, valid='aprovado: “melhorei, aprende”',
    familia='elogio-sequencia', gate='', nao_mec='Escolher entre critério e nome por linha é decisão didática; o gate não distingue sequência de nomes de lista solta',
    indicacao='Processo em etapas com nomes já conhecidos: organizador com a sequência dos nomes em ordem, lacuna nos passos, sem critério descritivo em cada linha',
    exemplo='- more cells, normal order: {{c1::hyperplasia}} / - dysplasia: atypia in part... → - {{c1::hyperplasia}} / - {{c1::dysplasia}} / - carcinoma in situ (1794420124582, edição de Davi)')

nid = 1794420128377
a = campos_vivos(nid)
imgtag = re.search(r'<img[^>]+>', a['Extra']).group(0)
e = (pt(('clonal expansion', 'expansão clonal'),)
     + 'Each division can add a mutation, and variants that grow or survive better take over by selection<br>'
     + 'Genomic instability speeds this, so cells of one tumor behave differently<br><br>' + imgtag + '<br><br>')
add(nid, {'Extra': e}, comandos=['comentario'], ev={'comentario': {'motivo': 'Verso agora explica a origem dos subclones (mutação a cada divisão + seleção) e a consequência, heterogeneidade de comportamento'}},
    busca=BUSCA_DECK, nids=[1794420128731, 1795115396783, 1795115396784], corrigidos=[],
    causa='O verso listava o que os variantes fazem, mas não o mecanismo que produz subclones: mutação nova e seleção',
    como='Verso com o porquê (mutação a cada divisão e seleção) e a consequência, mais tradução.',
    evid={'comando:comentario': 'Extra reescrito, imagem preservada'}, **PQ)

nid = 1794420129031
a = campos_vivos(nid)
t = ('<div data-nebli-organizacao="true"><b>Hallmarks</b> of cancer:<br><br><b>Sustained</b> {{c1::proliferation}}<br><b>Evading</b> growth {{c1::suppressors}}<br>'
     '<b>Resisting</b> {{c1::death}}<br><b>Replicative</b> {{c2::immortality}}<br><b>Inducing</b> {{c2::angiogenesis}}<br><b>Activating</b> {{c2::invasion}} and metastasis</div>')
e = pt(('hallmarks of cancer', 'características (marcas) do câncer'), ('growth suppressors', 'supressores de crescimento')) + a['Extra']
rf = fb(t, e, [('Sustained', 'growth', 'growth é sinônimo vago; o hallmark é a sinalização proliferativa mantida, e recuperar growth ainda mostra a ideia'),
               ('Evading growth', 'immune destruction', 'growth visível exclui a evasão imune, hallmark emergente citado no verso; o que se evade aqui são os supressores de crescimento'),
               ('Resisting', 'apoptosis', 'apoptose é a forma principal de morte celular resistida; mesma ideia'),
               ('Replicative', 'senescence', 'senescência é o que o tumor escapa; o hallmark é imortalidade replicativa'),
               ('Inducing', 'inflammation', 'inflamação é característica facilitadora, listada no verso; o hallmark induzido é angiogênese'),
               ('and metastasis', 'migration', 'migração é parte do processo, mas o hallmark se chama invasão e metástase, e metastasis visível pede o par')],
        ['título com o eixo: as capacidades do câncer', 'verbo que puxa a primeira capacidade, proliferar', 'verbo que puxa a segunda, escapar dos freios', 'verbo que puxa a terceira, não morrer', 'adjetivo que puxa a quarta, dividir sem limite', 'verbo que puxa a quinta, novos vasos', 'verbo que puxa a sexta, sair do lugar'],
        [FPT], 'Uma palavra visível e uma palavra oculta por capacidade, dois grupos de três; os seis hallmarks completos, sem o nome dos autores.')
add(nid, {'Text': t, 'Extra': e}, comandos=['escrita'], ev={'escrita': {'motivo': 'Organizador reduzido a uma palavra por aspecto (verbo visível, lacuna de uma palavra), seis linhas em 2 grupos de 3'}},
    reescrito=True, modelo={'tipo': 'T4', 'nid': '1793199677933'}, rf=rf, busca=BUSCA_DECK,
    nids=[1794420131282, 1794420136378, 1794420143130, 1795138019818, 1795115396787], corrigidos=[1794420131282, 1794420143130, 1795138019818],
    causa='Lacunas de duas ou três palavras (proliferative signaling, cell death) e duas linhas sem lacuna; Davi lembra melhor por uma palavra por aspecto',
    como='Seis linhas com verbo em negrito e uma palavra oculta, c1 e c2 de três; (Hanahan & Weinberg) saiu.',
    evid={'comando:escrita': 'todas as lacunas com 1 palavra; nenhuma linha sem lacuna'}, valid='sem_validacao', **ORG)

nid = 1794420131282
a = campos_vivos(nid)
t = ('<div data-nebli-organizacao="true"><b>Tumor growth rate</b> depends on:<br><br><b>Speed</b>: {{c1::doubling time}}<br>'
     '<b>Proportion</b> cycling: {{c1::growth fraction}}<br><b>Removal</b>: {{c1::cell loss}}</div>')
e = (pt(('doubling time', 'tempo de duplicação'), ('growth fraction', 'fração de crescimento'), ('cell loss', 'perda celular'))
     + 'Tumor cells do not cycle faster than normal cells, more of them cycle and fewer die<br><br>')
rf = fb(t, e, [('Speed', 'cell cycle time', 'é o tempo de uma célula; a aula mede o tumor pelo tempo de duplicação da massa'),
               ('cycling:', 'mitotic index', 'índice mitótico conta mitoses vistas, não a proporção de células em ciclo'),
               ('Removal', 'apoptosis', 'apoptose é uma das formas; perda celular inclui também descamação e diferenciação')],
        ['título com o eixo: o que define a velocidade', 'cue de uma palavra da primeira linha, rapidez', 'cue da segunda linha, quantas células ciclam', 'cue da terceira linha, células que saem'], [FPT],
        'Cue de uma palavra e resposta de até duas por linha, como no organizador que Davi editou; verso sem ponto e vírgula.')
add(nid, {'Text': t, 'Extra': e}, comandos=['escrita'], ev={'escrita': {'motivo': 'Cues reduzidos a uma palavra (Speed, Proportion, Removal), respostas de no máximo duas, qualificadores fora'}},
    reescrito=True, modelo={'tipo': 'T4', 'nid': '1792065031181'}, rf=rf, busca=BUSCA_DECK,
    nids=[1794420129031, 1794420131528, 1795115396790], corrigidos=[1795115396790],
    causa='Cues longos (speed of each division, proportion dividing) e lacuna que repetia a palavra do cue; Davi pediu de novo uma palavra que lembre a ideia inteira',
    como='Cue de uma palavra, resposta curta, tradução dos três termos.', evid={'comando:escrita': 'frente reescrita'}, **ORG)

nid = 1794420131528
a = campos_vivos(nid)
e = pt(('growth fraction', 'fração de crescimento'), ('viable tumor cells', 'células tumorais viáveis'), ('actively cycling', 'em ciclo, proliferando')) + a['Extra']
add(nid, {'Extra': e}, busca=BUSCA_DECK, nids=[1794420131282, 1794420120356, 1794420139578, 1794420140328],
    corrigidos=[1794420120356, 1795115396781, 1794420125378, 1795115396782, 1794420140328, 1794420140828, 1795115396797, 1794420137278, 1794420138279, 1794420138528, 1794420142379, 1794420122780, 1794420133076, 1794420126352, 1794420134078, 1794420122028],
    causa='A tradução Em português foi feita só nos cards de nomenclatura (19/11); os termos de crescimento, displasia, grau e estadiamento ficaram sem',
    como='Bloco Em português no verso, e o mesmo em 16 cards de termo do deck.', evid={'comentario': 'bloco Em português acrescentado'}, **TRAD)

nid = 1794420131778
e = ('G₀ cells escape drugs that act in S or M phase<br>'
     'Debulking pushes survivors back into cycle, restoring sensitivity<br>Chemotherapy before the main treatment is neoadjuvant, after it adjuvant<br><br>')
add(nid, {'Extra': e}, comandos=['comentario'], ev={'comentario': {'motivo': 'Verso explica por que G0 escapa e a consequência do debulking; tirada a definição lateral de neoadjuvante/adjuvante'}},
    busca=BUSCA_DECK, nids=[1794420131528, 1795115396790], corrigidos=[],
    causa='Verso com três frases e um desvio clínico (neoadjuvante × adjuvante) que não explicava o mecanismo da resistência',
    como='Duas linhas com o porquê (fármaco age numa fase, G0 fora dela) e a consequência terapêutica.', evid={'comando:comentario': 'Extra reescrito'}, **PQ)

nid = 1794420132280
a = campos_vivos(nid)
t = a['Text'].replace('{{c1::apoptosis}}', '{{c2::apoptosis}}').replace('{{c1::DNA repair}}', '{{c2::DNA repair}}')
e = ('A proto-oncogene needs one mutated allele, a tumor suppressor needs both lost<br>'
     'Apoptosis genes decide if a damaged cell dies<br>Failed DNA repair feeds new mutations into all the others<br><br>')
rf = fb(t, e, [('Four classes of regulatory genes targeted in cancer:', 'oncogenes', 'oncogene é a forma mutada; a classe normal alvo é o proto-oncogene'),
               ('genes', 'growth factor', 'fator de crescimento é produto de proto-oncogene, não classe separada'),
               ('genes', 'cell cycle', 'genes do ciclo estão dentro de proto-oncogenes e supressores; a aula lista apoptose como classe'),
               ('genes', 'mismatch', 'mismatch é um tipo de reparo; a classe é reparo do DNA')],
        ['eixo do organizador: classes de genes reguladores'], [], 'Quatro classes em dois índices de dois; verso diz o papel de cada classe e por que reparo alimenta as outras.')
add(nid, {'Text': t, 'Extra': e}, comandos=['comentario'], ev={'comentario': {'motivo': 'Verso novo com o papel de cada classe (um alelo × dois, decisão de morrer, mutações novas); saiu o metatexto Lesson 76'}},
    reescrito=True, modelo={'tipo': 'T4', 'nid': '1792753605841'}, rf=rf, busca=BUSCA_DECK, nids=[1794420132528, 1794420132781, 1794420112580], corrigidos=[],
    causa='Verso com metatexto (Lesson 76 details) e sem dizer o que cada classe faz; quatro lacunas no mesmo índice',
    como='Verso explica cada classe; índices 2 a 2.', evid={'comando:comentario': 'Extra reescrito, sem metatexto'}, **PQ)

nid = 1794420132528
e = ('This increases the risk of cancer. You only need a mutation in ONE allele<br>'
     'The mutant protein is overactive or always on, so it signals whatever the normal allele does (dominant effect)<br>'
     'Tumor suppressors are the opposite: both alleles must be lost<br><br>')
add(nid, {'Extra': e}, comandos=['comentario'], ev={'comentario': {'motivo': 'Verso AnKing preservado e acrescido do porquê de um alelo bastar (efeito dominante) e do contraste com supressores'}},
    busca=BUSCA_DECK, nids=[1794420132781, 1794420132280], corrigidos=[],
    causa='O verso afirmava que basta um alelo sem dizer por quê; o porquê é o efeito dominante da proteína hiperativa',
    como='Linha do mecanismo dominante e contraste com supressor.', evid={'comando:comentario': 'Extra acrescido'}, **PQ)

nid = 1794420135379
t = ('<div data-nebli-organizacao="true">Main DNA check of each cell cycle <b>checkpoint</b>:<br><br><b>G1/S</b>: {{c1::damage}}<br><b>G2/M</b>: complete {{c1::replication}}</div>')
e = ('p53 and RB hold the cell at G1/S until the damage is repaired, or send it to apoptosis<br>'
     'Cancer cells that lose these checkpoints divide with damaged DNA, which feeds genomic instability<br><br>'
     + img('coment2011-ciclo-pontos-controle.png') + '<br><br>')
rf = fb(t, e, [('Main DNA check of each cell cycle', 'cell size', 'tamanho é checado em G1/S, mas o título restringe à checagem do DNA'),
               ('complete', 'repair', 'G2/M também confere reparo, mas a pista complete pede o que é exclusivo dele: replicação terminada')],
        ['universo do card: os pontos de checagem do ciclo', 'rótulo da primeira linha, a transição G1 para S', 'rótulo da segunda linha, a transição G2 para M'], [],
        'Cue de um rótulo por linha e uma palavra oculta, como Davi pediu; o título diz que se trata da checagem do DNA para a resposta ser única.')
add(nid, {'Text': t, 'Extra': e}, comandos=['imagem'], ev={'imagem': {'motivo': 'Figura trocada pelo original vetorial do Robbins (Fig. 3-7, em português), nítida, no lugar da cópia JPEG ruidosa', 'inspecao': 'Abri: ciclo G1-S-G2-M com Controle de dano ao DNA (G1/S) e Controle de DNA danificado ou não duplicado (G2/M) legíveis; 1463 px, render a 260 dpi'}},
    reescrito=True, modelo={'tipo': 'T4', 'nid': '1792659588301'}, rf=rf, busca=BUSCA_DECK + '; BC40 por tag (checkpoint)',
    nids=[1794544516414, 1794544516663, 1794420135631], corrigidos=[],
    causa='Cues longos (before DNA synthesis, then repair or apoptosis) e figura JPEG com ruído; Davi pede o padrão de uma palavra por aspecto',
    como='Rótulo G1/S e G2/M com uma palavra oculta; figura vetorial do Robbins; o card irmão 1794544516414 (critério → nome) segue no sentido inverso.',
    evid={'comentario': 'escrita no padrão de uma palavra', 'comando:imagem': 'coment2011-ciclo-pontos-controle.png aberta'}, midia=['coment2011-ciclo-pontos-controle.png'], **ORG)

nid = 1794420135880
t = 'Tumor cells that travel in vessels or cavities and grow as an <b>implant</b> <u>separate from the primary</u> form a {{c1::metastasis}}, proof of malignancy'
e = ('Invasion grows by contiguity and stays connected to the primary<br>'
     'About 30% of solid tumors have metastases at diagnosis<br><br>')
rf = fb(t, e, [('grow as an implant separate from the primary form a', 'invasion', 'invasão cresce por contiguidade e continua ligada ao primário; a frente diz implante separado')],
        ['o objeto que a frente define, o implante à distância'], [],
        'Processo visível (viajar por vaso ou cavidade, crescer separado) e a lacuna no nome; o verso traz o vizinho que confunde, a invasão.')
add(nid, {'Text': t, 'Extra': e}, comandos=['escrita'], ev={'escrita': {'motivo': 'Frente reescrita: processo na frente e lacuna no nome metastasis; descontínuo saiu da lacuna, que era um adjetivo inferível por oposição a contiguity'}},
    reescrito=True, modelo={'tipo': 'T1', 'nid': '1793984255474'}, rf=rf, busca=BUSCA_DECK, nids=[1795138017993, 1794420136378], corrigidos=[],
    causa='Lacuna num adjetivo (discontinuous) que saía por oposição a contiguity, escrito na mesma frase',
    como='Lacuna no nome que o processo produz; contraste com invasão no verso.', evid={'comando:escrita': 'tapada a lacuna, nada na frente dá a resposta por oposição'},
    familia='oposicao-entrega', gate='', nao_mec='Resposta por oposição a um antônimo visível é semântica; o revisor aplica o teste da derivação (padrão consolidado)',
    indicacao='Lacuna não cai em adjetivo cujo antônimo está na mesma frase; a lacuna vai no nome que o processo visível produz',
    exemplo='implant {{c1::discontinuous}}... unlike... contiguity → implant separate from the primary form a {{c1::metastasis}} (1794420135880)')

nid = 1794420136131
e = ('More cells and more divisions give more chances for a subclone that invades and survives in vessels<br>'
     'There are exceptions: small slow tumors may metastasize widely, and some large ones stay local for years<br><br>')
add(nid, {'Extra': e}, comandos=['comentario'], ev={'comentario': {'motivo': 'Verso agora dá o porquê dos três preditores (mais células e divisões, mais chance de subclone metastático) antes da ressalva'}},
    busca=BUSCA_DECK, nids=[1794420128377, 1794420136378], corrigidos=[],
    causa='O verso só trazia a ressalva das exceções, sem explicar por que agressividade, crescimento e tamanho predizem metástase',
    como='Linha do porquê antes da ressalva.', evid={'comando:comentario': 'Extra reescrito'}, **PQ)

nid = 1794420136378
e = ('Carcinomas reach the regional nodes first, starting with the sentinel node<br>'
     'Thin-walled veins are easily penetrated, so blood spread goes to the liver (portal) and lungs (caval)<br>'
     'Ovarian carcinoma sheds cells into the peritoneum<br><br>')
add(nid, {'Extra': e}, comandos=['comentario'], ev={'comentario': {'motivo': 'Verso reescrito: um porquê por via (veia de parede fina, linfonodo sentinela, cavidade peritoneal); frente de Davi preservada'}},
    busca=BUSCA_DECK + '; Robbins cap. 7 (vias de disseminação)', nids=[1794420136631, 1794420137031, 1794420138029], corrigidos=[],
    causa='Verso com ponto e vírgula que listava destinos sem dizer por que o sangue leva ao fígado e ao pulmão',
    como='Frente editada por Davi preservada (Modelo); verso com o mecanismo de cada via, segundo o Robbins.',
    evid={'comando:comentario': 'Extra reescrito', 'comentario': 'VISTO na edição de Davi; vira Modelo em modelos-G2.md'}, valid='aprovado: “em organizadores, economizar palavras é essencial / melhorei, aprende”', **ORG)

nid = 1794420137031
e = ('e.g., breast cancer: into lymphatics → axillary lymph nodes<br>Tumor cells arrive by afferent lymphatics and first fill the subcapsular sinus of the node<br><br>'
     + img('coment2011-linfonodo-axilar-metastase.jpg') + '<br><br>')
add(nid, {'Extra': e}, busca=BUSCA_DECK, nids=[1794420137278, 1794420136378], corrigidos=[],
    causa='Figura AnKing de corpo inteiro com todos os grupos de linfonodos, 3413 × 1755 px: no celular os rótulos ficam ilegíveis e o alvo (linfonodo regional) se perde',
    como='Micrografia focal (Robbins 7-17): linfonodo axilar com o seio subcapsular cheio de carcinoma de mama, mais a linha de como as células chegam.',
    evid={'comentario': 'coment2011-linfonodo-axilar-metastase.jpg aberta: seio subcapsular distendido por células tumorais; 722 × 475 px'},
    midia=['coment2011-linfonodo-axilar-metastase.jpg'], **IMG)

nid = 1794420138778
a = campos_vivos(nid)
t = 'In the <b>seed-and-soil</b> model, blood carries tumor cells to many organs, but a metastasis grows only where the local {{c1::microenvironment}} <u>supports</u> the cells'
e = ('Venous and lymphatic drainage decide where cells arrive, which explains liver and lung<br>'
     'The soil decides where they grow, so prostate and breast cancer favor bone<br><br>')
rf = fb(t, e, [('grows only where the local supports the cells', 'stroma', 'estroma é só um componente; o modelo fala do ambiente local inteiro do órgão (matriz, células, sinais)')],
        ['nome do modelo que o card explica'], [], 'A frente separa chegar (sangue) de crescer (solo) e cobra o nome do solo; o verso dá um exemplo de cada lado.')
add(nid, {'Text': t, 'Extra': e}, comandos=['escrita'], ev={'escrita': {'motivo': 'Frente reescrita com o contraste chegar × crescer que dá sentido ao modelo; verso com exemplo de cada lado'}},
    reescrito=True, modelo={'tipo': 'T1', 'nid': '1792695019413'}, rf=rf, busca=BUSCA_DECK, nids=[1794420138528, 1795138024465, 1795115396785], corrigidos=[1795115396785],
    causa='A frente dizia só que as células preferem órgãos com microambiente favorável, sem a oposição entre o que leva a célula (drenagem) e o que a deixa crescer',
    como='Mecanismo em duas etapas na frente, lacuna no nome do solo.', evid={'comando:escrita': 'frente reescrita'},
    familia='explica-nao-descreve', gate='', nao_mec='explica × descreve é julgamento do revisor (gate 11 só nas corridas de deck)',
    indicacao='Card de modelo teórico diz na frente as duas partes que o modelo separa e cobra o nome que liga as duas',
    exemplo='favor organs whose {{c1::microenvironment}} supports → blood carries cells to many organs, but grows only where the {{c1::microenvironment}} supports (1794420138778)')

nid = 1794420139328
e = ('Locally destructive, but rarely metastasize<br>'
     'The brain lacks conventional lymphatic drainage and these tumors rarely enter systemic veins, so they spread through the CSF instead<br>'
     'They kill by local growth inside the closed skull<br><br>')
add(nid, {'Extra': e}, comandos=['comentario'], ev={'comentario': {'motivo': 'Verso AnKing acrescido do porquê (sem drenagem linfática convencional, disseminação pelo líquor) e da consequência'}},
    busca=BUSCA_DECK, nids=[1794420139078], corrigidos=[], causa='Verso repetia a frente (raramente metastatizam) sem dizer por quê',
    como='Porquê anatômico e consequência em duas linhas.', evid={'comando:comentario': 'Extra acrescido'}, **PQ)

nid = 1794420139578
a = campos_vivos(nid)
e = (pt(('tumor grade', 'grau histológico do tumor'), ('stage', 'estadiamento')) + a['Extra']
     + '<br>Higher grade means less differentiation and more mitoses, which usually means faster growth<br>'
     + 'Stage, the extent of spread, predicts outcome better than grade<br><br>')
add(nid, {'Extra': e}, comandos=['comentario'], ev={'comentario': {'motivo': 'Verso explica o que o grau prediz e por que perde para o estadiamento; tradução'}},
    busca=BUSCA_DECK, nids=[1794420139828, 1794420140079, 1794420140828], corrigidos=[], causa='O verso redizia a definição do grau sem dizer o que um grau alto significa nem sua relação com o estadiamento',
    como='Consequência do grau e contraste com estadiamento.', evid={'comando:comentario': 'Extra acrescido'}, **PQ)

nid = 1794420140579
t = '<div data-nebli-organizacao="true"><b>TNM staging</b>:<br><br>T: primary tumor ({{c1::size}})<br>N: lymph nodes ({{c1::regional}})<br>M: metastasis ({{c1::distant}})</div>'
e = (pt(('staging', 'estadiamento'), ('regional lymph nodes', 'linfonodos regionais'), ('distant metastasis', 'metástase à distância'))
     + 'T also scores local extent, with criteria that depend on the site<br><br>')
rf = fb(t, e, [('T: primary tumor (', 'extent', 'extensão local também entra no T; recuperar uma ou outra mostra o critério, o verso junta as duas'),
               ('N: lymph nodes (', 'number', 'número de linfonodos refina o N em alguns sítios, mas o critério que define o N é linfonodo regional'),
               ('M: metastasis (', 'present', 'presença sozinha não separa do N; o critério é a distância, fora da drenagem regional')],
        ['título com o eixo: o sistema TNM de estadiamento'], [FPT], 'Cada letra com seu significado visível e uma palavra por critério entre parênteses, como Davi pediu; a frase longa saiu da lacuna.')
add(nid, {'Text': t, 'Extra': e}, reescrito=True, modelo={'tipo': 'T4', 'nid': '1792065031181'}, rf=rf, busca=BUSCA_DECK,
    nids=[1794420141127, 1794420141380, 1794420141629, 1794420140328], corrigidos=[1794420141629],
    causa='Lacunas com frases inteiras (size and/or local extent of the primary tumor), impossíveis de recuperar iguais',
    como='Uma palavra por critério entre parênteses; explicação longa no verso com tradução.', evid={'comentario': 'uma palavra entre parênteses por critério'}, **LONGA)

nid = 1794420141876
e = (pt(('dysplasia', 'displasia'),) + 'Persistent stress keeps cells dividing, and each division is another chance for a replication error, while the irritant itself often damages DNA<br>'
     'Example: Barrett metaplasia, then dysplasia, then adenocarcinoma<br><br>')
add(nid, {'Extra': e}, comandos=['comentario'], ev={'comentario': {'motivo': 'Verso agora explica por que metaplasia ou hiperplasia persistentes levam a displasia e dá o exemplo de Barrett; tradução'}},
    busca=BUSCA_DECK, nids=[1792240574794, 1794420142128, 1792240574547], corrigidos=[1792240574547],
    causa='Verso de uma frase genérica (terreno fértil) que não diz como a adaptação vira displasia',
    como='Mecanismo (divisão contínua e dano do irritante) e exemplo.', evid={'comando:comentario': 'Extra reescrito'}, **PQ)

nid = 1794420142732
e = (pt(('leukoplakia', 'leucoplasia'), ('erythroplakia', 'eritroplasia')) + 'Biopsy at time of diagnosis<br>'
     'Leukoplakia is a white plaque of thickened keratin that cannot be scraped off<br>'
     'Erythroplakia is a red, thin patch with much more dysplasia, so its cancer risk is higher<br><br>'
     + img('coment2011-leucoplasia-oral.jpg') + '<br><br>')
add(nid, {'Extra': e}, comandos=['comentario', 'imagem'],
    ev={'comentario': {'motivo': 'Verso explica o que é cada lesão e por que a eritroplasia tem risco maior'},
        'imagem': {'motivo': 'Foto real de leucoplasia da mucosa jugal, do acervo AnKing (nota 1500235281810)', 'inspecao': 'Abri: placa branca na mucosa jugal, sem descamar; 572 × 482 px, legível a 390 px. Não há foto de eritroplasia no acervo; o verso descreve'}},
    busca=BUSCA_DECK + '; AnKing leukoplakia/erythroplakia (58 e 5 notas)', nids=[1794420142379, 1482191380555, 1500235281810], corrigidos=[],
    causa='Verso de uma linha sobre conduta (biópsia) sem dizer o que são as lesões nem por que precedem o carcinoma; card visual sem figura',
    como='Definições e o porquê do risco, foto real.', evid={'comando:comentario': 'Extra reescrito', 'comando:imagem': 'coment2011-leucoplasia-oral.jpg'},
    midia=['coment2011-leucoplasia-oral.jpg'], **IMG)

nid = 1794420143627
t = 'In women (US, 2019 estimates shown in class), <b>breast cancer</b> had the most new cases. Which cancer caused the most deaths?<br><br>{{c1::Lung cancer}}'
e = ('Lung cancer is found late and lacks effective screening<br>'
     'Incidence counts new diagnoses, mortality deaths, case fatality deaths among the diagnosed<br>Top: new cases. Bottom: deaths<br><br>'
     + img('coment2011-siegel2019-mulheres.png') + '<br><br>')
rf143 = fb(t, e, [('Which cancer caused the most deaths?', 'Breast cancer', 'mama lidera os casos, não os óbitos: na tabela, pulmão 23% dos óbitos contra 15% da mama')],
        ['o vizinho que confunde, líder em casos novos, contra o qual se pergunta o óbito'], [],
        'Pergunta curta com o contexto (mulheres, EUA 2019) e o vizinho visível; a resposta é o nome do câncer.')
add(nid, {'Text': t, 'Extra': e}, comandos=['comentario', 'imagem'], reescrito=True, modelo={'tipo': 'T5', 'nid': '1791625434333'}, rf=rf143,
    ev={'comentario': {'motivo': 'Verso explica por que o pulmão mata mais apesar de menos casos (diagnóstico tardio, sem rastreamento eficaz)'},
        'imagem': {'motivo': 'Recorte da tabela de Siegel 2019 da lâmina da aula 74 (slide 2): colunas das mulheres, casos novos e óbitos', 'inspecao': 'Abri: em cima mama 268.600 (30%) no topo; embaixo pulmão 66.020 (23%) acima da mama 41.760; ampliado 3×, nomes e números legíveis a 390 px'}},
    busca=BUSCA_DECK, nids=[1794420143877, 1794420144378, 1795115396799], corrigidos=[],
    causa='O verso definia incidência, mortalidade e letalidade, mas não explicava por que o pulmão mata mais; a lâmina da aula com os números não estava no card',
    como='Porquê no verso e o recorte da tabela da aula.', evid={'comando:comentario': 'Extra reescrito', 'comando:imagem': 'coment2011-siegel2019-mulheres.png'},
    midia=['coment2011-siegel2019-mulheres.png'], **IMG)

nid = 1795088287276
a = campos_vivos(nid)
t = a['Text'].replace('tumors</b>&nbsp;he <u>benign</u>', 'tumors</b>&nbsp;the <u>benign</u>')
add(nid, {'Text': t}, estado='visto', reescrito=False, busca=BUSCA_DECK, nids=[1795088287631, 1794420113629, 1795088286891], corrigidos=[],
    causa='Elogio de Davi à própria edição: tirou a frase da regra e escondeu os dois nomes no mesmo índice com benign/malignant sublinhados',
    como='Só o erro de digitação he → the corrigido; a edição de Davi vira Modelo §T3.', evid={'comentario': 'VISTO; Modelo em modelos-G2.md'}, valid='aprovado: “melhorei”',
    familia='elogio-par-nomenclatura', gate='', nao_mec='Escolher esconder os dois nomes juntos é decisão didática; o gate só confere índice',
    indicacao='Par benigno/maligno do mesmo tecido: os dois nomes no mesmo índice, benign e malignant sublinhados, sem frase de regra antes',
    exemplo='...follow the mesenchymal naming rule. The benign name is chondroma and the malignant name is {{c1::chondrosarcoma}} → the <u>benign</u> name is {{c1::chondroma}} and the <u>malignant</u> name is {{c1::chondrosarcoma}} (1795088287276)')

# =============== SIMILARES (varredura) ===============
def T(n): return campos_vivos(n)['Text']
def E(n): return campos_vivos(n)['Extra']
LONG = {
 1795115396783: ('<b>Clonal tree</b> of a primary tumor and its metastasis:<br><br>Mutation in every sample: {{c1::trunk}}<br>Mutation only in the metastasis: {{c1::branch}}', None),
 1795115396784: ('A targeted drug shrinks the <b>primary tumor</b>, but a metastasis can keep growing because treatment <u>selects</u> clones that already carry {{c1::resistance}}', None),
 1795115396785: ('Before any treatment, a <b>liver metastasis</b> can be enriched for a subclone that was rare in the primary tumor, because the liver microenvironment favors it: clonal {{c1::selection}}', None),
 1795115396788: ('A tumor keeps dividing but stays the same size when cell {{c1::loss}} matches cell <b>production</b>', None),
 1795115396790: ('Two tumors have 10,000 cycling cells each, among <b>20,000</b> and <b>200,000</b> viable cells. Their growth fractions are {{c1::50}}% and {{c1::5}}%', 'The fraction uses all viable tumor cells as the denominator<br>Large tumors carry proportionally more quiescent cells<br><br>'),
 1795115396792: ('<b>p53 response to DNA damage</b>:<br><br>Repairable damage: cycle {{c1::arrest}} (p21)<br>Severe persistent damage: {{c1::apoptosis}} (BAX, PUMA)', None),
 1795115396794: ('A <b>platelet coat</b> helps circulating tumor cells survive before extravasation because it shields them from {{c1::NK cells}}', None),
 1795115396795: ('A circulating tumor cell forms a <b>metastatic deposit</b> only after two more steps: exit from the vessel, {{c1::extravasation}}, and growth in the new tissue, {{c1::colonization}}', None),
 1795115396796: ('<b>VEGF</b> from the tumor drives {{c1::angiogenesis}}, whose vessels feed the mass and also let tumor cells enter the blood', None),
 1795115396798: ('<b>Repeated hepatocyte injury</b> raises the risk of hepatocellular carcinoma because inflammatory {{c1::oxidants}} damage DNA while repeated {{c1::regeneration}} multiplies replication errors', None),
 1795115396800: ('Annual cancer <b>deaths</b> can rise while the standardized <b>mortality rate</b> falls, because of population growth and {{c1::aging}}', None),
 1795115396801: ('After migration, a population\'s cancer incidence approaches that of the <b>destination</b> across generations, which supports a role of {{c1::environmental}} exposures', None),
 1795115396802: ('How each lowers <b>invasive cervical cancer</b>:<br><br>Screening: treats {{c1::precursors}} before invasion<br>HPV vaccine: prevents {{c1::infection}} by oncogenic types', None),
 1794420141629: ('<b>Clinical stage</b> uses examination, imaging and biopsy before treatment. What adds the evidence for <b>pathologic stage</b> after upfront surgery?<br><br>{{c1::Histology}} of the resected tumor and sampled nodes', None),
}
for n, (tt, ee) in LONG.items():
    c = {'Text': tt}
    if ee: c['Extra'] = ee
    sim(n, c, 'Lacuna com frase-resposta inteira (até 15 palavras): impossível recuperar igual; raciocínio visível e lacuna de 1–2 palavras', LONGA['indicacao'])
sim(1794544518090, {'Text': T(1794544518090).replace('{{c1::A-type cyclins}}', '{{c2::A-type cyclins}}').replace('{{c1::B-type cyclins}}', '{{c2::B-type cyclins}}')},
    'Organizador com 4 lacunas no mesmo índice; 2 a 2 como pedido em 1794420112580', 'Organizador com 4 lacunas vira dois índices de duas, sem esvaziar índice existente')
sim(1794420116782, {'Text': T(1794420116782).replace('{{c1::mesothelioma}}', '{{c2::mesothelioma}}').replace('{{c1::seminoma}}', '{{c2::seminoma}}')},
    'Organizador com 4 lacunas no mesmo índice; 2 a 2 como pedido em 1794420112580', 'Organizador com 4 lacunas vira dois índices de duas, sem esvaziar índice existente')
sim(1794420143130, {'Text': T(1794420143130).replace('{{c1::geographic and environmental}} factors', '{{c1::environment}}')},
    'Lacuna de três palavras num organizador; Davi pede uma palavra por aspecto (1794420131282)', ORG['indicacao'])
sim(1795138019818, {'Text': '<div data-nebli-organizacao="true">Forces that <b>select tumor clones</b>:<br><br>Intrinsic diversity: efficiency of {{c1::DNA repair}}<br>Extrinsic removal: {{c1::immune surveillance}}</div>',
                    'Extra': 'DNA repair sets how fast new mutations and diversity arise<br>Immune surveillance removes aberrant clones and declines with age, which immunotherapy tries to reawaken<br><br>'},
    'Cue de organizador com 9 a 10 palavras; Davi: em organizadores economizar palavras é essencial (1794420136378). Explicação dos cues passa ao verso', ORG['indicacao'])
PTS = {
 1794420120356: (('anaplasia', 'anaplasia'), ('lack of differentiation', 'perda de diferenciação')),
 1795115396781: (('anaplasia', 'anaplasia'), ('atypical mitoses', 'mitoses atípicas')),
 1794420125378: (('dysplasia', 'displasia'), ('preinvasive', 'pré-invasivo')),
 1795115396782: (('desmoplasia', 'desmoplasia'), ('stromal reaction', 'reação estromal')),
 1794420140328: (('stage', 'estadiamento'), ('lymph nodes', 'linfonodos')),
 1794420140828: (('stage', 'estadiamento'), ('grade', 'grau histológico')),
 1795115396797: (('stage', 'estadiamento'), ('grade', 'grau histológico')),
 1794420137278: (('sentinel node', 'linfonodo sentinela'),),
 1794420138279: (('peritoneal carcinomatosis', 'carcinomatose peritoneal'), ('omental caking', 'espessamento tumoral do omento')),
 1794420138528: (('tumor embolus', 'êmbolo tumoral'), ('seed and soil', 'semente e solo')),
 1794420142379: (('actinic keratosis', 'ceratose actínica'), ('squamous cell carcinoma', 'carcinoma espinocelular')),
 1794420122780: (('cancer stem cells', 'células-tronco tumorais'),),
 1794420133076: (('capsule', 'cápsula'), ('benign tumor', 'tumor benigno')),
 1794420126352: (('promotion', 'promoção'), ('progression', 'progressão')),
 1794420134078: (('matrix metalloproteinases', 'metaloproteinases da matriz'), ('basement membrane', 'membrana basal')),
 1794420122028: (('vimentin', 'vimentina'), ('intermediate filament', 'filamento intermediário')),
}
for n, prs in PTS.items():
    sim(n, {'Extra': pt(*prs) + E(n)}, 'Termo técnico em inglês sem o bloco Em português; mesmo defeito de 1794420131528 (“faltou tradução”)', TRAD['indicacao'])

# varredura: todos os nids dos dois decks, uma passada; decisões
todos = sorted(VIVO)
mud = {p['nid'] for p in PROP if p['campos']} | {s['nid'] for s in SIM}
for n in todos:
    VAR[str(n)] = dict(avaliacoes=1, decisao='corrigido' if n in mud else ('item da rodada' if n in RODADA else 'bom'))
for n in [1794420121527, 1794420130030, 1795115396786, 1795115396787, 1795115396791]:
    VAR[str(n)] = dict(avaliacoes=2, decisao='bom: lacuna de 2–3 palavras técnicas inseparáveis, dentro do limite de 3')

json.dump(PROP, open(P/'propostas-G2.json', 'w'), ensure_ascii=False, indent=1)
json.dump(SIM, open(P/'similares-G2.json', 'w'), ensure_ascii=False, indent=1)
json.dump(VAR, open(P/'varredura-G2.json', 'w'), ensure_ascii=False, indent=1)
json.dump(REL, open(P/'relatorio-anking-G2.json', 'w'), ensure_ascii=False, indent=1)
json.dump([], open(P/'novas-G2.json', 'w'))
print(len(PROP), 'propostas;', len(SIM), 'similares;', len(REL), 'AnKing alteradas;', sum(1 for p in PROP if p['estado'] == 'visto'), 'vistos')
