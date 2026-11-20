"""Aplica nas propostas/similares do G1 as decisões sobre o parecer do Revisor Mestre (20/11)."""
import json, re, html
from pathlib import Path
P = Path(__file__).resolve().parents[1]
ST = 'style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto"'
img = lambda f: f'<img src="{f}" {ST}>'
OW = lambda s: f'<div data-nebli-organizacao="true">{s}</div>'
prop = {p['nid']: p for p in json.load(open(P / 'propostas-G1.json'))}
sim = json.load(open(P / 'similares-G1.json'))
VIVO = {n['nid']: n for n in json.load(open(P / 'g1-deck70-vivo.json'))}
R = {i['nid']: i for i in json.load(open(P / 'RODADA.json'))['itens']}
lac = lambda r, p, a, n: dict(resposta=r, pista=p, alternativa=a, porque_nao=n)
d = lambda t, f: dict(trecho=t, funcao=f)
F_RESP = 'Negrito na própria resposta, a palavra que discrimina, como nas edições de Davi (mastócito, cerebelo): aparece no verso e fixa o termo.'


def setp(nid, T=None, E=None, lacunas=None, dT=None, dE=None, clareza=None, **kw):
    it = prop[nid]
    if T is not None:
        it['campos']['Text'] = T
    if E is not None:
        it['campos']['Extra'] = E
    if lacunas is not None:
        it['revisao_feedback'] = {"lacunas": lacunas, "destaques": {"Text": dT or [], "Extra": dE or []}, "clareza": clareza}
    it.update(kw)


# (1) 1794491887415: lacuna volta para diastole
setp(1794491887415,
     T="In shock, a faster heart offsets a smaller stroke volume, but a <u>very fast heart</u> has a shorter {{c1::<b>diastole</b>}} and fills less",
     E="Cardiac output is heart rate times stroke volume.<br>A faster rate shortens diastole most, so stroke volume keeps falling.<br><br>" + img('coment2011-fc-vs-tabela.png') + "<br><br>",
     lacunas=[lac("diastole", "a faster heart offsets a smaller stroke volume, but a very fast heart has a shorter", "systole", "A sístole encurta pouco com a frequência; a fase de enchimento, que é a que encolhe mais e limita o volume sistólico, é a diástole.")],
     dT=[d("diastole", F_RESP)], dE=[],
     clareza="Contexto (choque), compensação (coração mais rápido segura o débito) e limite (diástole curta, enche menos) em ordem; a lacuna é o limite da compensação.")
prop[1794491887415]['comandos_evidencias']['escrita']['motivo'] = "A lacuna fica no limite da compensação (diástole), sem 'to fill' entregando; o volume sistólico, derivável de DC = FC × VS, fica visível."
prop[1794491887415]['memoria']['como_melhorou'] = "Frente diz a compensação e o limite (diástole curta); verso dá DC = FC × VS; tabela da aula mostra FC ↑ e VS ↓."

# (3) 1794491885613
setp(1794491885613,
     T="In <b>cardiogenic shock</b>, retained salt and water <u>back up behind the failing heart</u>, so {{c1::<b>central venous</b>}} pressure rises",
     E="Early pure pump failure can still show a relatively low pressure, until retained fluid builds up.<br>Hypovolemic shock has a low central venous pressure.<br><br>" + img('coment2011-pvc-tabela.png') + "<br><br>",
     lacunas=[lac("central venous", "retained salt and water back up behind the failing heart", "pulmonary capillary wedge", "A pressão de capilar pulmonar sobe atrás do coração esquerdo; o volume retido que volta pelas veias sistêmicas eleva a pressão venosa central, a coluna da tabela que sobe no cardiogênico e cai no hipovolêmico.")],
     dT=[d("cardiogenic shock", "Tipo de choque que separa este card do hipovolêmico, onde a mesma pressão cai."), d("central venous", F_RESP)], dE=[],
     clareza="Contexto (choque cardiogênico), mecanismo (líquido retido represado atrás do coração) e alvo (pressão venosa central); o verso tira a contradição explicando a falha de bomba inicial.")
prop[1794491885613]['comandos_evidencias']['imagem']['inspecao'] = "Composição de duas colunas da imagem original da lâmina 3 (Type + Pressão Venosa Central), 417×773 sem ampliação; caixas vermelhas do slide retiradas por cor (sobra leve falha no 'e' de 'Relatively'); setas e 'Relatively low' legíveis a 390 px."

