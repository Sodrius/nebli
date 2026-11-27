import json,re,sys,io
from pathlib import Path
from PIL import Image
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.kenhub import mascara
P=Path(__file__).parent;D=json.loads((P/'propostas.json').read_text());N={n['noteId']:n for n in json.loads((P/'notas.json').read_text())};new=json.loads((P/'novas-notas.json').read_text());N.update({n['noteId']:n for n in new});R=json.loads((P/'RODADA.json').read_text());pending=json.loads((P/'pendencias-final.json').read_text());added=[]
def put(n,fs,why,fam='verso-causal'):
 d=D.setdefault(str(n),{'antes':{k:v['value']for k,v in N[n]['fields'].items()},'antes_tags':N[n]['tags'],'fields':{},'motivo':'','familia':fam,'exemplar':1792787231967});d['fields'].update(fs);d['motivo']+=' '+why;d['familia']=fam;added.append(n)
def img(name):return '<br><br><img src="'+name+'" style="width:100%;max-width:1050px;height:auto!important;max-height:none!important">'
def extra(n,s,names=None):
 f=D.get(str(n),{}).get('fields',{});names=re.findall('src="([^"]+)"',f.get('Extra',N[n]['fields'].get('Extra',{}).get('value','')))if names is None else names
 put(n,{'Extra':s+''.join(img(x)for x in names)},'Verso reescrito atendendo à fala e mantendo a relação causal e os apoios corretos.')
seen={i['nid']for i in R['itens']}
for n in new:
 if n['noteId']not in seen:R['itens'].append(pending[str(n['noteId'])]);seen.add(n['noteId'])
extra(1792659602475,'Secretin is the main hormonal stimulus for pancreatic ductal bicarbonate secretion. Acid entering the duodenum stimulates S cells to release secretin; duct cells then deliver alkaline fluid that neutralizes gastric acid. CCK primarily promotes acinar enzyme secretion.')
extra(1792659604802,'- Continuous: endothelial cells form an uninterrupted lining; the basement membrane is continuous.<br>- Fenestrated: the endothelium has pores, but the basement membrane remains continuous.<br>- Sinusoidal: the lining is highly permeable and the basement membrane is discontinuous or absent.<br>In liver sinusoids, endothelial fenestrations and lack of a conventional basement membrane permit exchange with the space of Disse.')
extra(1792659605303,'Quiescent hepatic stellate cells store vitamin A in lipid droplets. After chronic injury, they activate into myofibroblast-like cells and produce collagen and other extracellular-matrix proteins. Persistent activation is a major driver of hepatic fibrosis.')
put(1792713388840,{'Text':'O <b>fígado</b> ocupa principalmente o hipocôndrio {{c1::direito}} e o {{c1::epigástrio}}, podendo estender-se ao lado esquerdo.'},'Retira a resposta repetida na própria pergunta; cloze em regiões distintas em vez da mesma palavra hipocôndrio duas vezes.','escrita')
extra(1792713407379,'The hepatocystic triangle is bounded by the cystic duct, common hepatic duct and inferior surface of the liver. The classic original triangle described by Calot uses the cystic artery as its superior border. Modern sources often call the hepatocystic triangle Calot’s triangle; this naming difference explains apparently conflicting descriptions.')
extra(1792713409455,'When portal pressure rises, blood can be diverted through connections to systemic veins. Important sites are lower esophagus, rectum, paraumbilical region and retroperitoneal surfaces of the colon. Flow through the collateral depends on the pressure gradient; it is not simply arbitrary two-way flow because there are no valves.')
put(1792713409455,{'Text':'As <b>anastomoses portossistêmicas</b> conectam tributárias da veia porta à circulação venosa {{c1::sistêmica}}.'},'Induz o destino vascular sem fazer as duas palavras do termo entregarem veiascavas por automatismo; preserva conceito.','escrita')
extra(1792713391778,'The caudate lobe lies posterior/superior to the porta hepatis, between the inferior vena cava groove and the ligamentum venosum fissure. It belongs to segment I and often drains directly into the inferior vena cava, helping explain its functional independence.')
extra(1792713410955,'Colonic varices are dilated submucosal veins and are a rare source of lower-GI bleeding. Retroperitoneal portosystemic connections may enlarge in portal hypertension, but idiopathic cases also exist. The endoscopic image shows rectosigmoid colonic varices, not esophageal varices; the source case extended to the distal descending colon.',['672067c83851454f4c30f9e6e8c2bbfa.jpg','nebli-1011-varizes-colon.jpg'])
extra(1792659600805,'Failure of ductal fusion leaves most pancreatic secretion draining through the dorsal duct and minor papilla. The ventral system drains a smaller region through the major papilla. Many people are asymptomatic; divisum does not automatically imply pancreatitis. The normal-development panel is for comparison.')
# Replace panorama with a useful panel from the source already seen.
M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip())
source=Image.open(M/'langman-15-20.png');w,h=source.size;source.crop((w*.49,0,w,h)).save(P/'img/nebli-1011-pancreas-fusao-normal.png')
extra(1792659600805,D['1792659600805']['fields']['Extra'].split('<br><br><img')[0],['nebli-1011-pancreas-fusao-normal.png'])
# Supporting images from lecture physiology and the corresponding Kenhub atlas.
phys=Image.open(M/'bb27ac6c7b99423e8b4410199fc1dee8.png')
for nid,name in [(1792659602727,'bb27ac6c7b99423e8b4410199fc1dee8.png'),(1792713391529,'khref-481cc2455cd20ac72af0-back.jpg')]:
 s=N[nid]['fields'].get('Extra',{}).get('value','');s=re.sub(r'<img\b[^>]*>','',s);put(nid,{'Extra':s+img(name)},'Figura real situada no mecanismo/alvo, com largura responsiva e sem compressão por altura.','imagem-foco')
