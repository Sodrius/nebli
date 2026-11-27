import json,re
from pathlib import Path
p=Path(__file__).parent
a=json.loads((p/'inventario.json').read_text())
pat=re.compile(r'cranian|cranial|olfat|olfact|optico|óptico|optic|oculomotor|troclear|trochlear|trig[eêé]m|abduc|vestibuloc|vest[ií]bulo.coc|hipogloss|hypogloss|glossof|glossoph|vago\b|vagus|facial|acess[oó]rio|accessory nerve|forame jugular|jugular foramen|forame (oval|redondo)|fissura orbital superior|corne|pupil|interpedunc|bulbopont|pré.oliv|post.oliv|retro.oliv|ponto.cerebel',re.I)
out=[]
for i,c in enumerate(a):
    deck=c['deck'].split('::')[-1]
    if c['flags']&7==1 or 'NEBLI::retirado' in c['tags'] or c['queue'] < -1: continue
    if 'Nervos cranianos' not in deck and not pat.search(c['front']): continue
    if 'medula espinal' in deck.lower() and not pat.search(c['front']): continue
    if c['queue']==-1 and c['answers']: continue
    phase = 'S' if c['queue']==-1 else ('N' if not c['answers'] else f"{c['answers']}x{c['last']}/{c['ivl']}")
    out.append(f"{i:4} {phase:9} {c['ord']+1} {'IO' if ' IO ' in c['model'] else '  '} {deck[:4]} {c['front'][:260]}")
(p/'candidatos.txt').write_text('\n'.join(out)+'\n')
