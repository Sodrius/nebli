from pathlib import Path
import json,re
from nebli.kenhub import estilo_azul2, recorte
from nebli.kenhub.aplicar_azul import indice_originais
P=Path('arquivos-trabalho/comentarios-2026-12-01/figuras'); O=Path.home()/'NEBLI-privado/kenhub/comentarios-20261201';O.mkdir(exist_ok=True,parents=True)
M=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
R={str(i['nid']):i for i in json.load(open(P.parent/'RODADA.json'))['itens']}; idx=indice_originais()
cases={1795688940883:('Plexo mesentérico superior',idx[('the-nerves-of-small-intestine','Superior mesenteric plexus')],(329,340)),1792572870643:('Sulco mediano posterior do bulbo',str(M/'kh-posterior-median-sulcus.jpg'),None)}
pro={}
for nid,(name,orig,ponto) in cases.items():
 f,v,meta=estilo_azul2.render(orig,name,None,'seta',ponto=ponto)
 base=meta.pop('base_img'); files={}
 for k,im in [('front',f),('back',v),('base',base)]:
  n=f'c0112-kh-{nid}-{k}.jpg'; recorte.salvar(im,O/n);files[k]=n
 fields={};old=R[str(nid)]['antes_campos']
 if 'MascaraP' in old:
  fields={'Imagem':f'<img src="{files["base"]}">','MascaraP':f'<img src="{files["front"]}">','MascaraR':f'<img src="{files["back"]}">','Pergunta':''}
 else:
  fields={'Imagem Frente':f'<img src="{files["front"]}">','Imagem Verso':re.sub(r'<img[^>]*>',f'<img src="{files["back"]}">',old['Imagem Verso'],count=1)}
 pro[str(nid)]={'acao':'trocar','campos':fields,'midia':{n:str(O/n) for n in files.values()},'evidencia':'Par frente/verso renderizado junto com caixa de dimensões idênticas; contexto visível, alvo na região verde original do Kenhub.','meta':meta,'inspecao':'pendente principal'}
json.dump(pro,open(P/'kenhub-propostas.json','w'),ensure_ascii=False,indent=2)
print(O)
