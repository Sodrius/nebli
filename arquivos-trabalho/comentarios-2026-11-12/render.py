import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
"""Prévia sem escrita: CSS vivo, campos propostos, todas as lacunas em PC/celular."""
import json,re,html,sys
from pathlib import Path
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
from nebli.decks import Anki
C=Path(__file__).parent.resolve();P=json.loads((C/'propostas.json').read_text());N={n['noteId']:n for n in json.loads((C/'notas-nebli.json').read_text())+json.loads((C/'notas-pendentes.json').read_text())};M=Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip();M=Path(M);O=C/'render-previo';O.mkdir(exist_ok=True)
for j,item in enumerate(json.loads((C/'novas-notas.json').read_text())):
 nid=-j-1;parent=N[item['parent_nid']];fields={k:v['value']for k,v in parent['fields'].items()};fields.update({'Text':item['text'],'Extra':item['extra']+'<br><br>'+''.join('<img src="'+fn+'">'for fn in item.get('images',[]))})
 P[str(nid)]={'fields':fields};N[nid]={'noteId':nid,'modelName':parent['modelName'],'fields':{k:{'value':v,'order':i}for i,(k,v)in enumerate(fields.items())}}
styles=json.loads((C/'css.json').read_text());(C/'modelos-css.json').write_text(json.dumps(styles,ensure_ascii=False,indent=1));results=[];shots=[]
if len(sys.argv)>1:
 selected=(set(map(str,json.loads((C/'render-delta-ids.json').read_text())))|{str(-j-1)for j in range(5)}) if '--delta' in sys.argv else set(sys.argv[1:]);P={n:p for n,p in P.items()if n in selected};previous=json.loads((C/'render-conferencia.json').read_text());results=[r for r in previous['resultados']if str(r['nid'])not in selected];O=C/'render-delta';O.mkdir(exist_ok=True)
with sync_playwright()as pw:
 b=pw.chromium.launch();pages={k:b.new_page(viewport={'width':w,'height':1000})for k,w in [('pc',1280),('cel',390)]}
 for ni,(nid,p)in enumerate(P.items()):
  n=N[int(nid)];f={k:v['value']for k,v in n['fields'].items()};f.update(p['fields']);t=f.get('Text','');indices=sorted(set(re.findall(r'\{\{c(\d+)::',t)),key=int)or['0']
  for idx in indices:
   for side in ['front','back']:
    def cl(m):
     chunks=m[2].split('::');answer=chunks[0];hint='::'.join(chunks[1:]);return '<span class="cloze">'+(answer if side=='back'else '['+(hint or '...')+']')+'</span>'if m[1]==idx else answer
    if 'Imagem Frente' in f:body='<div class="ref-wrap">'+f.get('Imagem Frente'if side=='front'else'Imagem Verso','')+'</div>'
    elif t:body='<div id="text">'+re.sub(r'\{\{c(\d+)::(.*?)\}\}',cl,t,flags=re.S)+'</div>'
    else:body=('<div id="kh-topo">'+f.get('Pergunta','')+'</div>' if f.get('Pergunta') else '')+'<div id="kh-wrap"><div id="kh-img">'+f.get('Imagem','')+'</div><div class="kh-over">'+f.get('MascaraP'if side=='front'else'MascaraR','')+'</div></div>'
    if side=='back':body+='<hr><div id="extra">'+f.get('Extra','')+'</div>'
    def media(m):
     name=html.unescape(m[1]);p=C/'img'/name
     if not p.exists():p=M/name
     return 'src="'+p.as_uri()+'"'
    body=re.sub('src="([^"]+)"',media,body)
    for screen,page in pages.items():
     path=O/f'{nid}-c{idx}-{screen}-{side}.html';css=styles[n['modelName']];path.write_text('<html class="nightMode '+('mobile'if screen=='cel'else'')+'"><head><meta charset="utf-8"><base href="'+M.as_uri()+'/"><style>'+css+'</style></head><body class="card nightMode '+('mobile'if screen=='cel'else'')+'">'+body+'</body></html>');page.goto(path.as_uri());page.wait_for_timeout(15)
     state=page.evaluate('''()=>({overflow:document.documentElement.scrollWidth>innerWidth+2,missing:[...document.images].filter(i=>i.getAttribute('src')&&(!i.complete||!i.naturalWidth)).map(i=>i.src),tables:[...document.querySelectorAll('td,th')].filter(e=>e.getBoundingClientRect().width>0).map(e=>parseFloat(getComputedStyle(e).fontSize)),images:[...document.images].map(i=>({width:i.getBoundingClientRect().width,height:i.getBoundingClientRect().height,naturalWidth:i.naturalWidth,naturalHeight:i.naturalHeight,available:i.parentElement.clientWidth,src:i.src}))})''');results.append({'nid':int(nid),'indice':idx,'side':side,'screen':screen,**state})
     if screen=='cel'and side=='back'and idx==indices[0]:dest=path.with_suffix('.png');page.screenshot(path=str(dest),full_page=True);shots.append((nid,dest))
  if ni%25==0:print(ni+1,'/',len(P),flush=True)
 b.close()
for start in range(0,len(shots),6):
 im=Image.new('RGB',(1800,2100),'#ddd');dr=ImageDraw.Draw(im)
 for j,(nid,path)in enumerate(shots[start:start+6]):
  pic=Image.open(path).convert('RGB');pic.thumbnail((590,1000));x=j%3*600;y=j//3*1050;im.paste(pic,(x,y+25));dr.text((x,y),nid,fill='black')
 im.save(O/f'folha-{start//6+1:02}.jpg')
bad=[r for r in results if r['overflow']or r['missing']or(r['tables']and min(r['tables'])<16)]
(C/'render-conferencia.json').write_text(json.dumps({'faces':len(results),'falhas':bad,'resultados':results},ensure_ascii=False,indent=1));print(len(results),'faces',len(bad),'falhas',flush=True)
