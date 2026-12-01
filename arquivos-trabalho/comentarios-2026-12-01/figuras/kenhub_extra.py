from pathlib import Path
from PIL import Image,ImageDraw
import json,re
from nebli.kenhub import estilo_azul2, estilo_azul,recorte
from nebli.kenhub.aplicar_azul import indice_originais
P=Path('arquivos-trabalho/comentarios-2026-12-01/figuras');O=Path.home()/'NEBLI-privado/kenhub/comentarios-20261201';M=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
R={str(i['nid']):i for i in json.load(open(P.parent/'RODADA.json'))['itens']};pro=json.load(open(P/'kenhub-propostas.json'));idx=indice_originais()
def save(nid,f,v,base,ev,meta=None):
 files={}
 for k,im in [('front',f),('back',v),('base',base)]:
  n=f'c0112-kh-{nid}-{k}.jpg';im.save(O/n,quality=95);files[k]=n
 old=R[str(nid)]['antes_campos']
 if 'MascaraP' in old:fields={'Imagem':f'<img src="{files["base"]}">','MascaraP':f'<img src="{files["front"]}">','MascaraR':f'<img src="{files["back"]}">','Pergunta':''}
 else:fields={'Imagem Frente':f'<img src="{files["front"]}">','Imagem Verso':re.sub(r'<img[^>]*>',f'<img src="{files["back"]}">',old['Imagem Verso'],count=1)}
 pro[str(nid)]={'acao':'trocar','campos':fields,'midia':{n:str(O/n) for n in files.values()},'evidencia':ev,'meta':meta,'inspecao':'frente/verso abertos pelo agente; prancha-kh-extra.jpg','troca':True}
f,v,meta=estilo_azul2.render(idx[('superior-base-of-the-skull','Foramen magnum')],'Forame magno',None,'seta');b=meta.pop('base_img');save(1792244862143,f,v,b,'Troca a base AnKing cuja seta automática caiu na fossa anterior por Kenhub com forame magno verde e ponta correta na borda do orifício.',meta)
# Frênico: enquadramento do tórax, sem pescoço/cabeça que encolhiam o segmento pericárdico.
orig=Path.home()/'NEBLI-privado/kenhub/referencia-externa/anatomia/05-torax/05-07-inervacao-do-coracao/img/nervus-phrenicus-dexter.jpg'
im=Image.open(orig);im.crop((0,190,680,680)).save(O/'frenico-torax-base.jpg')
f,v,meta=estilo_azul2.render(O/'frenico-torax-base.jpg','Nervo frênico direito',None,'seta');b=meta.pop('base_img');save(1795688936133,f,v,b,'Recorte torácico do original com o frênico direito junto ao pericárdio até o diafragma. Exclui o pescoço que consumia metade da altura; preserva marca Kenhub.',meta)
# Estrias: atlas Kenhub3187, retirar rótulos da margem mas preservar relações do assoalho.
im=Image.open(M/'khatlas-3187-en.jpg').convert('RGB');base=im.crop((620,570,1330,1330));seal=im.crop((1330,1330,1400,1400));base.paste(seal,(640,690))
# A seta parte da faixa lateral esquerda; ponta no feixe transversal branco das estrias, conferido contra rótulo do atlas.
base2=Image.new('RGB',(base.width+300,base.height),'white');base2.paste(base,(300,0));outs=[]
for lado in ['frente','verso']:
 comp=base2.copy().convert('RGBA');layer=Image.new('RGBA',(comp.width*2,comp.height*2));d=ImageDraw.Draw(layer)
 estilo_azul2._seta_fina(d,(int((950-620+300)*2),int((930-570)*2)),(int(280*2),int(350*2)),1)
 estilo_azul._caixa_v2(d,(int(140*2),int(350*2)),'Estrias medulares','do IV ventrículo',24*2,lado,230*2)
 comp.alpha_composite(layer.resize(comp.size,Image.Resampling.LANCZOS));outs.append(comp.convert('RGB'))
save(1792258825530,outs[0],outs[1],base2,'Troca o Netter cuja seta apontava para o cabeçalho por recorte do atlas Kenhub3187; ponta manual nas estrias transversais do assoalho, abaixo do colículo facial, caixa igual nos dois lados. Sem segmentação automática por cores.',{'ponto_no_atlas':[950,930],'fonte':'Kenhub atlas3187','alvo_manual':True})
json.dump(pro,open(P/'kenhub-propostas.json','w'),ensure_ascii=False,indent=2)
s=Image.new('RGB',(1200,1500),'#ddd');d=ImageDraw.Draw(s)
for j,(nid,v) in enumerate(pro.items()):
 if j>=6:break
 src=v['midia'][next(n for n in v['midia'] if '-back' in n)];im=Image.open(src);im.thumbnail((590,460));x=j%2*600;y=j//2*500;s.paste(im,(x+(590-im.width)//2,y+30));d.text((x+4,y+4),nid,fill='black')
s.save(P/'prancha-kh-extra.jpg')
