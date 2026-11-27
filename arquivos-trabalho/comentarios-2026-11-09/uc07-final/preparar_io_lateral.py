import sys,json,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from PIL import Image
import numpy as np
from nebli.kenhub.mascara import overlays
from nebli.kenhub.renomear import _compor
P=Path(__file__).parent;O=P.parent/'img';base=Image.open(P/'funiculo-lateral-base.png').convert('RGB');im=Image.new('RGB',(1000,800),'white');im.paste(base.resize((885,690)),(55,55));name='nebli-1011-funiculo-lateral-machado-base.png';im.save(O/name)
# Inspected point: outside the gray horn, inside the lateral white matter.
ponta=(55+510*1.5,55+270*1.5);cauda=(760,100);q,r,meta=overlays(im.size,np.zeros((im.height,im.width),dtype=bool),'Funículo lateral',ponta=ponta,cauda=cauda,cobrir=False)
(O/'nebli-1011-funiculo-lateral-machado-Q.png').write_bytes(q);(O/'nebli-1011-funiculo-lateral-machado-R.png').write_bytes(r);_compor(im,q).save(P/'funiculo-lateral-frente.jpg');_compor(im,r).save(P/'funiculo-lateral-verso.jpg')
N=json.loads((P/'notas.json').read_text());model=next(n for n in N if n['modelName']=='NEBLI Kenhub IO v1');fields={k:''for k in model['fields']};fields.update({'Nome PT':'Funículo lateral','Nome EN':'Lateral funiculus of spinal cord','Imagem':f'<img src="{name}">','MascaraP':'<img src="nebli-1011-funiculo-lateral-machado-Q.png">','MascaraR':'<img src="nebli-1011-funiculo-lateral-machado-R.png">','Pergunta':'Qual é o funículo indicado?','Fonte':'Machado, Neuroanatomia funcional, 3ª edição, figura4.2, p39. Recorte sem rótulos; alvo confirmado dentro da substância branca lateral.','ID (hidden)':'nebli-uc07-correcao-20261110-funiculo-lateral-medular','Extra':'The lateral funiculus is the white-matter region between the anterolateral and posterolateral sulci. It contains multiple ascending and descending pathways, including the lateral corticospinal tract; it is not the same structure as the lateral funiculus visible on the medulla oblongata.'})
proposal={'modelName':model['modelName'],'fields':fields,'tags':['NEBLI::2026-uc07-anatomia-03-medula-tronco-nervos-cerebelo','NEBLI::origem::autoral','NEBLI::correcao::20261110-io-lacuna'],'metadados':meta,'alvo':{'ponta':ponta,'justificativa':'Substância branca entre o corno lateral/posterior e a superfície lateral, lateral ao H cinzento.'},'lacuna':'IOs existentes incluem funículo anterior e posterior da medula, mas o único lateral é bulbar; fonte Kenhub funiculus-lateralis usa o bulbo. Não alterar o alvo bulbar para representar medula.'}
(P/'proposta-io-lateral.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=1));print(meta)
