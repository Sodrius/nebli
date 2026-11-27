import sys,json,re,collections,hashlib,textwrap
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from PIL import Image,ImageDraw,ImageFont
from nebli.kenhub import mascara
from nebli.nomes_anatomicos import nome_minimo,MEDULA
from nebli.rotulos import canonical
from contexto_io import contexto
P=Path(__file__).parent; M=Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip();M=Path(M)
NS=json.loads((P/'inventario-notas.json').read_text());C=json.loads((P/'inventario-cards.json').read_text());by={n['noteId']:n for n in NS}; proposals={}; media=P/'img';media.mkdir(exist_ok=True)
def img(v):
 m=re.search(r'<img[^>]+src="([^"]+)"',v);return m[1] if m else None
ALVOS={1792697130528:((535,412),(740,510)),1792696997757:((265,720),(85,510)),1792343126425:((869,429),(900,650)),1792343127575:((810,420),(970,620)),1792343129448:((824,445),(930,640)),1792328843587:((180,540),(120,710))}
for n in NS:
 f={k:v['value']for k,v in n['fields'].items()};name=f.get('Nome PT','');short=nome_minimo(name);prompt,label=contexto(short)
 if name==short and n['noteId'] not in ALVOS and not prompt and short.casefold() not in MEDULA:continue
 fields={'Nome PT':short}
 if prompt:fields['Pergunta']=prompt
 if n['modelName']=='NEBLI Kenhub IO v1':
  path=M/img(f['Imagem']);mask=mascara.regiao(str(path));kwargs={}
  if n['noteId'] in ALVOS:
   tip,tail=ALVOS[n['noteId']];kwargs=dict(ponta=tip,cauda=tail)
  q,r,meta=mascara.overlays(Image.open(path).size,mask,label,cobrir=False,**kwargs)
  token=hashlib.sha256((str(n['noteId'])+short+label+str(kwargs)).encode()).hexdigest()[:12]
  for suffix,data in [('Q',q),('R',r)]: (media/f'nebli-nome-{token}-{suffix}.png').write_bytes(data)
  fields.update(MascaraP=f'<img src="nebli-nome-{token}-Q.png">',MascaraR=f'<img src="nebli-nome-{token}-R.png">')
 else:continue # Reference figures are flattened; require a separate rerender.
 proposals[str(n['noteId'])]={'antes':f,'fields':fields,'motivo':'Nome mínimo inequívoco; qualificador regional redundante retirado; novo rótulo e seta gerados.'}
(P/'propostas-io.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=1))
# Review all UC07 IOs, with the exact current or proposed overlay.
rows=[]
for c in C:
 if not canonical(c['deckName']).startswith('NEBLI::UC07::'):continue
 n=by[c['note']]
 if n['modelName']!='NEBLI Kenhub IO v1':continue
 f={k:v['value']for k,v in n['fields'].items()};f.update(proposals.get(str(n['noteId']),{}).get('fields',{}));rows.append((c,n,f))
rows.sort(key=lambda x:(canonical(x[0]['deckName']),x[0]['cardId']))
O=P/'revisao-io';O.mkdir(exist_ok=True);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',18)
for start in range(0,len(rows),12):
 sheet=Image.new('RGB',(1800,1920),'white');d=ImageDraw.Draw(sheet)
 for j,(c,n,f)in enumerate(rows[start:start+12]):
  x=j%3*600;y=j//3*480; path=M/img(f['Imagem']);im=Image.open(path).convert('RGBA');overlay=img(f['MascaraR']);op=media/overlay if overlay else None
  if op and not op.exists():op=M/overlay
  if op:
   ov=Image.open(op).convert('RGBA');im=im.resize(ov.size);im.alpha_composite(ov)
  im.thumbnail((580,385));sheet.paste(im.convert('RGB'),(x+(600-im.width)//2,y+75));label=f"{start+j+1}. {n['noteId']} | reps {c['reps']}\n"+'\n'.join(textwrap.wrap(f['Nome PT'],48));d.text((x+8,y+5),label,font=font,fill='black')
 sheet.save(O/f'folha-{start//12+1:02}.jpg',quality=90)
(P/'revisao-io-indice.json').write_text(json.dumps([{'nid':n['noteId'],'cid':c['cardId'],'nome':f['Nome PT'],'deck':canonical(c['deckName'])}for c,n,f in rows],ensure_ascii=False,indent=1))
print('nomes preparados',len(proposals),'IOs UC07',len(rows),'folhas',(len(rows)+11)//12)