# (4)(5) organizadores: wrapper e tamanho
it = prop[1794491888736]
setp(1794491888736, T=OW(it['campos']['Text']), E="Massive bleeding can kill before any compensation starts.<br><br>")
it = prop[1794491895468]
setp(1794491895468, T=OW(it['campos']['Text']), E="The same mediators protect in small amounts and kill in large ones.<br><br>" + img('pt70-lps-dose.png') + "<br><br>")
it = prop[1794491899516]
setp(1794491899516, T=OW(it['campos']['Text']))

# (2) negrito: tema sai, resposta discriminante em negrito dentro da lacuna (edições de Davi), pista sublinhada
setp(1794491888167, T="After a <b>high spinal cord injury</b>, interruption of <u>descending sympathetic input</u> causes distributive shock through loss of {{c1::<b>vasomotor tone</b>}}.",
     lacunas=prop[1794491888167]['revisao_feedback']['lacunas'],
     dT=[d("high spinal cord injury", "Causa que separa o neurogênico dos outros distributivos."), d("vasomotor tone", F_RESP)],
     dE=[d("bradycardia", "Destaca o achado que diferencia o neurogênico do hipovolêmico.")],
     clareza=prop[1794491888167]['revisao_feedback']['clareza'])
setp(1794491888419, T="<b>Anaphylactic shock</b> is <u>distributive</u> because an {{c1::<b>IgE</b>}}-mediated reaction releases mediators that dilate vessels and increase permeability",
     lacunas=prop[1794491888419]['revisao_feedback']['lacunas'],
     dT=[d("Anaphylactic shock", "Tipo de choque, que separa este card dos outros distributivos."), d("IgE", F_RESP)],
     dE=[d("Histamine", "Leva o olho ao mediador principal, que o verso acrescenta.")],
     clareza=prop[1794491888419]['revisao_feedback']['clareza'])
setp(1794491889244, T="During compensated shock, <u>coronary and cerebral</u> vessels keep their flow because they respond little to {{c1::<b>sympathetic</b>}} vasoconstriction",
     lacunas=prop[1794491889244]['revisao_feedback']['lacunas'],
     dT=[d("sympathetic", F_RESP)], dE=[d("local metabolites", "Dá o mecanismo que substitui o controle simpático nessas áreas.")],
     clareza=prop[1794491889244]['revisao_feedback']['clareza'])

# (7) lacunas deriváveis
setp(1794491889492, T="In <b>progressive shock</b>, hypoxic cells make lactic acid, and the <u>falling pH</u> blunts the {{c1::<b>vasomotor</b>}} response, so arterioles dilate and blood pools",
     lacunas=[lac("vasomotor", "the falling pH blunts the", "baroreceptor", "O barorreflexo continua disparando; o que a acidose tira é a resposta do músculo arteriolar, que a lâmina 4 chama de resposta vasomotora.")],
     dT=[d("progressive shock", "Estágio que separa o card do compensado."), d("vasomotor", F_RESP)],
     dE=[d("DIC", "Leva o olho à consequência que liga o choque à segunda metade da aula.")],
     clareza="Estágio, causa (ácido lático, pH em queda) e alvo (a resposta vasomotora que se perde), com a consequência no fim.")
prop[1794491889492]['comandos_evidencias']['escrita']['motivo'] = "A lacuna saía da pista (glicólise anaeróbia → acidose lática); agora a lacuna é a resposta que o pH baixo apaga, termo da lâmina 4."
setp(1794491892317, T="In <b>cardiogenic shock</b>, hypotension lowers coronary perfusion and the <u>ischemic myocardium</u> pumps even less, a {{c1::<b>vicious cycle</b>}} that ends in death",
     lacunas=[lac("vicious cycle", "hypotension lowers coronary perfusion and the ischemic myocardium pumps even less", "positive feedback", "Descreve a mesma ideia em termo genérico de fisiologia; a lâmina 8 da aula nomeia o processo do choque cardiogênico como ciclo vicioso.")],
     dT=[d("cardiogenic shock", "Tipo de choque que separa o card dos outros."), d("vicious cycle", F_RESP)], dE=[d("systemic perfusion", "Destaca o ramo vizinho do mesmo fluxograma.")],
     clareza="Os três elos visíveis (hipotensão, perfusão coronária, miocárdio isquêmico) e o nome que a aula dá ao circuito na lacuna.")
