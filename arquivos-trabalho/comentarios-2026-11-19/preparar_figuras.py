"""Recompõe as máscaras sobre as imagens-fonte e recorta painéis sem redesenhar anatomia."""
from pathlib import Path
import sys

import numpy as np
from PIL import Image
R = Path(__file__).resolve().parent
sys.path.insert(0, str(R.parents[1]))
from nebli.kenhub import mascara
from nebli.io_novo import gerar
from nebli.kenhub.lote_referencia import _compor

I = R/'img'
I.mkdir(exist_ok=True)
M = Path.home()/'Library/Application Support/Anki2/User 1/collection.media'

acessorio = M/'kh-nucleus-nervi-accessorii.jpg'
area = mascara.regiao(str(acessorio))
assert area[824,450]
q,r,_ = mascara.overlays(Image.open(acessorio).size, area, 'Núcleo espinal do acessório', ponta=(450,824),cauda=(230,725),cobrir=False)
for suffix,data in (('q',q),('r',r)):
    (I/f'coment1911-acessorio-{suffix}.png').write_bytes(data)

base = I/'coment1911-gastrocolico.jpg'
Image.open(M/'nebli-uc08-an13-fig11-gastrocolico.png').crop((38,14,936,688)).convert('RGB').save(base,quality=95)
prefix = I/'rascunho-gastrocolico'
gerar(str(base),(640,550),(685,599,173,54),str(prefix),'coment1911-gastrocolico')
for side in 'QAO':
    path = Path(f'{prefix}-{side}.svg')
    path.rename(I/f'coment1911-gastrocolico-{side.lower()}.svg')

src = Path.home()/'NEBLI-privado/kenhub/referencia-externa/anatomia/06-abdome/02-01-relacoes-peritoneais/img/subphrenic-recess.jpg'
base = Image.open(src).convert('RGB')
mask = mascara.regiao(str(src))
q,r,_ = mascara.overlays(base.size,mask,'Recesso subfrênico direito',ponta=(169,441),cauda=(252,300),cobrir=False,tema='ciano')
for state,data in (('frente',q),('verso',r)):
    _compor(base,data).save(I/f'coment1911-recesso-direito-{state}.jpg',quality=94)

f = Image.open(M/'u19fa01-s54-competitivo-naocompetitivo.png').convert('RGB')
f.crop((12,0,400,270)).save(I/'coment1911-antagonismo-competitivo.png')
f.crop((12,269,400,552)).save(I/'coment1911-antagonismo-nao-competitivo.png')
