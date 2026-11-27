import json
from pathlib import Path
from PIL import Image
from nebli.kenhub.renomear import _base_ref,renomear
P=Path(__file__).parent;d=json.loads((P/'propostas-referencia.json').read_text());pend={}
# Manual review: the fascia plate needs a better target-specific source.
for nid in ['1792601428899']:
 
 if nid in d:pend[nid]=d.pop(nid)
# Constrain the detector to the anatomical area inspected in the raw plate,
# and pick a pixel inside the actual highlighted target, rather than its edge.
regions={'1792591018561':(.10,.45,.40,.80),'1792601429547':(.2,.10,.8,.42),'1792603706943':(.15,.65,.85,.90),'1792603707350':(.20,.02,.46,.35),'1792603707355':(.15,.05,.43,.50)}
for nid,region in regions.items():
 f=d[nid]['antes'];path=_base_ref(f['ID (hidden)']);im=Image.open(path).convert('RGB');w,h=im.size
 pts=[(x,y)for y in range(int(region[1]*h),int(region[3]*h))for x in range(int(region[0]*w),int(region[2]*w))if (lambda c:c[1]>c[0]*1.3 and c[1]>c[2]*1.08 and c[1]>65)(im.getpixel((x,y)))]
 assert pts,nid
 mx=sum(x for x,y in pts)/len(pts);my=sum(y for x,y in pts)/len(pts);tip=min(pts,key=lambda p:(p[0]-mx)**2+(p[1]-my)**2)
 # Alternate label location so it remains in the image with a clear leader.
 tail=(w*.72,h*.20)if tip[1]>h*.5 else(w*.73,h*.65)
 fields,_=renomear(f,d[nid]['fields']['Nome PT'],P/'img',alvo={'ponta':tip,'cauda':tail});d[nid]['fields']=fields;d[nid]['alvo_conferido']={'regiao_normalizada':region,'ponta_px':tip};print(nid,tip)
(P/'propostas-referencia.json').write_text(json.dumps(d,ensure_ascii=False,indent=1));(P/'referencia-pendente-alvo.json').write_text(json.dumps(pend,ensure_ascii=False,indent=1))
c=json.loads((P/'propostas-comentarios.json').read_text())
n='1792756972610';s=c[n]['fields']['Text'];print(s);c[n]['fields']['Text']=s.replace('Ca²⁺-dependent secretion','NSP4 raises enterocyte Ca²⁺')
c['1792065031181']['fields']['Extra']='Ergosterol helps the fungal membrane maintain its organization and permeability; disrupting this barrier compromises the cell. The glucan wall resists osmotic stress, so weakening it also threatens cell integrity. Flucytosine acts differently: fungal cells convert it into metabolites that interfere with RNA and DNA synthesis.'
c['1793301692919']['fields']['Text']='Before <b>antigen-specific CTLs expand</b>, {{c1::NK cells}} provide innate killing of virus-infected cells.'
(P/'propostas-comentarios.json').write_text(json.dumps(c,ensure_ascii=False,indent=1))
