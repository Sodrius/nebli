"""Similares do G1: negrito dos autorais do deck 70, hífen e metatexto nas linhas NEBLI dos AnKing do 70. Sem escrita no Anki."""
import json, re
from pathlib import Path

P = Path(__file__).resolve().parents[1]
VIVO = {n['nid']: n for n in json.load(open(P / 'g1-deck70-vivo.json'))}
PLAN = json.load(open(P.parent / 'deck-aula-uc03-pt70-choque-civd-v2-2026-11-11/plan.json'))
PROP = {p['nid'] for p in json.load(open(P / 'propostas-G1.json'))}
CRIT_N = 'negrito só no tema (uma palavra por card) ou dentro da lacuna; falta sublinhado no mecanismo que puxa a resposta'
CRIT_H = 'linha acrescentada pelo NEBLI no verso de cópia AnKing começa com hífen (gate verso_com_hifen) ou traz metatexto'

TXT = {
 1791667097913: ("<b>Anaphylatoxins</b> cause mast cell {{c1::degranulation}}, with <u>vasodilation</u> and increased vascular permeability", None,
                 "negrito dentro da lacuna e a frase de efeitos inteira em negrito (excesso); fica o objeto em negrito e um efeito sublinhado"),
 1794491879844: ("<b>Shock</b> lowers systemic blood pressure through a fall in either <u>cardiac output</u> or {{c1::effective circulating volume}}", None,
                 "um só negrito no tema; o termo par visível (débito) ganha sublinhado e puxa o outro"),
 1794491888992: ("In early <b>nonprogressive shock</b>, baroreceptors raise heart rate and vasoconstriction, and the <u>kidney retains sodium and water</u> through {{c1::renin-angiotensin-aldosterone}}", None,
                 "estágio em negrito e a ação renal sublinhada no lugar de só 'shock'"),
 1794491889743: ("In <b>irreversible shock</b>, death follows even after the <u>hemodynamics are corrected</u>, and acute tubular necrosis with {{c1::anuria}} marks this stage", None,
                 "estágio em negrito e o critério sublinhado"),
 1794491890813: ("In <b>hypovolemic shock</b>, <u>low venous return</u> reduces ventricular stretch. The {{c1::Frank–Starling}} mechanism then lowers stroke volume despite tachycardia.", None,
                 "causa sublinhada (retorno venoso baixo) além do tipo de choque"),
 1794491891819: ("In <b>cardiac tamponade</b>, venous blood returns but <u>cannot fill the compressed heart</u>, so central venous pressure is {{c1::high}}, unlike hypovolemic shock", None,
                 "mecanismo sublinhado"),
 1794491892067: ("In <b>outflow obstruction</b> such as aortic stenosis, blood <u>cannot leave the heart</u>, so a large {{c1::residual volume}} remains and the ejection fraction is low", None,
                 "mecanismo sublinhado"),
 1794491892634: ("<b>Septic shock</b> is the leading cause of death in {{c1::intensive care}} units, with mortality of <u>25 to 50%</u>", None,
                 "número da aula sublinhado"),
 1794491892893: (None, "A <b>local</b> infection causes local vasodilation that the body can compensate.<br>Robbins notes gram-positive bacteria are now the most frequent cause, so 'endotoxic shock' is a poor name.",
                 "verso sem destaque no contraste local × disseminado"),
 1794491893142: ("<b>Endothelial changes in sepsis</b><br><br>More <u>tissue factor</u> and less thrombomodulin promote {{c1::thrombosis}}<br><u>Leaky junctions</u> allow fluid into tissues, causing {{c1::edema}}<br>More <u>nitric oxide</u> relaxes arteriolar muscle, causing {{c1::vasodilation}}", None,
                 "segunda linha do organizador sem destaque, ao contrário das outras duas"),
 1794491893394: ("<b>Septic shock</b> is sepsis with persistent {{c1::hypotension}} <u>despite fluid resuscitation</u>", None, "critério que define sublinhado"),
 1794491893892: ("In <b>sepsis</b>, stress-driven glucose production and insulin resistance raise <u>blood glucose</u>, impairing {{c1::neutrophil}} chemotaxis and phagocytosis.", None, "elo intermediário sublinhado"),
 1794491894143: ("After an early <u>burst of cortisol</u>, <b>sepsis</b> often leads to relative {{c1::adrenal insufficiency}}", None, "contraste temporal sublinhado"),
 1794491894392: ("In <b>septic shock</b>, a <u>physiologic dose</u> of corticosteroids corrects relative adrenal insufficiency, but a <u>high dose</u> deepens {{c1::immunosuppression}}", None, "as duas doses que discriminam sublinhadas"),
 1794491896069: ("In <b>septic shock</b>, prolonged hypoperfusion kills cells by {{c1::necrosis}}. Their released <u>damage signals</u> drive inflammation and further impair perfusion.", None, "consequência sublinhada"),
 1794491896739: ("In <b>septic shock</b>, an acute <b>splenic</b> infiltrate of {{c1::neutrophils}} <u>softens the spleen</u> as released enzymes damage its supporting framework.", None, "órgão em negrito e efeito sublinhado"),
 1794491897593: ("In <b>shock</b>, the <b>adrenal cortex</b> thins because its cells use stored {{c1::lipids}} to <u>make corticosteroids</u>",
                 "This is stress activity, not exhaustion: the cortex spends its lipid stores on corticosteroid synthesis.<br>In severe cases the gland turns hemorrhagic (Waterhouse-Friderichsen syndrome).",
                 "órgão em negrito, finalidade sublinhada; verso sem o metatexto 'see the DIC cards'"),
 1794491900919: ("In <b>DIC</b>, plasmin activated by the clots produces {{c1::fibrin degradation}} products that <u>also block clotting</u>", None, "efeito sublinhado"),
 1794491902268: ("In <b>DIC</b> the endothelial injury continues, but new vascular lesions cannot be sealed because <u>platelets and factors</u> have been {{c1::consumed}}", None, "o que falta sublinhado"),
 1794491903314: ("Consumed platelets and factors in <b>DIC</b> cause diffuse bleeding, where <u>pinpoint</u> hemorrhages are {{c1::petechiae}} and <u>larger</u> ones {{c1::ecchymoses}}", None, "os dois tamanhos que discriminam sublinhados"),
 1794491903564: ("The <u>microscopic</u> hallmark of <b>DIC</b> is fibrin thrombi in the {{c1::capillaries}} of lung, brain, kidney and heart", None, "nível de observação sublinhado"),
 1794491903813: ("<b>Fibrin thrombi</b> in the {{c1::glomerular}} capillaries during <b>DIC</b> cause <u>renal failure</u>", None, "achado em negrito e consequência sublinhada"),
}

