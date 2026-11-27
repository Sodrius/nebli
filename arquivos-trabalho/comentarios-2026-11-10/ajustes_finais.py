import json,re
from pathlib import Path
from PIL import Image
P=Path(__file__).parent;D=json.loads((P/'propostas.json').read_text());N={n['noteId']:n for n in json.loads((P/'notas.json').read_text())};M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip())
def put(n,fs,why,fam='verso-causal'):
 d=D.setdefault(str(n),{'antes':{k:v['value']for k,v in N[n]['fields'].items()},'antes_tags':N[n]['tags'],'fields':{},'motivo':'','familia':fam,'exemplar':1792787231967});d['fields'].update(fs);d['motivo']+=' '+why
# Five actual image identifications, not another list to memorize.
Image.open(M/'an11-impressoes.png').crop((615,390,1010,660)).save(P/'img/nebli-1011-figado-impressoes-base.png')
# Leader endpoints correspond to the colored regions in the source Sobotta diagram.
svg='<svg xmlns="http://www.w3.org/2000/svg" width="790" height="540" viewBox="0 0 790 540"><defs><marker id="a" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6z" fill="#b21f2d"/></marker></defs>'+''.join(f'<path d="M{x} {y} L{tx} {ty}" stroke="#b21f2d" stroke-width="3" fill="none" marker-end="url(#a)"/>'for x,y,tx,ty in [(100,480,170,235),(315,480,485,325),(590,480,665,435),(730,200,635,275),(720,40,590,155)])+'</svg>'
(P/'img/nebli-1011-figado-setas.svg').write_text(svg)
text='<div class="nebli-figado-io" style="position:relative;width:100%;max-width:790px;aspect-ratio:790/540;margin:12px auto"><img src="nebli-1011-figado-impressoes-base.png" style="position:absolute;inset:0;width:100%;height:100%;max-height:none"><img src="nebli-1011-figado-setas.svg" style="position:absolute;inset:0;width:100%;height:100%;max-height:none">'
for idx,answer,left,top in [(1,'Gástrica',0,89),(2,'Duodenal',27,89),(3,'Cólica',67,89),(4,'Renal',79,33),(5,'Suprarrenal',66,0)]:
 text+=f'<div style="position:absolute;left:{left}%;top:{top}%;background:#fff;color:#111;border:1px solid #777;border-radius:3px;padding:2px 4px;font-size:18px!important;line-height:1.15">'+ '{{c'+str(idx)+'::'+answer+'}}'+'</div>'
