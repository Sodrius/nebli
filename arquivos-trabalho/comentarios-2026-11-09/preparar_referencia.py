import json,re,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from nebli.kenhub.renomear import renomear,_base_ref
P=Path(__file__).parent;N={n['noteId']:n for n in json.loads((P/'inventario-notas.json').read_text())};rows=json.loads((P/'referencias-nomes-pendentes.json').read_text());manual=json.loads(Path('nebli/kenhub/alvos_manuais.json').read_text());D={};errors=[]
rows +=[(nid,N[nid]['fields']['Nome PT']['value'],name,{k:v['value']for k,v in N[nid]['fields'].items()})for nid,name in [(1792571969312,'Fáscia de Camper'),(1792571969322,'Fáscia de Scarpa')]]
for nid,before,name,f in rows:
 try:
  slug=f['ID (hidden)'].split(':')[2];kwargs={}
  if slug in manual:
   path=_base_ref(f['ID (hidden)']);im=Image.open(path);x=im.width/1000;y=im.height/1000;kwargs={'alvo':{'ponta':[manual[slug]['ponta'][0]*x,manual[slug]['ponta'][1]*y],'cauda':[manual[slug]['cauda'][0]*x,manual[slug]['cauda'][1]*y]}}
  fields,media=renomear(f,name,P/'img',**kwargs);D[str(nid)]={'antes':f,'fields':fields,'motivo':'Nome mínimo inequívoco; rótulo regenerado. Camper é camada adiposa superficial; Scarpa é membranosa profunda. Corrigir inversão sem alterar as estruturas.'if 'Camper'in name or 'Scarpa'in name else'Nome mínimo conforme manual; figura ciano e nome foram regenerados juntos.'}
 except Exception as e:errors.append({'nid':nid,'erro':str(e)})
(P/'propostas-referencia.json').write_text(json.dumps(D,ensure_ascii=False,indent=1));(P/'referencia-erros.json').write_text(json.dumps(errors,ensure_ascii=False,indent=1));print('preparados',len(D),'erros',errors)
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',22)
for start in range(0,len(D),6):
 out=Image.new('RGB',(1800,1300),'white');draw=ImageDraw.Draw(out)
 for j,(nid,p)in enumerate(list(D.items())[start:start+6]):
  name=re.search('src="([^"]+)"',p['fields']['Imagem Verso'])[1];im=Image.open(P/'img'/name);im.thumbnail((590,590));x=j%3*600;y=j//3*650;out.paste(im,(x,y+45));draw.text((x+5,y+5),nid+' '+p['fields']['Nome PT'][:31],font=font,fill='black')
 out.save(P/f'referencia-folha-{start//6+1}.jpg',quality=92)
