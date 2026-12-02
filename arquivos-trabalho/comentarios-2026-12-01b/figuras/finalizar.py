import json,re,shutil
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
P=Path(__file__).resolve().parent;R=P.parent
M=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
D=Path('/Users/davisousa/NEBLI-privado/comentarios-20261201b-figuras');D.mkdir(parents=True,exist_ok=True)
out={};panels=[]
def add(nid,file,box,why,source=None):
 path=Path(file);path=path if path.is_absolute() else (P/path if (P/path).exists() else M/path)
 im=Image.open(path).convert('RGB');w,h=im.size
 if box:im=im.crop(tuple(int(v*s) for v,s in zip(box,(w,h,w,h))))
 name=f'c0112b-{nid}-visual.jpg';dst=D/name;im.save(dst,quality=95)
 out[str(nid)]={'acao':'trocar','campos':{'Extra':f'<img src="{name}" style="display:block;width:100%;max-width:1000px;height:64vh;object-fit:contain;margin:16px auto">'},'midia':{name:str(dst)},'motivo':why,'fonte':source or str(path),'busca':'Mídia AnKing por significado; Machado vascularização; atlas Kenhub; atlas institucional Duke; melhores candidatas comparadas em pranchas.','inspecao':'PENDENTE: abrir prancha final e painéis a390px','troca':True,'layout_alterado':True}
 panels.append((nid,im))
