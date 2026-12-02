import json
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
P=Path(__file__).resolve().parent;D=Path('/Users/davisousa/NEBLI-privado/comentarios-20261201b-figuras');r=json.loads((P/'propostas.json').read_text())
# Painéis com rótulos pequenos ou relação lateral recusados; nenhum comando é chamado melhorado por isso.
recusados={1792350080085:'Rótulos do ramo pericaloso pequenos a390px; precisa painel mais focal.',1792350090059:'Atlas com muitos rótulos pequenos; preservar figura anterior até achar melhor.',1792351073506:'Vista superior útil mas rótulos da confluência pequenos no painel final.',1792351102084:'Magna e reto rotulados, mas texto pequeno no painel final.',1794790688963:'Atlas segmentado tem origem e sifão, porém rótulos pequenos a390px.',1794790689014:'Vista orbital correta, porém rótulos pequenos no painel final.',1794791914140:'Atlas cervical muito amplo para entradaC6, precisa painel focal.',1795119232254:'Mapa do ciclo quimioterápico não explica ligação DNA e carcinogênese; recusado.'}
for nid,why in recusados.items():
 r.pop(str(nid),None)
 r[str(nid)]={'acao':'sem_figura','campos':{},'midia':{},'motivo':'Busca ampliada realizada; '+why,'busca':'AnKing, Machado, atlas Kenhub e candidatos institucionais comparados; ver pranchas da rodada.','retirado_por_davi':True,'inspecao':'Candidata aberta na prancha390 e recusada pelo principal; figura anterior preservada.'}
r['1795859802155']={'acao':'sem_figura','campos':{},'midia':{},'motivo':'Angiografia disponível mostra ICA/ACA/MCA, mas não demonstra o fluxo colateral cruzado solicitado. Busca não achou painel adequado.','busca':'Machado figura9.1,9.3;atlas Kenhub e AnKing do círculo;Duke.','retirado_por_davi':True,'inspecao':'Comparados painéis de angiografia e atlas; nenhum demonstra direção do fluxo cruzado.'}
im=Image.open(P/'cart-fda-p8.png').convert('RGB');w,h=im.size;im=im.crop((int(w*.25),int(h*.24),int(w*.78),int(h*.9)));name='c0112b-1795223751841-cart-fda.jpg';im.save(D/name,quality=95)
r['1795223751841']={'acao':'trocar','campos':{'Extra':f'<img src="{name}" style="display:block;width:100%;max-width:1000px;height:64vh;object-fit:contain;margin:16px auto">'},'midia':{name:str(D/name)},'fonte':'https://www.fda.gov/media/144835/download?attachment= página9','motivo':'Interação CAR/CD19 com domínio de anticorpo e sinalização intracelular, sem MHC; substitui imagem de recirculação que não mostrava CAR.','troca':True,'inspecao':'PENDENTE: painel recortado final a390px','busca':'AnKing CD19/CAR;NCI domínios;FDA interaçãoCD19. NCI não mostrava alvoCD19.'}
for k,v in r.items():
 if v.get('campos') and k!='1795223751841':v['inspecao']='Prancha final390 aberta pelo principal; vista e relação pertinentes. Altura64vh explícita; não houve inspeção na janela real do estudante.'
(P/'propostas.json').write_text(json.dumps(r,ensure_ascii=False,indent=1))
ns=[1792350078186,1792350081434,1792350090361,1795859801605,1795223751841];sheet=Image.new('RGB',(1200,1320),'#ddd');dr=ImageDraw.Draw(sheet)
for j,nid in enumerate(ns):
 e=r[str(nid)];im=Image.open(next(iter(e['midia'].values())));im=ImageOps.contain(im,(390,620));x=(j%3)*400;y=(j//3)*660;dr.text((x+4,y+5),str(nid),fill='black');sheet.paste(im,(x,y+30))
sheet.save(P/'FINAL-CORRECOES.jpg')
print('Melhoradas',sum(bool(e.get('campos')) for e in r.values()),'retiradas',sum(e.get('retirado_por_davi',False) for e in r.values()))
