"""Prévia offline com CSS dos cards do snapshot, sem abrir Anki ou janela visível."""
import json,re,html
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageOps,ImageDraw
R=Path(__file__).resolve().parent
MEDIA=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
changes={c['nid']:c for c in json.loads((R/'correcoes-finais-candidatas.json').read_text())}
cards=json.loads((R/'cards-previstos.json').read_text())
out=R/'render';out.mkdir(exist_ok=True);rows=[]
def sources(s):
 def f(m):
  name=html.unescape(m[1]);p=(R/'media'/name) if (R/'media'/name).exists() else MEDIA/name
  return 'src="'+html.escape(p.as_uri(),quote=True)+'"'
 return re.sub(r'src="([^"]+)"',f,s)
def clozes(text,ord_,back):
 def f(m):
  answer=m[2];hint=m[3] or '…'
  if int(m[1])==ord_+1:return '<span class="cloze">'+(answer if back else '['+hint+']')+'</span>'
  return answer
 return re.sub(r'\{\{c(\d+)::(.*?)(?:::(.*?))?\}\}',f,text,flags=re.S)
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,args=['--allow-file-access-from-files'])
 for label,width,height in [('pc',1280,800),('cel',390,844)]:
  page=browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
  for c in cards:
   change={'after':{}};fields={k:v['value'] for k,v in c['fields'].items()};fields.update(change['after'])
   for side,back in [('frente',False),('verso',True)]:
    text=clozes(fields.get('Text',fields.get('Front','')),c['ord'],back)
    extra=fields.get('Extra','') if back else ''
    content='<div id="text">'+text+'</div>'+('<hr id="answer"><div id="extra">'+extra+'</div>' if back else '')
    path=out/f'{c["cardId"]}-{label}-{side}.html'
    path.write_text('<!doctype html><html><head><meta charset="utf-8"><style>'+c['css']+'</style></head><body class="card"><div id="content">'+sources(content)+'</div></body></html>')
    page.goto(path.as_uri());page.wait_for_timeout(80)
    page.evaluate('''async()=>{await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))}''')
    stats=page.evaluate('''()=>({overflow:document.documentElement.scrollWidth>innerWidth+2,images:[...document.images].map(i=>({src:i.getAttribute('src'),ok:i.complete&&i.naturalWidth>0,w:i.getBoundingClientRect().width,h:i.getBoundingClientRect().height})),height:document.body.scrollHeight})''')
    png=path.with_suffix('.png');page.screenshot(path=str(png),full_page=True,animations='disabled',timeout=60000)
    rows.append({'cid':c['cardId'],'nid':c['note'],'tela':label,'lado':side,'arquivo':str(png.relative_to(R)),**stats})
  page.close()
 browser.close()
(R/'render-relatorio.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
# Contact sheets are evidence to inspect; rendering alone is not semantic review.
backs=[r for r in rows if r['lado']=='verso']
for start in range(0,len(backs),8):
 batch=backs[start:start+8];sheet=Image.new('RGB',(1600,1600),'#dddddd');draw=ImageDraw.Draw(sheet)
 for i,row in enumerate(batch):
  im=Image.open(R/row['arquivo']).convert('RGB');im.thumbnail((390,740));x=(i%4)*400;y=(i//4)*800
  sheet.paste(im,(x,y+35));draw.text((x+5,y+8),str(row['nid'])+' '+row['tela'],fill='black')
 sheet.save(out/f'folha-{start//8+1:02d}.jpg')
print(json.dumps({'cards':len(cards),'faces':len(rows),'overflow':sum(r['overflow'] for r in rows),'imagens_quebradas':sum(not i['ok'] for r in rows for i in r['images'])}))
