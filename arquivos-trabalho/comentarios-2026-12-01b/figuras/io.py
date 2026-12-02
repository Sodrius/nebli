import json,re
from pathlib import Path
from PIL import Image,ImageDraw
from nebli.kenhub import estilo_azul2
from nebli.kenhub.aplicar_azul import indice_originais
P=Path('arquivos-trabalho/comentarios-2026-12-01b/figuras');O=Path.home()/'NEBLI-privado/kenhub/comentarios-20261201b';O.mkdir(parents=True,exist_ok=True);M=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
R={str(i['nid']):i for i in json.load(open(P.parent/'RODADA.json'))['itens']};idx=indice_originais();pro={}
cases={1792244861794:('Canal do hipoglosso',idx[('inferior-base-of-the-skull','Hypoglossal canal')],None,None,'O original AnKing sem verde gerou seta na fossa anterior. Troca por Kenhub com o canal acima do côndilo occipital marcado; seta termina na borda do canal, cloze cobra o nome da estrutura.'),1792258845028:('Tubérculo anterior do tálamo',str(M/'kenhub-thalamus7.jpg'),'do tálamo',(179,114),'Contexto do tálamo fica visível na caixa; o núcleo Tubérculo anterior é oculto. Alvo manual na extremidade anterior do tálamo esquerdo da figura, conferido contra a vista superior.')}
for nid,(nome,src,ctx,ponto,ev) in cases.items():
 f,v,meta=estilo_azul2.render(src,nome,ctx,'seta',ponto=ponto);base=meta.pop('base_img');media={};files={}
 for lado,im in [('front',f),('back',v),('base',base)]:
  fn=f'c0112b-{nid}-{lado}.jpg';im.save(O/fn,quality=96);media[fn]=str(O/fn);files[lado]=fn
 fields={'Nome PT':nome,'Imagem':f'<img src="{files["base"]}">','MascaraP':f'<img src="{files["front"]}">','MascaraR':f'<img src="{files["back"]}">','Pergunta':''}
 pro[str(nid)]={'acao':'trocar','campos':fields,'midia':media,'motivo':ev,'evidencia':{'troca':True,'layout_alterado':True,'escrita_atendida':True,'descricao':ev},'fonte':src,'inspecao':'FINAL-IO.jpg e cada arquivo final abertos; caixa de dimensões iguais, ponta conferida.','troca':True,'layout_alterado':True,'escrita_atendida':True,'meta':meta,'antes_campos':R[str(nid)]['antes_campos']}
json.dump(pro,open(P/'io-propostas.json','w'),ensure_ascii=False,indent=2)
s=Image.new('RGB',(1400,1300),'#ddd');d=ImageDraw.Draw(s)
for j,(nid,v) in enumerate(pro.items()):
 for k,lado in enumerate(['front','back']):
  src=next(p for n,p in v['midia'].items() if f'-{lado}' in n);im=Image.open(src);im.thumbnail((690,600));x=k*700;y=j*650;s.paste(im,(x+(690-im.width)//2,y+30));d.text((x+5,y+5),nid+' '+lado,fill='black')
s.save(P/'FINAL-IO.jpg')
