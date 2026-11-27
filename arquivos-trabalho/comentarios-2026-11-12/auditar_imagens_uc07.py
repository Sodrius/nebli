import json,re
from pathlib import Path
from PIL import Image,ImageDraw
P=Path(__file__).parent;N=json.loads((P/'notas-nebli.json').read_text());M=Path((P/'media-path.txt').read_text());items=[]
for n in N:
 if not any('2026-uc07-' in t for t in n['tags']):continue
 f={k:v['value']for k,v in n['fields'].items()};text=re.sub('<[^>]+>',' ',f.get('Text','')).strip()
 if not text:continue
 for fn in re.findall(r'src="([^"]+)"',f.get('Extra','')):
  if (M/fn).is_file():items.append({'nid':n['noteId'],'texto':text,'arquivo':fn})
# Cada associação texto→imagem é mantida, mesmo quando a imagem se repete.
for start in range(0,len(items),8):
 sheet=Image.new('RGB',(2200,2400),'#eee');draw=ImageDraw.Draw(sheet)
 for j,it in enumerate(items[start:start+8]):
  pic=Image.open(M/it['arquivo']).convert('RGB');pic.thumbnail((1080,490));x=j%2*1100;y=j//2*600
  draw.text((x+5,y+3),str(it['nid'])+' '+it['arquivo'][:65],fill='black')
  t=it['texto'];draw.text((x+5,y+22),'\n'.join(t[k:k+115] for k in range(0,min(345,len(t)),115)),fill='black')
  sheet.paste(pic,(x+5,y+85))
 sheet.save(P/f'uc07-extra-{start//8+1:02}.jpg')
(P/'uc07-imagens-inventario.json').write_text(json.dumps(items,ensure_ascii=False,indent=1));print(len(items),'relações texto–imagem;',len({i['arquivo']for i in items}),'figuras únicas')
