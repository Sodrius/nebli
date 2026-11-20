import json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P.parents[1]))
from nebli.decks import Anki
A = Anki()
t = open('/private/tmp/claude-501/-Users-davisousa-NEBLI/75cbbc3f-9f15-4497-a58d-969b33a4ac9f/scratchpad/g1sec.txt').read()
secs = re.findall(r'^# (.+?) \(\d+ notas\)', t, re.M)
lines = {}
for l in t.splitlines():
    m = re.match(r'^(\d{13}) (.*)', l)
    if m and m.group(1) not in lines:
        lines[m.group(1)] = m.group(2)
ENTRA = {'1474059964300', '1474060027886', '1474060025715', '1471547618307', '1472161242542', '1472161253998'}
FORA = {
 'tratamento/conduta fora de aula de processo': ['1472161064901', '1472161140070', '1472161069279', '1474060032363', '1502413141027', '1530550150741', '1477011616347', '1477011672952', '1477011680427', '1539537920733', '1532777004548', '1477011732949', '1522070753851', '1494893075132', '1536437425019', '1477011883318', '1539515961665', '1477447313512', '1530550123155', '1489976379576', '1552867848905', '1474060018022'],
 'repete card do deck (perfil de laboratório/hemodinâmica, causas, tipos)': ['1474060002782', '1474060006401', '1474060010173', '1474060014668', '1518570929693', '1472161250447', '1580505173098', '1555234677354', '1555544702218', '1474426182572', '1480564250886', '1550333588033', '1557254707574', '1667253763586', '1557739493988', '1667266651321'],
 'fisiologia de outra aula (UC08/UC01), não dada nesta': ['1470839275182', '1470841609507', '1471276994963', '1471548034731', '1471548040375', '1471548053272', '1471548060543', '1471548066974', '1472147055139', '1472147029631', '1495288947600'],
 'clínica que a aula não deu': ['1474426331306', '1494892379716', '1577641901105', '1471899271006', '1497044277106', '1519853206841', '1524151287448', '1532774198560', '1552605404493', '1552867713876', '1552867782135', '1580783543931', '1530550011857', '1535240024969', '1536163199972', '1475713438166', '1482971425744', '1505929551481', '1516558174789', '1535227336390', '1547242129771', '1589047150162', '1589047918387', '1520443329636', '1530914807960', '1539182460216', '1550840966085', '1555372294275', '1475353367528'],
 'diverge da tabela da aula (obstrução de entrada sem PCP)': ['1472161052097'],
}
cop = {}
ids = list(lines)
for i in range(0, len(ids), 40):
    q = ' OR '.join(f'tag:NEBLI::source::nid-{n}' for n in ids[i:i + 40])
    for n in A('notesInfo', notes=A('findNotes', query=f'({q})')):
        for tg in n['tags']:
            if tg.startswith('NEBLI::source::nid-'):
                cop.setdefault(tg.split('nid-')[1], []).append(n['noteId'])
dec = {}
fmap = {n: m for m, ns in FORA.items() for n in ns}
for n, txt in lines.items():
    if n in cop:
        d = f'ja_no_nebli: {cop[n][:3]}'
    elif n in ENTRA:
        d = 'entra (novas-G1.json)'
    elif n in fmap:
        d = 'fora: ' + fmap[n]
    else:
        d = 'fora: sem item da aula (revisar)'
    dec[n] = {'texto': txt[:160], 'decisao': d}
dec['1472146997848'] = {'texto': 'Which phase of the cardiac cycle is preferentially shortened with increased heart rate? Diastole', 'decisao': 'entra (novas-G1.json): achado pela busca do limite da taquicardia, fora das seções'}
v = json.load(open(P / 'varredura-G1.json'))
v['anking_secoes'] = {'secoes': secs, 'decisoes': dec}
json.dump(v, open(P / 'varredura-G1.json', 'w'), ensure_ascii=False, indent=1)
import collections
print(len(secs), 'seções', collections.Counter(x['decisao'].split(':')[0] for x in dec.values()))
print([n for n, x in dec.items() if 'revisar' in x['decisao']])