SIM = []
VAR = {}
for nid, (t, e, motivo) in TXT.items():
    f = VIVO[nid]['fields']
    campos = {}
    if t and t != f['Text']:
        campos['Text'] = t
    if e:
        old = f['Extra']
        tail = old[old.find('<br><br><img'):] if '<br><br><img' in old else ''
        campos['Extra'] = e + (tail if tail else '<br><br>')
    SIM.append(dict(nid=nid, campos=campos, motivo=motivo, criterio=CRIT_N, reescrito=True))

# AnKing copies: linhas acrescentadas pelo NEBLI (extra_add) sem hífen
EA = {e['src']: e.get('extra_add', '') for e in PLAN['entries'] if e.get('kind') == 'text'}
for nid, n in VIVO.items():
    if 'NEBLI::origem::AnKing' not in n['tags'] or nid in PROP:
        continue
    src = next((int(t.split('nid-')[1]) for t in n['tags'] if t.startswith('NEBLI::source::nid-')), None)
    add = EA.get(src, '')
    ex = n['fields'].get('Extra', '')
    if add and add.lstrip().startswith('- ') and add in ex:
        novo_add = re.sub(r'(^|<br>)\s*-\s+', r'\1', add)
        novo_add = novo_add.replace('The lesson table shows spinal shock', 'The shock table shows spinal shock')
        SIM.append(dict(nid=nid, campos={'Extra': ex.replace(add, novo_add)}, motivo='linha do NEBLI no verso começava com hífen', criterio=CRIT_H, reescrito=False))

for nid, n in VIVO.items():
    decided = next((s for s in SIM if s['nid'] == nid), None)
    if nid in PROP:
        VAR[str(nid)] = {"avaliacoes": 1, "decisao": "corrigido (item da rodada)"}
    elif decided:
        VAR[str(nid)] = {"avaliacoes": 1, "decisao": "corrigido: " + decided['motivo']}
    else:
        VAR[str(nid)] = {"avaliacoes": 1, "decisao": "bom"}
# segunda passada: figura repetida e organizador de tipos
VAR['1794491900919']['avaliacoes'] = 2
VAR['1794491900919']['decisao'] += '; pendente: pt70-civd-patogenese repete no 1794491899516 e a aula não tem outra figura da patogênese (lâminas 26–28 só texto)'
VAR['1794491881185'] = {"avaliacoes": 2, "decisao": "bom: um negrito por linha no que separa (content/pump/container), padrão do mastócito"}

json.dump(SIM, open(P / 'similares-G1.json', 'w'), ensure_ascii=False, indent=1)
json.dump(VAR, open(P / 'varredura-G1.json', 'w'), ensure_ascii=False, indent=1)
print(len(SIM), 'similares;', sum(1 for s in SIM if s['criterio'] == CRIT_H), 'hífen;', len(VAR), 'cards na varredura')
