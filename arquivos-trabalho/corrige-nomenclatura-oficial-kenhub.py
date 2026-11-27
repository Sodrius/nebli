"""Alinha fallbacks escritos ao nome oficial coletado nos itens dos lotes 005–009.

Atualiza somente artefatos locais. A escrita viva é feita pelo script de migração
em uma única janela posterior.
"""
import json,re
from pathlib import Path
ROOT=Path.home()/"NEBLI-privado/kenhub/referencia-externa"
updates={}
for b in range(5,10):
 cat_path=ROOT/f"lote-{b:03d}/catalogo-50.json"; rep_path=ROOT/f"lote-{b:03d}/build-ciano/relatorio.json"
 cat=json.loads(cat_path.read_text());rep=json.loads(rep_path.read_text()); units={u['slug']:u for u in cat['units']}
 official={}
 for u in cat['units']:
  data=json.loads((Path(u['source_dir'])/'itens.json').read_text())
  official[u['slug']]={x['slug']:x.get('nome_pt') or x.get('nome_en') for x in data['itens']}
 for card in rep.get('written',[]):
  answer=official[card['unit']][card['structure']]
  new,n=re.subn(r'\{\{c1::.*?\}\}',f'{{{{c1::{answer}}}}}',card['text'],count=1)
  if n!=1:raise SystemExit(f"cloze inválido: {card['stable_id']}")
  if new!=card['text']:
   card['text']=new;updates[card['stable_id']]={'Text':new,'Extra':card.get('extra','')}
   for spec in units[card['unit']].get('written_cards',[]):
    if spec['structure']==card['structure']:spec['text']=new
 cat_path.write_text(json.dumps(cat,ensure_ascii=False,indent=2)+'\n');rep_path.write_text(json.dumps(rep,ensure_ascii=False,indent=2)+'\n')
out=ROOT/'nomenclatura-oficial-updates.json';out.write_text(json.dumps(updates,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updates':len(updates),'out':str(out)}))