add(1792350078186,'duke-arterias.jpg',(.51,0,1,.90),'Vista medial de Duke mostra ACA sobre face medial motora/sensitiva e distingue PCA posteriormente.','https://brain.oit.duke.edu/siteParts/images/fig2-8_2015.jpg')
add(1792350080085,'khatlas-68-en.jpg',None,'Atlas rotulado mostra ramo pericaloso contornando corpo caloso, alvo específico da nova frente.')
add(1792350080685,'crop-machado96-30.png',None,'Machado figura9.4 compara artérias sobre face medial, cobrindo frontal/parietal sem repetir o mapa de territórios.')
add(1792350081434,'duke-veias.jpg',(0,0,.51,.91),'Esquema cervical mostra entradas carotídea e vertebral como sistemas distintos de suprimento.','https://brain.oit.duke.edu/siteParts/images/fig2-14_2015.jpg')
add(1792350084809,'crop-machado96-535.png',None,'Machado figura9.5 mostra ramos da MCA sobre superfície lateral temporal e frontal.')
add(1792350090059,'khatlas-74-en.jpg',None,'Vista inferior rotulada mostra término da basilar e origem bilateral das cerebrais posteriores.')
add(1792350090361,'d86285e8275a2fe5ca9f7b737eb18b17.png',(.43,.05,1,.49),'Vista medial Duke associa posterior ao occipital, sem figura-base do Kenhub repetida.','https://brain.oit.duke.edu/siteParts/images/fig2-8_2015.jpg')
add(1792351061107,'kh-superior-cerebral-veins.jpg',None,'Vista medial focal destaca veias cerebrais superiores e chegada ao sagital superior; ampliação responsiva substitui tamanho de arquivo.')
add(1792351067555,'kh-sinus-transversus.jpg',None,'Vista lateral com transverso destacado permite seguir a curva até sigmoide, usando64vh explícitos.')
add(1792351073506,'khatlas-516-en.jpg',None,'Vista superior da cavidade craniana rotula confluência, transversos e sigmoides e mostra bifurcação lateral.')
add(1792351102084,'khatlas-3030-en.jpg',None,'Atlas nomeia veia cerebral magna e seio reto juntos; corrige figura que não mostrava a sequência principal.')
add(1792588687092,'3deb1b36a3d35187ec6a764242d9f6c1.png',None,'Esquema AnKing rotula carótida interna e dois ramos terminais em vista inferior simples.')
add(1792588687095,'kh-arteria-labyrinthi.jpg',(.15,.27,.83,.77),'Recorte focal da base mostra artéria labiríntica em verde junto aos nervos que entram no meato acústico; sem mapa de corpo inteiro.')
add(1792696998605,'coment2011-ponte-trigemeo-921.jpg',None,'Painel rotulado já mostra raiz trigeminal e transição lateral da ponte; altura explícita aumenta visibilidade no zoom60%.')
add(1794421452409,'crop-machado94-685.png',None,'Angio-RM do Machado varia representação e rotula vertebrais, basilar e ramos posteriores.')
add(1794421452477,'516895553e7386b998c5aa34251452a6.png',None,'Corte axial AnKing situa território profundo MCA e braços da cápsula interna, metade exata da relação cobrada.')
add(1794421452605,'d86285e8275a2fe5ca9f7b737eb18b17.png',None,'Mapa AnKing de três vistas compara os três territórios corticais, apropriado ao organizador.')
add(1794500219980,'fi12-duodeno.png',None,'Figura da aula mostra alcalinização do quimo e chegada de sucos biliar/pancreático; conserva relação pertinente e corrige altura.')
add(1794790688963,'khatlas-2010-en.jpg',None,'Atlas segmentado mostra carótida cervical sem ramos e curvatura intracraniana com sifão em contexto ósseo.')
add(1794790689014,'khatlas-729-en.jpg',None,'Vista da órbita mostra ramo oftálmico da carótida chegando ao olho, diferente da figura cervical.')
add(1794790689063,'duke-arterias2.jpg',(0,0,.67,1),'Corte institucional Duke nomeia ICA, ACA e MCA e seus percursos na base, sem reutilizar o atlas do trajeto cervical.','https://brain.oit.duke.edu/siteParts/images/fig2-9_2015.jpg')
add(1794791914140,'khatlas-2014-en.jpg',None,'Atlas rotulado mostra subclávia, segmentos cervicais da vertebral e entrada na base, em vez de card sem figura.')
add(1795119232254,'a3163f1abc744e4c698514e7c013ed3e.webp',None,'AnKing diferencia alquilantes ativos em todo ciclo; figura anterior genérica de adutos substituída por mapa de alvos. Não demonstra ligação química específica; limitação registrada.')
add(1795688939634,'nebli-uc08-an14-p10t.png',(.24,0,1,1),'Peça real da aula rotula nervo esplâncnico maior e gânglios simpáticos; varia esquema Moore para cadáver focal.')
add(1795859801605,'machado93.png',(0,0,1,.92),'Machado figura9.2 mostra cerebral média saindo lateralmente do anel, com ramos do círculo em vista inferior.')
add(1795859802155,'crop-machado92-550.png',None,'Angiografia carotídea real com ramos ACA/MCA oferece contraste com diagramas; não demonstra sozinha colateral cruzada, por isso é candidata recusada para este alvo.')
# A última candidata não mostra fluxo cruzado: conservar pendência, não forçar figura temática.
out.pop('1795859802155');panels=[x for x in panels if x[0]!=1795859802155]
# CAR: extrair figura real da apresentação FDA.
import fitz
doc=fitz.open(P/'cart-fda.pdf');page=doc[8];pix=page.get_pixmap(matrix=fitz.Matrix(2,2));pix.save(str(P/'cart-fda-p8.png'))
(P/'propostas.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
for b in range(0,len(panels),6):
 batch=panels[b:b+6];sheet=Image.new('RGB',(1200,660*((len(batch)+2)//3)), '#dddddd');dr=ImageDraw.Draw(sheet)
 for j,(nid,im) in enumerate(batch):
  x=(j%3)*400;y=(j//3)*660;dr.text((x+5,y+5),str(nid),fill='black');v=ImageOps.contain(im,(390,620));sheet.paste(v,(x+(400-v.width)//2,y+30))
 sheet.save(P/f'FINAL-{b//6}.jpg',quality=92)
print(len(out),'painéis em pranchas390; CAR ainda inspecionar')
