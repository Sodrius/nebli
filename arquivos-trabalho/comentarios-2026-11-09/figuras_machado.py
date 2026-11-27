from pathlib import Path
import pymupdf,json
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).parent;d=pymupdf.open(next(Path('/Users/davisousa/Downloads').glob('*Machado*pdf')));r=pymupdf.Rect(225/1.3,60/1.3,520/1.3,290/1.3);px=d[47].get_pixmap(matrix=pymupdf.Matrix(2.6,2.6),clip=r);base=Image.frombytes('RGB',(px.width,px.height),px.samples);font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',44,index=1)
def arrow(draw,tail,tip):
 import math
 draw.line((*tail,*tip),fill='#c1272d',width=5);a=math.atan2(tip[1]-tail[1],tip[0]-tail[0]);l=17;draw.polygon([tip,(tip[0]-l*math.cos(a-.5),tip[1]-l*math.sin(a-.5)),(tip[0]-l*math.cos(a+.5),tip[1]-l*math.sin(a+.5))],fill='#c1272d')
def canvas():
 im=Image.new('RGB',(1050,650),'white');im.paste(base,(200,80));return im,ImageDraw.Draw(im)
im,draw=canvas();draw.text((280,10),'Funículo posterior',font=font,fill='black');arrow(draw,(550,65),(550,220));draw.multiline_text((815,240),'Funículo\nlateral',font=font,fill='black');arrow(draw,(825,350),(710,350));draw.text((300,585),'Funículo anterior',font=font,fill='black');arrow(draw,(510,575),(600,475));im.save(P/'img/nebli-0911-funiculos-machado.png')
im,draw=canvas();draw.text((30,10),'Grácil (medial)',font=font,fill='black');arrow(draw,(320,65),(550,180));draw.multiline_text((760,50),'Cuneiforme\n(lateral)',font=font,fill='black');arrow(draw,(830,155),(615,235));im.save(P/'img/nebli-0911-fasciculos-machado.png')
D=json.loads((P/'propostas-textos.json').read_text())
def imgs(n,names):
 f=D[str(n)]['fields'];base=f['Extra'].split('<br><br><img')[0];f['Extra']=base+''.join('<br><br><img src="'+name+'" style="display:block;width:100%;max-width:1050px;height:auto;margin:18px auto">'for name in names)
imgs(1792697132656,['nebli-0911-funiculos-machado.png']);imgs(1792697132505,['nebli-0911-fasciculos-machado.png']);imgs(1792697443254,['5d90723e8e826e4db047e3bdda703af9.webp']);D['1792697443254']['fields']['Extra']=D['1792697443254']['fields']['Extra'].replace('Arqui-, paleo- and neocerebellum are historical terms used in the lecture; modern anatomical terminology favors the functional division and avoids treating the old schemes as exact anatomical equivalents.','The lecture uses a phylogenetic explanation. Modern anatomical terminology favors the functional division over arqui-, paleo- and neocerebellum; the historical schemes are not exact anatomical equivalents.')
(P/'propostas-textos.json').write_text(json.dumps(D,ensure_ascii=False,indent=1));print(d[159].get_text()[-150:])