text+='</div>'
put(1792713394868,{'Text':text,'Extra':'The visceral surface molds to neighboring organs: stomach, duodenum, right colic flexure, right kidney and right suprarenal gland. The arrows distinguish each contact area. One impression is hidden per card.'},'Cinco IOs sobre figura do Sobotta da aula: uma impressão por índice, preservando nota e dois IDs anteriores; três irmãos novos.','anatomia-io')
# Explanation and correction of nearby factual failures identified during the review.
updates={
1792696996431:('Na <b>abertura do quarto ventrículo</b>, os tubérculos grácil e cuneiforme ficam {{c1::lateralmente}} ao sulco mediano posterior.','The gracile and cuneate nuclei receive dorsal-column fibers. Their second-order axons cross as internal arcuate fibers to form the medial lemniscus; the dorsal-column fibers do not simply become the inferior cerebellar peduncle.'),
1792696997205:('No <b>assoalho do quarto ventrículo</b>, o trígono do hipoglosso recobre o núcleo do nervo {{c1::XII}}.','Surface landmarks reflect underlying gray matter. The hypoglossal trigone overlies the hypoglossal nucleus, while the vagal trigone overlies the dorsal motor nucleus of the vagus; not every cranial-nerve nucleus lies directly beneath the ventricular floor.'),
1792697321676:('Os nervos <b>I e II</b> ligam-se ao {{c1::prosencéfalo}}, enquanto a maioria dos demais se liga ao tronco encefálico.','Olfactory structures relate to the telencephalon and the optic pathway to the diencephalon. The spinal root of the accessory nerve is an important exception to the claim that all other cranial nerves emerge from the brainstem.'),
1792697324829:('O <b>trigêmeo</b> emerge da face lateral da {{c1::ponte}}, próximo ao pedúnculo cerebelar médio.','Its large sensory root and smaller motor root attach to the lateral pons. This differs from VI, VII and VIII at the pontomedullary junction.'),
1792697328203:('O <b>vago (X)</b> fornece inervação parassimpática às vísceras torácicas e a grande parte das vísceras {{c1::abdominais}}.','Vagal parasympathetic supply extends through foregut and midgut derivatives. Hindgut parasympathetic supply instead comes from pelvic splanchnic nerves; the vagus also supplies pharyngeal/laryngeal motor and visceral sensory fibers.'),
1792697440304:('No <b>cerebelo</b>, fissuras delimitam {{c1::lóbulos}}, subdivididos em folhas por sulcos menores.','Lobules are anatomical subdivisions. Functional territories do not correspond one-to-one with every lobular boundary, but it is incorrect to say that lobules have no meaningful functional organization.'),
1792697444204:('Além do controle motor, circuitos <b>cerebelares</b> participam de funções {{c1::cognitivas}} e afetivas.','Connections with association cortices support roles in executive function, language and affect. These are circuit-level relationships, not a claim that a particular surface fold alone stores a numerical skill.'),
1794225824498:('A <b>punção lombar</b> costuma usar os espaços {{c1::L3–L4}} ou {{c1::L4–L5}}.','These interspaces lie below the usual adult conus level at L1–L2. CSF is collected from the lumbar subarachnoid cistern; level selection reduces cord-injury risk, while roots and vessels still require appropriate technique.'),
1792697127781:('A <b>punção lombar</b> é feita abaixo do cone medular, geralmente em {{c1::L3–L4}} ou {{c1::L4–L5}}.','The lumbar cistern contains CSF and mobile cauda-equina roots below the usual adult conus at L1–L2. This reduces the risk of cord injury; it does not mean that the needle cannot injure any neural tissue.'),
1792697135096:('No <b>reflexo de retirada</b>, circuitos da {{c1::medula}} podem ativar músculos antes da percepção consciente da dor.','Sensory afferents recruit spinal interneurons and motor neurons while other signals ascend to the brain. The early withdrawal response does not require a prior conscious cortical decision.'),
1792697328407:('Na <b>bainha carótica</b>, o nervo {{c1::vago}} fica posteriormente, entre a artéria carótida e a veia jugular interna.','The jugular vein is lateral to the carotid artery; the vagus lies posteriorly between them. A simple lateral-to-medial row misses this depth relationship.')}
for n,(t,extra)in updates.items():
 ims=re.findall('src="([^"]+)"',D.get(str(n),{}).get('fields',{}).get('Extra',N[n]['fields'].get('Extra',{}).get('value','')))
 put(n,{'Text':t,'Extra':extra+''.join('<br><br><img src="'+x+'" style="width:100%;max-width:1050px;height:auto;max-height:none">'for x in ims)},'Semelhante relido: corrige causalidade, exceção ou topografia e cobra termo essencial.','escrita')
# All edited figures may use the full width; remove the inherited 60vh clipping
# from these fields only. Tall figures scroll vertically rather than shrink.
for k,d in D.items():
 for field,v in list(d['fields'].items()):
  if field not in ('Text','Extra')or not isinstance(v,str):continue
  def norm(m):
   tag=m[0]
   if 'position:absolute'in tag:return tag
   src=re.search(r'src="([^"]+)"',tag)
   if not src:return tag
   return '<img src="'+src[1]+'" style="display:block;width:100%;max-width:1050px;height:auto!important;max-height:none!important;margin:18px auto">'
  if field=='Extra':d['fields'][field]=re.sub(r'<img\b[^>]*>',norm,v)
# Split the five-panel vertical subcutaneous poster into usable individual panels.
f=D['1792175888632']['fields'];s=f.get('Extra',N[1792175888632]['fields']['Extra']['value']);im=Image.open(M/'nebli-0811-subcut-formas.png');names=[]
for j,(a,z)in enumerate([(0,445),(445,810),(810,1220),(1220,1580),(1580,1950)]):
 name=f'nebli-1011-subcut-painel-{j+1}.png';im.crop((0,a,600,z)).save(P/'img'/name);names.append(name)
f['Extra']=re.sub(r'<img\b[^>]*>','',s)+''.join('<br><img src="'+name+'" style="width:100%;max-width:1050px;height:auto!important;max-height:none!important">'for name in names)
(P/'propostas.json').write_text(json.dumps(D,ensure_ascii=False,indent=1));print(len(D),'propostas')
