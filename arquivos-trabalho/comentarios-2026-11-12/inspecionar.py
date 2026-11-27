import json,re,sys
from pathlib import Path
from PIL import Image,ImageDraw
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki
P=Path(__file__).parent; A=Anki(); M=Path(A('getMediaDirPath'));(P/'media-path.txt').write_text(str(M))
N=json.loads((P/'notas-pendentes.json').read_text());items=[]
for n in N:
 for field in ['Extra','Imagem','MascaraR']:
  for fn in re.findall(r'src="([^"]+)"',n['fields'].get(field,{}).get('value','')):
   if (M/fn).exists():items.append((str(n['noteId'])+' '+field,fn))
# Imagem e overlay devem ser avaliados compostos; sheets de Extra preservam a legenda da nota.
for start in range(0,len(items),8):
 sheet=Image.new('RGB',(2000,2200),'#eee');d=ImageDraw.Draw(sheet)
 for j,(label,fn) in enumerate(items[start:start+8]):
  try:
   im=Image.open(M/fn).convert('RGBA');base=Image.new('RGBA',im.size,'white');base.alpha_composite(im);im=base.convert('RGB');im.thumbnail((980,500))
   x=(j%2)*1000;y=(j//2)*550;d.text((x+8,y+4),label+' '+fn[:65],fill='black');sheet.paste(im,(x,y+35))
  except Exception as e:print(fn,e)
 sheet.save(P/f'midia-{start//8+1:02}.jpg')
(P/'midia-indice.json').write_text(json.dumps(items,ensure_ascii=False)); print(len(items),'imagens')
