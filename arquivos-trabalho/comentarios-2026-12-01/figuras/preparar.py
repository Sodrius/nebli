from pathlib import Path
from PIL import Image,ImageDraw
import json,re
P=Path('arquivos-trabalho/comentarios-2026-12-01/figuras');O=P/'img';O.mkdir(exist_ok=True)
M=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'; R={str(i['nid']):i for i in json.load(open(P.parent/'RODADA.json'))['itens']}
pro={}
def crop(nid,src,box,motivo,fonte=None,acao='trocar',remove=None):
 im=Image.open(src if isinstance(src,Path) else M/src).convert('RGB');w,h=im.size
 if box:im=im.crop(tuple(round(x*y) for x,y in zip(box,[w,h,w,h])))
 n=f'c0112-{nid}-focal.jpg';im.save(O/n,quality=96)
 old=R[str(nid)]['antes_campos']['Extra']; html=f'<img src="{n}" style="display:block;width:100%;max-width:950px;height:auto;margin:16px auto">'
 if acao=='acrescentar':new=old+'<br><br>'+html
 elif remove:new=old.replace(remove,html)
 else:new=re.sub(r'<img\b[^>]*>', '',old)+'<br><br>'+html
 pro[str(nid)]={'acao':acao,'campos':{'Extra':new},'midia':{n:str((O/n).resolve())},'evidencia':motivo,'fonte':fonte or str(src),'busca':'AnKing e referências: consultas em busca.json; figura escolhida após inspeção do alvo.','inspecao':'recorte final em prancha-finais.jpg','troca':True}
 return n
crop(1791000310976,'28f38c4892f40525fdb651ffa8badb2d.png',(0,0,1,.53),'O painel superior preserva SGLT1, Na+/K+-ATPase basolateral e a saída de glicose; elimina frutose e galactose que desviavam do gradiente.','AnKing 1482115445612 Extra; painel glicose')
crop(1791023296792,'paste-4c36c4e5cc0750432e528e3ffa6f5b255c18d248.jpg',(.025,.36,.60,.655),'A micrografia do painel C mostra o glicocálix como faixa apical acima das microvilosidades, diferente da imagem antiga do corpo do enterócito.','Junqueira fig4-8C, acervo Histology 1701112316919')
crop(1791052036733,'nebli-moore-fig-6-56.png',(.035,.35,.80,.98),'Recorte inferior amplia a camada circular e o esfíncter anal interno com o rótulo correspondente, retirando vasos ilíacos sem relação com o alvo.','Moore fig6-56')
crop(1791625430082,'nebli-cd40-macrofago-abbas-20261026.jpeg',(0,0,1,.53),'Remove a tabela inferior e amplia a interação CD40L do linfócito com CD40 no macrófago, junto de suas consequências.','Abbas painel A existente')
crop(1791630907168,'d6c6832b4edbab2d589626d619549067.jpg',(.25,.10,.85,.90),'Micrografia real focal mostra brotamentos e constrições entre células alongadas formando pseudohifas; substitui ausência de figura.','AnKing 1500234149130 Extra')
crop(1792173500395,'mb43-micelio-v2.png',(.08,.04,.94,.96),'Recorte remove borda da lâmina e concentra a hifa vegetativa com o eixo aéreo e esporângio; rótulos ficam maiores na largura móvel.','Lâmina MB43 existente')
crop(1792697326126,'The-Cutaneous-or-Sensory-Distribution-to-the-Head-and-Neck.jpg',None,'A primeira imagem do trigêmeo apenas marcava o tronco verde sem discriminar as três divisões; permanece o mapa com V1/V2/V3 nomeados e territórios separados.','Mapa de distribuição cutânea existente')
# Livro Robbins: figura própria da seleção clonal, sem legenda editorial.
crop(1795223743893,P/'robbins299.png',(.05,.07,.95,.39),'O diagrama de progressão tumoral mostra variantes que desaparecem e subclones sobreviventes que se expandem; representa a seleção pedida pela lacuna.','Robbins fig7-24, página impressa279 (PDF299 zero-based)')
# reflexo intramural: apenas o painel da parede, sem doença ou tronco encefálico
crop(1795688932384,'nebli-uc08-fi08-p03f.png',(0,.04,.67,.57),'O painel esquerdo mostra estímulo mecânico, neurônio sensorial e ramos excitatório/inibitório dentro da parede; retira texto de Chagas e reflexo longo.','Lâmina Fisiologia08 painel de reflexo curto')
# perspectiva focal do ramo hepático mantendo a marca do atlas inteiro (mídia Kenhub privada)
crop(1795688939011,'khatlas-609-en.jpg',None,'Atlas rotulado da inervação do intestino identifica ramo hepático e tronco vagal anterior no próprio abdome, com a relação ao fígado visível.','Kenhub atlas609')
crop(1795859796780,'khatlas-609-en.jpg',None,'Atlas identifica gânglios celíacos, aorticorrenais e mesentérico superior na raiz dos vasos; imagem serve à posição dos gânglios, sem inventar esquema.','Kenhub atlas609')
crop(1795859799569,'khatlas-394-en.jpg',None,'Atlas da pelve identifica plexo hipogástrico superior, nervos hipogástricos e esplâncnicos pélvicos ao redor do reto; fornece o trajeto cobrado.','Kenhub atlas394')
json.dump(pro,open(P/'propostas.json','w'),ensure_ascii=False,indent=2)
names=[next(iter(v['midia'])) for v in pro.values()]
for off in range(0,len(names),6):
 s=Image.new('RGB',(1200,1500),'#ddd');d=ImageDraw.Draw(s)
 for j,n in enumerate(names[off:off+6]):
  im=Image.open(O/n);im.thumbnail((590,460));x=j%2*600;y=j//2*500;s.paste(im,(x+(590-im.width)//2,y+30));d.text((x+4,y+4),n,fill='black')
 s.save(P/f'finais{off//6}.jpg')
print(len(pro))
