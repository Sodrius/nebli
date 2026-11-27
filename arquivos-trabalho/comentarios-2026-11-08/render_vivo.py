import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from nebli.decks import Anki
C=Path(__file__).parent.resolve();A=Anki();ap=json.loads((C/'aplicacao.json').read_text());notes=A('notesInfo',notes=ap['aplicados']);cs=A('cardsInfo',cards=[c for n in notes for c in n['cards']]);M=Path((C/'media-path.txt').read_text());O=C/'render-vivo';O.mkdir(exist_ok=True);res=[]
with sync_playwright()as p:
 b=p.chromium.launch();pages={key:b.new_page(viewport={'width':w,'height':1000})for key,w in [('pc',1280),('cel',390)]}
 for c in cs:
  for screen,page in pages.items():
   for side in ['question','answer']:
    path=O/f'{c["note"]}-{c["cardId"]}-{screen}-{side}.html';path.write_text('<html class="nightMode '+('mobile'if screen=='cel'else'')+'"><head><meta charset="utf-8"><base href="'+M.as_uri()+'/"><style>'+c['css']+'</style></head><body class="card card'+str(c['ord']+1)+' nightMode '+('mobile'if screen=='cel'else'')+'">'+c[side]+'</body></html>');page.goto(path.as_uri());page.wait_for_timeout(40)
    v=page.evaluate('''()=>({overflow:document.documentElement.scrollWidth>innerWidth+2,missing:[...document.images].filter(i=>i.getAttribute('src')&&getComputedStyle(i).display!=='none'&&(!i.complete||!i.naturalWidth)).map(i=>i.getAttribute('src')),tables:[...document.querySelectorAll('.nebli-review-table td,.nebli-review-table th')].map(e=>parseFloat(getComputedStyle(e).fontSize))})''');res.append({'nid':c['note'],'cid':c['cardId'],'screen':screen,'side':side,**v})
    if screen=='cel'and side=='answer'and c['ord']==0:page.screenshot(path=str(path.with_suffix('.png')),full_page=True)
 b.close()
bad=[r for r in res if r['overflow']or r['missing']or(r['tables']and min(r['tables'])<18)]
(C/'render-vivo-conferencia.json').write_text(json.dumps({'cards':len(cs),'faces':len(res),'falhas':bad,'resultados':res},ensure_ascii=False,indent=1));print(len(cs),'cards',len(res),'faces',len(bad),'falhas')
