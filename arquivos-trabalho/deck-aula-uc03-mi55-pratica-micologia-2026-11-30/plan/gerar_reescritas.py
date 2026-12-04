# -*- coding: utf-8 -*-
"""Correcoes de forma nas copias de acervo (lacuna <= 3 palavras; sublinhado/italico fora da lacuna; excesso de negrito).
Gera plan/s4_reescrever.py a partir do plan.json ANTES das correcoes (rodar uma vez)."""
import json, re, pathlib
H = pathlib.Path(__file__).resolve().parent.parent
plan = json.loads((H / 'plan.json').read_text())
CL = re.compile(r'\{\{c(\d+)::(.*?)\}\}', re.S)
FIX = {  # (trecho, novo) sobre o texto ja sem sublinhado/italico dentro da lacuna
 'ak-1509746017401': [('{{c1::Oral or IV fluconazole, voriconazole::2 (include ROA)}}', 'Oral or IV {{c1::fluconazole::azole}}, voriconazole')],
 'ak-1556238737112': [('{{c1::Candida albicans (germ tubes)}}', '{{c1::<b>Candida albicans</b>}} (germ tubes)')],
 'ak-1509743957410': [('{{c1::Hydration w/ IV saline}}', 'Hydration with {{c1::<b>IV saline</b>}}')],
 'ak-1509747124822': [('{{c1::Topical azole (e.g., miconazole, clotrimazole)}}', 'Topical {{c1::<b>azole</b>}} (e.g., miconazole, clotrimazole)')],
 'ak-1789584170373': [('{{c2::Microscopia de campo escuro}}', 'Microscopia de {{c2::campo escuro}}')],
 'ak-1789584166460': [('{{c1::<strong>Máculas e placas múltiplas e confluentes, em face, pescoço e tronco superior.</strong>}}', '{{c1::<strong>Máculas</strong>}} e placas múltiplas e confluentes, em face, pescoço e tronco superior.')],
 'ak-1789584200983': [('{{c1::<strong>Locais com fezes de pássaros e morcegos.</strong>}}', 'Locais com fezes de {{c1::<strong>pássaros e morcegos</strong>}}.')],
 'ak-1509743058195': [('{{c1::Amphotericin B, nystatin (polyenes)}}', '{{c1::Amphotericin B, nystatin}} (polyenes)')],
 'ak-1499972321019': [('{{c1::the same size as::', '{{c1::the same size::'), ('}} <b>RBCs</b>', '}} as <b>RBCs</b>')],
 'ak-1555460375968': [('{{c1::Add broad antifungal therapy (<b>amphotericin B</b>)}}', 'Add broad {{c1::antifungal therapy}} (amphotericin B)')],
 'ak-1520966185068': [('{{c1::Candidiasis of the nipple (mammary candidiasis)}}', '{{c1::Candidiasis::infection}} of the nipple')],
 'ak-1475453243182': [('{{c1::<b>ammonia (NH<sub>3</sub>)</b>}}', '{{c1::<b>ammonia</b>}} (NH<sub>3</sub>)')],
 'ak-1510263398678': [('{{c1::<b>magnesium ammonium phosphate (struvite)</b>}}', '{{c1::<b>struvite</b>}} (magnesium ammonium phosphate)')],
 'ak-1789584211500': [('{{c1::<strong>Sim, gastrointestinal e genitourinária.</strong>}}', 'Sim, {{c1::<strong>gastrointestinal e genitourinária</strong>}}.')],
 'ak-1485804778061': [('{{c1::H. influenzae type b}}', '{{c1::H. influenzae}} type b')],
 'ak-1556238884073': [('{{c8::Cryptococcus — in India ink}}', '{{c8::<b>Cryptococcus</b>}} — in India ink')],
 'ak-1689172190533': [('<b>mouth pain</b> &amp; <b>sensitivity to acidic/spicy food</b>', 'mouth pain &amp; sensitivity to acidic/spicy food')],
 'ak-1487727763491': [('<b>absent in vitro T-cell proliferation</b>', 'absent in vitro T-cell proliferation'), ('<b><i>Candida</i> antigens</b>', '<i>Candida</i> antigens')],
}
FLAG_U = ['ak-1556238830946','ak-1500333824319','ak-1556238737112','ak-1556238845918','ak-1556238897815','ak-1557943830780','ak-1556238858660','ak-1500241142268','ak-1556238870116','ak-1556238807061','ak-1716931019649','ak-1716931103425','ak-1509744002911','ak-1481771651177','ak-1503682232653','ak-1500753112928','ak-1510263551918','ak-1510102080147','ak-1462061459691','ak-1556238791179','ak-1509655369769','ak-1487642773652','ak-1473638702772','ak-1485804778061','ak-1503186270564','ak-1402676332023','ak-1504658704338','ak-1556238884073','ak-1509743957410']
def sem_u(m):
    return '{{c%s::%s}}' % (m[1], re.sub(r'</?(?:u|i|em)>', '', m[2]))
out = {}
for e in plan['entries']:
    k = e['key']
    if k not in FIX and k not in FLAG_U: continue
    old = e['fields']['Text']
    new = CL.sub(sem_u, old)
    new = re.sub(r'\s+(\}\})', r'\1', new)
    for a, b in FIX.get(k, []):
        assert a in new, (k, a, new)
        new = new.replace(a, b)
    if new != old: out[k] = [(old, new)]
(H / 'plan/s4_reescrever.py').write_text('# -*- coding: utf-8 -*-\nR = ' + repr(out) + '\n')
print(len(out))
