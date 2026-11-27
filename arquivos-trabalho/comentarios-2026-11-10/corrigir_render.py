import json,re,sys,io,hashlib
from pathlib import Path
from PIL import Image
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.kenhub import mascara
from nebli.nomes_anatomicos import nome_minimo
P=Path(__file__).parent;D=json.loads((P/'propostas.json').read_text());ns=json.loads((P/'notas.json').read_text());N={n['noteId']:n for n in ns};M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip());changed=[]
# Tables that inherited a 6.63px mobile style.
for nid in [1792659599853,1791054017598]:
 d=D[str(nid)];s=d['fields'].get('Extra',d['antes'].get('Extra',''));s=re.sub(r'<(td|th)\b[^>]*>',lambda m:'<'+m[1]+' style="font-size:18px!important;padding:6px 4px;text-align:left;overflow-wrap:anywhere">',s);s=re.sub(r'<table\b[^>]*>','<table style="width:100%;table-layout:fixed;border-collapse:collapse">',s);d['fields']['Extra']=s;d['motivo']+=' Tabela tinha fonte computada6.63px no celular; agora18px!important em cada célula.';changed.append(nid)
# No invented filename: use the existing lateral-horn IO raw source.
f=N[1792697130528]['fields'];name=re.search('src="([^"]+)"',f['Imagem']['value'])[1];assert(M/name).exists();D['1792697130730']['fields']['Extra']=D['1792697130730']['fields']['Extra'].replace('kh-lateral-horn-of-spinal-cord.jpg',name);changed.append(1792697130730)
# Remote image is a pre-existing field. Remove only this inaccessible duplicate
# from the adaptation; keep local neurological overview.
nid=1792241263198;d=D[str(nid)];d['fields']['Extra']=re.sub(r'<img\b[^>]*src="https:[^"]+"[^>]*>','',d['fields']['Extra']);d['motivo']+=' Retirada imagem remota redundante indisponível; figura local preservada.';changed.append(nid)
# Arachnoid line guide: the endpoint is on the reflected sheet, not on the root
# that the dashed leader crosses. Measured on Machado48 at1.5x.
im=Image.open(P/'img/nebli-1011-aracnoide-machado.png');scale=2.4/1.5
q,b,meta=mascara.overlays(im.size,np.zeros((im.height,im.width),dtype=bool),'Aracnoide',ponta=((316-210)*scale,(445-70)*scale),cauda=(330*scale,530*scale),cobrir=False)
for side,data in [('Q',q),('R',b)]:(P/'img'/f'nebli-1011-aracnoide-{side}.png').write_bytes(data)
changed.append(1792328884293)
# The liver note has large purple Extra in its model; scope neutral type locally.
d=D['1792713394868'];d['fields']['Extra']='<div style="font-size:18px!important;line-height:1.4;font-style:normal;color:#ddd">'+d['fields']['Extra']+'</div>';changed.append(1792713394868)
# Reference corpus: same names must change on both flattened faces.
ref=json.loads((P/'referencias-atuais.json').read_text());css=json.loads((P/'css.json').read_text());css['NEBLI Kenhub Referência v1']=json.loads((P/'css-ref.json').read_text())['css'];(P/'css.json').write_text(json.dumps(css,ensure_ascii=False))
ROOT=Path('/Users/davisousa/NEBLI-privado/kenhub');sources=list(ROOT.rglob('img/*'));byname={}
for path in sources:byname.setdefault(path.stem,[]).append(path)
log=[]
for n in ref:
 nid=n['noteId'];f={k:v['value']for k,v in n['fields'].items()};short=nome_minimo(f['Nome PT']);parts=f['ID (hidden)'].split(':');slug=parts[-2];unit=parts[1];cands=byname.get(slug,[]);src=next((p for p in cands if unit in str(p)),None)or next(iter(cands),None)
 if src is None:
  log.append({'nid':nid,'pendente':'fonte bruta não localizada','slug':slug});continue
 im=Image.open(src).convert('RGBA');mask=mascara.regiao(str(src));q,b,meta=mascara.overlays(im.size,mask,short,cobrir=False,tema='ciano');token=hashlib.sha256((str(nid)+short).encode()).hexdigest()[:12];fs={'Nome PT':short}
 for side,data,key in [('front',q,'Imagem Frente'),('back',b,'Imagem Verso')]:
  ov=Image.open(io.BytesIO(data)).convert('RGBA');base=im.resize(ov.size);base.alpha_composite(ov);name=f'nebli-1011-ref-{token}-{side}.jpg';base.convert('RGB').save(P/'img'/name,quality=94);fs[key]=f'<img src="{name}">'
 D[str(nid)]={'antes':f,'antes_tags':n['tags'],'fields':fs,'motivo':'Mesmo nome redundante também na Referência: campo e rótulos achatados regenerados da fonte bruta Kenhub.','familia':'anatomia-io','exemplar':1792697132916};ns.append(n);N[nid]=n;changed.append(nid);log.append({'nid':nid,'fonte':str(src),'nome':short,'meta':meta})
(P/'referencias-fontes.json').write_text(json.dumps(log,ensure_ascii=False,indent=1));(P/'notas.json').write_text(json.dumps(ns,ensure_ascii=False,indent=1));(P/'propostas.json').write_text(json.dumps(D,ensure_ascii=False,indent=1));(P/'render-delta-ids.json').write_text(json.dumps(sorted(set(changed+[1792753611767]))));print('corrigidos',len(changed),'refs',len(ref),'pendentes',[x for x in log if 'pendente'in x])