prop[1794491892317]['comandos_evidencias']['escrita']['motivo'] = "A lacuna 'coronary' saía do contexto ('o coração piora a si mesmo'); agora os elos ficam visíveis e a lacuna é o nome do circuito na aula (ciclo vicioso, lâmina 8)."
setp(1794491893642, T="Microbial products in <b>sepsis</b> activate the plasma cascade that also <u>opsonizes and lyses microbes</u>, the {{c1::<b>complement</b>}} system, whose fragments activate the endothelium",
     E="C3a and C5a raise vascular permeability, and C5a strongly attracts neutrophils.<br>Complement joins TLR signaling and cytokines in the same inflammatory storm.<br><br>",
     lacunas=[lac("complement", "plasma cascade that also opsonizes and lyses microbes", "coagulation", "A coagulação também é cascata plasmática ativada na sepse, mas não opsoniza nem lisa micróbios; só o complemento faz as duas coisas.")],
     dT=[d("sepsis", "Situa o processo do card dentro do bloco de choque séptico."), d("complement", F_RESP)], dE=[],
     clareza="Contexto (sepse), pista funcional (opsoniza e lisa) que separa do vizinho coagulação, e alvo na lacuna; os fragmentos ficam no verso.",
     estado='pendente', comandos=[], midia=[],
     pendente_motivo="imagem: o recorte da lâmina 13 (figura de origem 600×396) fica borrado e só mostra C3a; nenhuma figura real legível achada; escrita corrigida, tag de imagem fica.")
prop[1794491893642]['comandos_evidencias'] = {}
prop[1794491893642]['memoria']['evidencia'] = {"comando:imagem": "pendente: figura da aula de baixa resolução", "lacuna": "fragmentos C3a/C5a fora da frente"}
setp(1794491894709, T="In sepsis, many lymphocytes die by {{c1::<b>apoptosis</b>}}, leaving the patient <u>immunosuppressed</u> and open to secondary infections",
     E="The survivors respond less, and counter-regulation by <b>IL-10</b> restrains inflammation further.<br><br>",
     lacunas=[lac("apoptosis", "leaving the patient immunosuppressed and open to secondary infections", "necrosis", "A necrose inflamaria e soltaria conteúdo celular; a perda de linfócitos na sepse é por apoptose, morte programada silenciosa, que é o que a aula ensina.")],
     dT=[d("apoptosis", F_RESP)], dE=[d("IL-10", "Destaca o mediador contrarregulador que o verso acrescenta.")],
     clareza="Contexto (sepse), alvo (o tipo de morte dos linfócitos) e consequência (imunossupressão e infecções secundárias).")
for _l, _p in zip(prop[1794491895218]['revisao_feedback']['lacunas'], ["After LPS enters the blood,", "peak first", "rises later"]):
    _l['pista'] = _p
setp(1794491895218, T="After <b>LPS</b> enters the blood, {{c2::<b>TNF</b>}} and {{c2::<b>IL-1</b>}} peak <u>first</u> and {{c1::<b>IL-6</b>}} rises <u>later</u>",
     lacunas=prop[1794491895218]['revisao_feedback']['lacunas'],
     dT=[d("LPS", "Estímulo que abre a curva do card."), d("TNF", F_RESP), d("IL-1", F_RESP), d("IL-6", F_RESP)],
     dE=[d("induce", "Mostra a relação causal entre o primeiro e o segundo pico.")],
     clareza=prop[1794491895218]['revisao_feedback']['clareza'])
setp(1794491899268, T="Coagulation factors are made in the <b>liver</b> and the {{c1::<b>mononuclear phagocyte</b>}} system, so production <u>cannot keep pace</u> with consumption in DIC",
     lacunas=prop[1794491899268]['revisao_feedback']['lacunas'],
     dT=[d("liver", "Primeira fonte, visível, que ajuda a lembrar a segunda."), d("mononuclear phagocyte", F_RESP)], dE=[],
     clareza=prop[1794491899268]['revisao_feedback']['clareza'])

# (6) fibrinólise: volta ao que estava, pendência declarada
it = prop[1793986744264]
it.update(campos={}, estado='pendente', comandos=[], comandos_evidencias={}, midia=[],
          pendente_motivo="imagem: a figura da aula (lâmina 6, origem 411×185) não mostra plasminogênio, plasmina nem fibrina e fica borrada ao recortar; a figura AnKing de fibrinólise já se repete em 5 notas do deck 69; nada trocado, tag de imagem fica.")
