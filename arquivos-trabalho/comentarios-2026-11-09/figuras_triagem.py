import json,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).parent;M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip());names=['nebli-moore-fig-6-56.png','nebli-uc08-fi09-p06f.png','nebli-uc08-fi06-p11f.png','nebli-uc08-fi09-p03f.png','nebli-0811-opsonizacao.png','nebli-0811-eosinofilo-efeitos.png','langman-15-20.png','67b38361dac283741647b3565f25f20f.jpg','mb59-resp-sitios.png','mb59-hbv-cronica.png','mb59-disseminacao.png','nebli-0511-repressor-mascaramento.png','mb60-diluicao.png','mb60-placa-esquema.png','mb60-placas.png','nebli-0811-glandula-istmo.png','im65-tgfb.png','im65-ferida.png','873f0dabd787aeb7eb9d50e550e59f66.webp'];font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',20)
for start in range(0,len(names),6):
 out=Image.new('RGB',(1800,1700),'white');draw=ImageDraw.Draw(out)
 for j,name in enumerate(names[start:start+6]):
  im=Image.open(M/name).convert('RGB');im.thumbnail((590,785));x=j%3*600;y=j//3*850;out.paste(im,(x,y+50));draw.text((x+5,y+5),name,font=font,fill='black')
 out.save(P/f'figuras-q-{start//6+1}.jpg',quality=92)
