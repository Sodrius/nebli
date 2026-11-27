import json,re,textwrap
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).parent;N={n['noteId']:n for n in json.loads((P/'notas.json').read_text())};R=json.loads((P/'RODADA.json').read_text());M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip());rows=[];out=P/'triagem';out.mkdir(exist_ok=True);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
for it in R['itens']:
 n=N[it['nid']];f={k:v['value']for k,v in n['fields'].items()}
 for k in ['Imagem','Extra']:
  for name in re.findall(r'<img[^>]+src="([^"]+)"',f.get(k,'')):
   p=M/name
   if not p.exists():continue
   im=Image.open(p).convert('RGBA')
   if k=='Imagem':
    overlay=re.search(r'src="([^"]+)"',f.get('MascaraR',''))
    if overlay and overlay[1]!=name:
     ov=Image.open(M/overlay[1]).convert('RGBA');im=im.resize(ov.size);im.alpha_composite(ov)
   rows.append((it['nid'],name,im.convert('RGB'),f.get('Nome PT',f.get('Text',''))))
for start in range(0,len(rows),6):
 sheet=Image.new('RGB',(1800,1500),'white');d=ImageDraw.Draw(sheet)
 for j,(nid,name,im,txt)in enumerate(rows[start:start+6]):
  x=j%3*600;y=j//3*750;d.text((x+5,y+5),str(nid)+' '+str(im.size),font=font,fill='black');d.text((x+5,y+25),'\n'.join(textwrap.wrap(name,55)),font=font,fill='black');im.thumbnail((590,650));sheet.paste(im,(x+(600-im.width)//2,y+85))
 sheet.save(out/f'folha-{start//6+1:02}.jpg')
print(len(rows),'images',len(list(out.glob('*.jpg'))),'sheets')
# write full neuro textual corpus for review
cs=json.loads((P/'cards.json').read_text());ids={c['note']for c in cs if 'UC07' in c['deckName'] and ('03 'in c['deckName'] or '03 'in c['deckName'])}
lines=[]
for nid in sorted(ids):
 f=N[nid]['fields'];t=f.get('Text',{}).get('value','')
 if t:lines.append(str(nid)+' '+t+'\nEXTRA '+f.get('Extra',{}).get('value',''))
(P/'neuro-textos.txt').write_text('\n\n'.join(lines));print('neuro texts',len(lines))
