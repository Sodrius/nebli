import json,sys,hashlib,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from PIL import Image
from nebli.kenhub import mascara
P=Path(__file__).parent;M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip());props=json.loads((P/'propostas-io.json').read_text());ns={n['noteId']:n for n in json.loads((P/'inventario-notas.json').read_text())};ns.update({n['noteId']:n for n in json.loads((P/'comentarios-notas-atual.json').read_text())})
# Machado, 3 ed., fig15.3, p157: núcleo é medial ao trato espinal e dorsal à oliva.
nid=1792338715108;f={k:v['value']for k,v in ns[nid]['fields'].items()};name='nebli-machado-nucleo-espinal-trigemeo.png';path=P/'img'/name;import numpy as np
im=Image.open(path);mask=np.zeros((im.height,im.width),dtype=bool);mask[170:190,505:525]=True
q,r,meta=mascara.overlays(im.size,mask,'Trigêmeo',ponta=(515,180),cauda=(600,310),cobrir=False)
for s,data in [('Q',q),('R',r)]:(P/'img'/f'nebli-machado-trigemeo-{s}.png').write_bytes(data)
props[str(nid)]={'antes':f,'fields':{'Nome PT':'Núcleo do trato espinal do trigêmeo','Pergunta':'Núcleo do trato espinal do nervo …','Imagem':f'<img src="{name}">','MascaraP':'<img src="nebli-machado-trigemeo-Q.png">','MascaraR':'<img src="nebli-machado-trigemeo-R.png">','Fonte':'Machado, Neuroanatomia Funcional, 3ª ed., fig. 15.3, p.157. Figura Kenhub anterior com seta na vesícula rejeitada.','Extra':'The spinal trigeminal nucleus lies medial to the descending spinal trigeminal tract. It receives pain and temperature information from the face; the adjacent tract carries fibers down toward the levels where they synapse.'},'motivo':'Substituição pela figura do manual: núcleo medial ao trato, seta conferida pela linha-guia da figura15.3; resposta curta situada, sem confundir núcleo e trato.','meta':meta}
# Atlas RM, line-guide Tectum at (357,455) in the 1000px overview.
# Preserve the original masking of the printed labels; move the pointer only.
nid=1792258835869;f={k:v['value']for k,v in ns[nid]['fields'].items()};img=re.search('src="([^"]+)"',f['Imagem'])[1];im=Image.open(M/img);sx=im.width/1000;sy=im.height/1000
# Printed image is not square: coordinates measured on actual scaled 1000px grid.
scale=im.width/1000;tip=(357*scale,455*scale);tail=(650*scale,350*scale)
mask=np.zeros((im.height,im.width),dtype=bool)
# Retain the label-covering area from the original alpha overlay (all non-arrow
# content would need separation); instead use a clean crop without printed labels.
base=im.crop((0,int(165*scale),int(600*scale),int(745*scale)));out='nebli-rm-teto-sem-legendas.png';base.save(P/'img'/out)
# Left labels have guide lines entering the crop; no label naming the target remains.
btip=(357*scale,(455-165)*scale);btail=(540*scale,120*scale);bm=np.zeros((base.height,base.width),dtype=bool)
q,r,meta=mascara.overlays(base.size,bm,'Teto do mesencéfalo',ponta=btip,cauda=btail,cobrir=False)
for s,data in [('Q',q),('R',r)]:(P/'img'/f'nebli-rm-teto-{s}.png').write_bytes(data)
props[str(nid)]={'antes':f,'fields':{'Imagem':f'<img src="{out}">','MascaraP':'<img src="nebli-rm-teto-Q.png">','MascaraR':'<img src="nebli-rm-teto-R.png">'},'motivo':'Seta reposicionada pela linha-guia Tectum do atlas, dorsal ao aqueduto; recorte remove legenda nominal.' ,'meta':meta}
(P/'propostas-io.json').write_text(json.dumps(props,ensure_ascii=False,indent=1));print('IOs preparados',len(props))
# Exact staged composites for the two atlas repairs.
for nid in [1792338715108,1792258835869]:
 p=props[str(nid)];f=p['antes']|p['fields'];get=lambda k:re.search('src="([^"]+)"',f[k])[1];base=Image.open(P/'img'/get('Imagem')).convert('RGBA');ov=Image.open(P/'img'/get('MascaraR')).convert('RGBA');base=base.resize(ov.size);base.alpha_composite(ov);base.convert('RGB').save(P/f'conferencia-{nid}.jpg')