it['memoria'] = {"como_melhorou": "", "evidencia": {"comando:imagem": "pendente: sem figura real legível da via plasminogênio → plasmina sobre a fibrina"}, "validacao_davi": "sem_validacao"}

FIXP = {1794491895468: ["monocytes and endothelium cause", "TNF and IL-1 cause", "and DIC, that is, septic shock"],
        1794491899516: ["placental products, leukemic granules, endotoxin", "burns, meningococci: diffuse"]}
for _n, _ps in FIXP.items():
    for _l, _p in zip(prop[_n]['revisao_feedback']['lacunas'], _ps):
        _l['pista'] = _p
# verifica revisao_feedback: ordem e quantidade de lacunas/negritos
txt = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]*>', ' ', s or ''))).strip()
for p in prop.values():
    rf = p.get('revisao_feedback')
    if not p.get('reescrito') or not rf or 'Text' not in p['campos']:
        continue
    T = p['campos']['Text']
    E = p['campos'].get('Extra', R[p['nid']]['antes_campos'].get('Extra', '') if p['nid'] in R else '')
    resp = re.findall(r'\{\{c\d+::(.*?)(?:::.*?)?\}\}', T, re.S)
    assert len(resp) == len(rf['lacunas']), (p['nid'], resp)
    for r, l in zip(resp, rf['lacunas']):
        assert txt(r) == txt(l['resposta']), (p['nid'], r, l['resposta'])
        assert l['pista'] in txt(re.sub(r'\{\{c\d+::.*?\}\}', '', T, flags=re.S)), (p['nid'], l['pista'])
    for campo, val in (('Text', T), ('Extra', E)):
        bs = [txt(x) for x in re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>', val, re.I | re.S)]
        got = [x['trecho'] for x in rf['destaques'].get(campo, [])]
        if bs != got:
            rf['destaques'][campo] = [x for x in rf['destaques'].get(campo, []) if x['trecho'] in bs]
            got = [x['trecho'] for x in rf['destaques'][campo]]
        assert bs == got, (p['nid'], campo, bs, got)
json.dump(list(prop.values()), open(P / 'propostas-G1.json', 'w'), ensure_ascii=False, indent=1)

# similares: textos finais e ordem da micrografia
NOVO = {
 1791667097913: "<b>Anaphylatoxins</b> cause mast cell {{c1::<b>degranulation</b>}}, with <u>vasodilation</u> and increased vascular permeability",
 1794491879844: "Shock lowers systemic blood pressure through a fall in either <u>cardiac output</u> or {{c1::<b>effective circulating volume</b>}}",
 1794491888992: "In early <b>nonprogressive shock</b>, baroreceptors raise heart rate and vasoconstriction, and the <u>kidney retains sodium and water</u> through {{c1::<b>renin-angiotensin-aldosterone</b>}}",
 1794491889743: "In <b>irreversible shock</b>, death follows even after the <u>hemodynamics are corrected</u>, and acute tubular necrosis with {{c1::<b>anuria</b>}} marks this stage",
 1794491890813: "In <b>hypovolemic shock</b>, <u>low venous return</u> reduces ventricular stretch. The {{c1::<b>Frank–Starling</b>}} mechanism then lowers stroke volume despite tachycardia.",
 1794491891819: "In <b>cardiac tamponade</b>, venous blood returns but <u>cannot fill the compressed heart</u>, so central venous pressure is {{c1::high}}, unlike hypovolemic shock",
 1794491892067: "In <b>outflow obstruction</b> such as aortic stenosis, blood <u>cannot leave the heart</u>, so a large {{c1::<b>residual volume</b>}} remains and the ejection fraction is low",
 1794491892634: "Septic shock is the leading <u>cause of death</u> in {{c1::<b>intensive care</b>}} units, with mortality of 25 to 50%",
 1794491892893: "Septic shock needs a {{c1::<b>disseminated</b>}} infection by gram-positive bacteria, gram-negative bacteria or fungi",
 1794491893394: "Septic shock is sepsis with persistent {{c1::<b>hypotension</b>}} <u>despite fluid resuscitation</u>",
 1794491893892: "In sepsis, stress-driven glucose production and insulin resistance raise <u>blood glucose</u>, impairing {{c1::<b>neutrophil</b>}} chemotaxis and phagocytosis.",
 1794491894143: "After an early <u>burst of cortisol</u>, sepsis often leads to relative {{c1::<b>adrenal insufficiency</b>}}",
 1794491894392: "In septic shock, a <u>physiologic dose</u> of corticosteroids corrects relative adrenal insufficiency, but a <u>high dose</u> deepens {{c1::<b>immunosuppression</b>}}",
 1794491896069: "In septic shock, prolonged hypoperfusion kills cells by {{c1::<b>necrosis</b>}}. Their released <u>damage signals</u> drive inflammation and further impair perfusion.",
 1794491896739: "In septic shock, an acute <u>splenic infiltrate</u> of {{c1::<b>neutrophils</b>}} softens the spleen as released enzymes damage its supporting framework.",
 1794491897593: "In shock, the <b>adrenal cortex</b> thins because its cells use stored {{c1::<b>lipids</b>}} to <u>make corticosteroids</u>",
 1794491900919: "In DIC, plasmin activated by the clots produces {{c1::<b>fibrin degradation</b>}} products that <u>also block clotting</u>",
 1794491902268: "In DIC the endothelial injury continues, but new vascular lesions cannot be sealed because <u>platelets and factors</u> have been {{c1::consumed}}",
 1794491903314: "Consumed platelets and factors in DIC cause diffuse bleeding, where <u>pinpoint</u> hemorrhages are {{c1::<b>petechiae</b>}} and <u>larger</u> ones {{c1::<b>ecchymoses</b>}}",
 1794491903564: "The microscopic hallmark of DIC is <u>fibrin thrombi</u> in the {{c1::<b>capillaries</b>}} of lung, brain, kidney and heart",
 1794491903813: "<b>Fibrin thrombi</b> in the {{c1::<b>glomerular</b>}} capillaries during DIC cause <u>renal failure</u>",
}
for x in sim:
    if x['nid'] in NOVO:
        x['campos']['Text'] = NOVO[x['nid']]
        x['motivo'] += '; revisto após o Revisor Mestre: tema sem negrito, resposta discriminante em negrito na lacuna (edições de Davi), sublinhado na pista'
    if x['nid'] == 1794491896994:
        ex = VIVO[1794491896994]['fields']['Extra']
        x['campos']['Extra'] = ex.replace('<br><br>- Without tubular cells', '<br><br>Without tubular cells').replace('<br><br><br><img src="pt70-rim.png"', '<br><br><img src="pt70-rim.png"')
        x['motivo'] = 'linha do NEBLI sem hífen, mantida entre a micrografia que o texto AnKing descreve e a figura da aula'
json.dump(sim, open(P / 'similares-G1.json', 'w'), ensure_ascii=False, indent=1)

# novas: tira a cópia que repete o autoral da diástole
nov = [n for n in json.load(open(P / 'novas-G1.json')) if n['origem_anking'] != 1472146997848]
json.dump(nov, open(P / 'novas-G1.json', 'w'), ensure_ascii=False, indent=1)
v = json.load(open(P / 'varredura-G1.json'))
v['anking_secoes']['decisoes']['1472146997848']['decisao'] = 'fora: repete o autoral 1794491887415 (lacuna diastole restaurada pelo Revisor Mestre)'
json.dump(v, open(P / 'varredura-G1.json', 'w'), ensure_ascii=False, indent=1)
rel = [r for r in json.load(open(P / 'relatorio-anking-G1.json')) if r.get('origem_anking') != 1472146997848 and r.get('nid') != 1793986744264]
for r in rel:
    if r.get('nid') == 1794491896994:
        r['depois'] = next(x['campos']['Extra'] for x in sim if x['nid'] == 1794491896994)
json.dump(rel, open(P / 'relatorio-anking-G1.json', 'w'), ensure_ascii=False, indent=1)

pal = lambda s: len(txt(re.sub(r'<img[^>]*>', '', re.sub(r'\{\{c\d+::(.*?)(::.*?)?\}\}', r'\1', s))).split())
for p in prop.values():
    if p['nid'] in VIVO and 'Text' in p['campos']:
        e = p['campos'].get('Extra', VIVO[p['nid']]['fields'].get('Extra', ''))
        print(p['nid'], pal(p['campos']['Text']) + pal(e))
print('novas', len(nov), 'rel', len(rel))
