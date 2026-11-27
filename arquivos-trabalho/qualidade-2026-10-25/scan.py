import json,re,html
from pathlib import Path
R=Path(__file__).resolve().parent
notes=json.loads((R/'snapshot/notes.json').read_text())
cards=json.loads((R/'snapshot/cards.json').read_text()); by_n={}
for c in cards: by_n.setdefault(c['note'],[]).append(c)
def plain(s): return html.unescape(re.sub('<[^>]*>',' ',s)).strip()
cz=re.compile(r'\{\{c(\d+)::(.*?)(?:::(.*?))?\}\}',re.S)
findings=[]
for n in notes:
 f={k:v['value'] for k,v in n['fields'].items()};text=f.get('Text','');author='NEBLI::origem::Autoral' in n['tags'];retired=any(t.startswith('NEBLI::retirado::') for t in n['tags']);family=[]
 if author and not retired:
  for m in cz.finditer(text):
   answer=plain(m[2]).lower();visible=plain(cz.sub(lambda x:' ' if x[1]==m[1] else x[2],text)).lower()
   if len(answer)>3 and re.search(r'(?<!\w)'+re.escape(answer)+r'(?!\w)',visible): family.append('resposta_visivel')
   if len(answer.split())>5:family.append('cloze_longo')
   if m[3] and re.search(r'\bor\b|/|\bou\b',m[3]):family.append('dica_alternativas')
 for name,value in f.items():
  if name not in ('Text','Extra','Front','Back','Remarks'):continue
  for img in re.findall(r'<img\b[^>]*>',value):
   width=re.search(r'\bwidth\s*=\s*["\']?(\d+)',img)
   if width and int(width[1])<=620:family.append('imagem_largura_fixa_ate620')
 if family:findings.append({'nid':n['noteId'],'familias':sorted(set(family)),'autoral':author,'retirado':retired,'preservar_edicao_explicita':bool(re.search('melhorei|ajustei|arrumei',f.get('NEBLI_Comentario',''),re.I)),'front':text,'extra':f.get('Extra',''),'decks':sorted(set(c['deckName'] for c in by_n.get(n['noteId'],[])))})
(R/'familias.json').write_text(json.dumps(findings,ensure_ascii=False,indent=2))
from collections import Counter
print(Counter(f for x in findings for f in x['familias']))
