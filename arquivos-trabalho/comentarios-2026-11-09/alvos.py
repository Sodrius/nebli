import json,re
from pathlib import Path
from PIL import Image,ImageDraw
P=Path(__file__).parent;M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip());ns={n['noteId']:n for n in json.loads((P/'inventario-notas.json').read_text())};rows=json.loads((P/'revisao-io-indice.json').read_text()); nums=[38,46,53,122,159,220,338,339,340,344,363,427]
for num in nums:
 n=ns[rows[num-1]['nid']];name=re.search('src="([^"]+)"',n['fields']['Imagem']['value'])[1];im=Image.open(M/name).convert('RGB');im.thumbnail((1000,1000));d=ImageDraw.Draw(im)
 for i in range(0,1000,100):d.line((i,0,i,1000),fill='#999999',width=1);d.line((0,i,1000,i),fill='#999999',width=1);d.text((i+2,2),str(i),fill='black');d.text((2,i+2),str(i),fill='black')
 im.save(P/f'alvo-{num}.jpg')
print([(num,rows[num-1]['nid'],rows[num-1]['nome'])for num in nums])