# CCK: duct-cell drawing is not acinar secretion. Use hormone-stimulus overview
# from the same course instead, located by image below before final approval.
# Provisional flag explicit; final selection is reviewed before rendering.
# Midgut image from Langman in existing course media.
names=[p.name for p in M.iterdir()if any(x in p.name.lower()for x in ['rotacao','rotação','midgut','herniacao'])];(P/'midgut-candidatos.json').write_text(json.dumps(names));put(1792659590925,{},'Pedido de imagem da rotação intestinal; fonte do Langman será conferida.','imagem-foco')
# Praise does not rewrite an approved card.
for nid in [1792713403703,1792713406304]:put(nid,{},'Elogio explícito: preservar o estado aprovado e registrar referência de trajeto e de identificação anatômica.','elogio')
# Keep the organizer, as Davi added explicitly after the first snapshot.
nid=1792713394868;live=next(n for n in json.loads((P/'vivo-final.json').read_text())if n['noteId']==nid);original={k:v['value']for k,v in live['fields'].items()};D[str(nid)]['fields']={};D[str(nid)]['motivo']='Davi acrescentou cria e mantém o organizador: preservar o organizador original, criar cinco IOs separados com as impressões e não converter sua nota.';D[str(nid)]['familia']='anatomia-io';D[str(nid)]['antes']=original
for it in R['itens']:
 if it['nid']==nid:it['fala']=original['NEBLI_Comentario'].split('VISTO, 01, 11, 26.')[-1]
# Five independent cards, no extra siblings on the old organizer.
base=Image.open(P/'img/nebli-1011-figado-impressoes-base.png');newio=[];targets=[('gastrica','Impressão gástrica',(85,117),(15,230)),('duodenal','Impressão duodenal',(242,162),(150,230)),('colica','Impressão cólica',(332,217),(250,255)),('renal','Impressão renal',(317,137),(280,55)),('suprarrenal','Impressão suprarrenal',(295,77),(80,25))]
for slug,name,tip,tail in targets:
 q,b,meta=mascara.overlays(base.size,np.zeros((base.height,base.width),dtype=bool),name,ponta=tip,cauda=tail,cobrir=False)
 for side,data in [('Q',q),('R',b)]:(P/'img'/f'nebli-1011-figado-{slug}-{side}.png').write_bytes(data)
 fs={'Nome PT':name,'Imagem':'<img src="nebli-1011-figado-impressoes-base.png">','MascaraP':f'<img src="nebli-1011-figado-{slug}-Q.png">','MascaraR':f'<img src="nebli-1011-figado-{slug}-R.png">','Fonte':'Sobotta23ªed,figura reproduzida na aulaUC08Anatomia11,an11-impressoes.png.','Extra':'Visceral liver impression produced by contact with the corresponding neighboring organ.'}
 newio.append({'key':'NEBLI::comentarios-2026-11-10::figado-'+slug,'fields':fs,'modelName':'NEBLI Kenhub IO v1','tags':['NEBLI::2026-uc08-anatomia-11-figado-pancreas-vias-biliares','NEBLI::fonte::sobotta','NEBLI::comentarios-2026-11-10::figado-'+slug],'parent_nid':nid,'flag':4})
