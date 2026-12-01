from PIL import Image,ImageOps,ImageDraw
from pathlib import Path
import json,re
root=Path('arquivos-trabalho/comentarios-2026-12-01/figuras'); media=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
names=['28f38c4892f40525fdb651ffa8badb2d.png','188de5a0760e84a786b16fbe80430dd4.webp','nebli-cd40-macrofago-abbas-20261026.jpeg','mb43-micelio-v2.png','kh-nervus-trigeminus.jpg','The-Cutaneous-or-Sensory-Distribution-to-the-Head-and-Neck.jpg','nebli-moore-fig-6-56.png','khazul-661ae56a0252-back-r.jpg','fi12-fases.png','fi12-acinar.png','nebli-uc08-fi08-p03f.png','khazul-c9005e9bee77-front-r.jpg','khazul-bf2d12bcd42c-back-r.jpg','coment2511-io-kh-posterior-median-sulcus-87c9d4-q.png','coment2511-io-kh-posterior-median-sulcus-87c9d4-r.png','kh-posterior-median-sulcus.jpg','c2611-1794790684864-lingua-2-3-anteriores.png','c2611-1794790684914-lingua-ix-xii.png','kh-brainstem.jpg','khatlas-738-en.jpg','kh-anterior-gastric-branches-of-anterior-vagal-trunk.jpg','c2711-1795688941252-jejuno-ileo-ampliado.png','c2711-1795688931881-plexo-periarterial.png','c2611-1794791913690-pre-curta-longa-moore141.png']
for off in range(0,len(names),6):
 sheet=Image.new('RGB',(1200,1500),'#dddddd'); d=ImageDraw.Draw(sheet)
 for j,name in enumerate(names[off:off+6]):
  p=media/name
  if p.exists():
   im=Image.open(p).convert('RGB'); im.thumbnail((590,460)); x=(j%2)*600;y=(j//2)*500
   sheet.paste(im,(x+(590-im.width)//2,y+30)); d.text((x+4,y+4),name[:65],fill='black')
 sheet.save(root/f'prancha{off//6}.jpg')
