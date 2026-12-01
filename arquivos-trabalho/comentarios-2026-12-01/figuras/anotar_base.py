from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,math
P=Path(__file__).resolve().parent;SRC=Path.home()/'Library/Application Support/Anki2/User 1/collection.media/kh-brainstem.jpg';im=Image.open(SRC).convert('RGB')
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',25)
def gerar(nid,crop,label,tip):
 base=im.crop(crop);scale=800/base.width;base=base.resize((800,round(base.height*scale)));out=Image.new('RGB',(800,base.height+170),'white');out.paste(base,(0,90));d=ImageDraw.Draw(out)
 box=(15,10,785,75);d.rectangle(box,fill='#75c4ed',outline='#4097c3',width=2);bb=d.textbbox((0,0),label,font=font);d.text(((800-(bb[2]-bb[0]))/2,28),label,font=font,fill='black')
 end=((tip[0]-crop[0])*scale,(tip[1]-crop[1])*scale+90);start=(400,75)
 d.line([start,end],fill='black',width=9);d.line([start,end],fill='#ffe22b',width=5)
 angle=math.atan2(end[1]-start[1],end[0]-start[0]);pts=[end,(end[0]-24*math.cos(angle-.4),end[1]-24*math.sin(angle-.4)),(end[0]-24*math.cos(angle+.4),end[1]-24*math.sin(angle+.4))];d.polygon(pts,fill='#ffe22b',outline='black')
 mark=im.crop((785,930,1000,1000));out.paste(mark,(585,out.height-70))
 name=f'c0112-{nid}-alvo.jpg';path=P/'img'/name;out.save(path,quality=95);return name,path
p=json.loads((P/'propostas.json').read_text());orig=json.loads((P/'mesma-base-vivo.json').read_text());cases={1792447781790:((360,630,940,930),'Parassimpático sacral: S2–S4',(868,822)),1792330248410:((0,110,260,330),'Tronco encefálico → medula espinal',(133,274)),1792330248910:((0,130,260,330),'Tronco encefálico: controle autonômico',(134,230)),1792330249285:((0,90,280,330),'Tronco encefálico: porção caudal do encéfalo',(135,247))}
for nid,(crop,label,tip) in cases.items():
 name,path=gerar(nid,crop,label,tip);p[str(nid)]={'acao':'trocar','campos':{'Extra':f'<img src="{name}" style="display:block;width:100%;max-width:1000px;height:64vh;object-fit:contain;margin:16px auto">'},'midia':{name:str(path)},'troca':True,'evidencia':'A mesma base foi localizada em quatro notas vivas; cada verso recebe recorte específico com caixa e seta no alvo da sua relação. Sacral destaca S2–S4; demais localizam o tronco e sua continuidade.','busca':'AnkiConnect: deck:NEBLI* kh-brainstem.jpg → quatro notas em mesma-base-vivo.json; figura real Kenhub atual aberta inteira e recortes inspecionados.','inspecao':'principal: original e recortes c0112-*-alvo.jpg','figura_repetida_ok':'Pedido explícito de Davi para destacar o alvo em cada ocorrência desta mesma figura; recortes e relação variam.'}
(P/'propostas.json').write_text(json.dumps(p,ensure_ascii=False,indent=1))
print('4 bases anotadas, sem escrita no Anki')