(P/'novos-io.json').write_text(json.dumps(newio,ensure_ascii=False,indent=1))
# Replace the two questionable flattened atlas questions by a manual figure
# whose printed leader and answer key were both inspected.
for nid,src,box,tip,tail,name,plate in [(1792713393203,'netter317.png',(0,210,490,635),(166,147),(340,30),'Artéria hepática própria',283),(1792713402378,'netter335.png',(325,450,625,920),(213,54),(40,140),'Ducto hepático direito',280)]:
 im=Image.open(P/src).crop(box);out=f'nebli-1011-netter-{plate}.png';im.save(P/'img'/out);q,b,meta=mascara.overlays(im.size,np.zeros((im.height,im.width),dtype=bool),name,ponta=tip,cauda=tail,cobrir=False);fs={'Fonte':f'Netter Anatomy Flash Cards,atlasplate{plate};ponta conferida pela linha-guia e gabarito.'}
 for side,data,key in [('front',q,'Imagem Frente'),('back',b,'Imagem Verso')]:
  ov=Image.open(io.BytesIO(data)).convert('RGBA');bg=im.convert('RGBA').resize(ov.size);bg.alpha_composite(ov);fname=f'nebli-1011-netter-{plate}-{side}.jpg';bg.convert('RGB').save(P/'img'/fname,quality=95);fs[key]=f'<img src="{fname}">'
 put(nid,fs,'Nome confrontado com figura e gabarito do Netter. Substitui imagem Kenhub cuja seta/realce não sustentavam claramente o nome; anatomia verificada pela linha-guia do manual.','anatomia-io')
# Anatomical inaccuracies identified in the translated clinical cards.
put(1794245959191,{'Text':'No <b>tronco encefálico</b>, os núcleos {{c1::motores}} situam-se, em geral, <b>medialmente</b> aos sensitivos.','Extra':'This is the relative position of nuclear functional columns, not a rule that nuclei themselves exit the brainstem. Motor axons from III, VI and XII emerge near the midline; the trochlear nerve emerges dorsally.'},'Distingue posição dos núcleos de emergência dos axônios; corrige a tradução literal errada.','escrita')
put(1794245959589,{'Text':'No <b>tronco encefálico</b>, os núcleos {{c1::sensitivos}} ficam, em geral, <b>lateralmente</b> aos motores.','Extra':'Embryonic opening of the fourth ventricle displaces alar-plate sensory columns laterally, while basal-plate motor columns remain medial. A cranial nerve may contain mixed components; its surface exit is a different anatomical relation.'},'Uma relação espacial de núcleos, sem dizer que núcleos saem lateralmente ou equivaler misto a classe nuclear.','escrita')
put(1794245961065,{'Text':'Lesão do <b>trato corticoespinal no tronco</b>, acima da decussação piramidal, causa fraqueza {{c2::contralateral}} do braço e da perna.','Extra':'Most fibers cross in the caudal medulla. A lesion above that crossing affects the opposite side; in the lateral corticospinal tract below it, weakness is ipsilateral.'},'Localiza a lesão acima da decussação, evitando regra absoluta para todo o tronco.','escrita')
# Correct the secretory/osmotic organizer's cognate cue, highlighted by review.
put(1792756972610,{'Text':'<div data-nebli-organizacao="true"><b>Rotavirus diarrhea</b><br><br>Water follows <b>epithelial electrolyte release</b>: {{c1::secretory}}<br>Water follows <b>unabsorbed luminal lactose</b>: {{c1::osmotic}}</div>'},'Pista pela localização do soluto e movimento de água, evitando secretion→secretory e semnegritar a linha inteira.','organizador')
# Preserve the student's paired c1 indices while correcting the XI exception.
put(1792697321676,{'Text':'Os nervos {{c1::olfatório}} e {{c1::óptico}} ligam-se ao <b>prosencéfalo</b>, em vez do tronco encefálico.'},'Preserva índicesc1pareados da edição viva; a exceção da raiz espinal doXI continua noExtra.','escrita')
(P/'notas.json').write_text(json.dumps(list(N.values()),ensure_ascii=False,indent=1));(P/'propostas.json').write_text(json.dumps(D,ensure_ascii=False,indent=1));(P/'RODADA.json').write_text(json.dumps(R,ensure_ascii=False,indent=1));(P/'render-delta-ids.json').write_text(json.dumps(sorted(set(added+[nid]))));print(len(R['itens']),'pedidos',len(D),'propostas',len(newio),'IO novos')
