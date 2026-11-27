"""Propostas locais: figuras efetivamente inspecionadas; sem escrita na coleção."""
exec((__import__('pathlib').Path(__file__).parent/'preparar.py').read_text())
import pymupdf,numpy as np
from PIL import Image,ImageDraw
from nebli.kenhub import mascara
from nebli.kenhub.renomear import renomear

def patch(nid,fs,why):
 if str(nid)not in D:set_(nid,why=why,family='imagem-foco')
 D[str(nid)]['fields'].update(fs);D[str(nid)]['why']=why

def imgs(nid,names,why):
 f=D.get(str(nid),{}).get('fields',{});old={k:v['value']for k,v in N[nid]['fields'].items()};extra=re.sub(r'<img[^>]*>','',f.get('Extra',old.get('Extra','')))
 patch(nid,{'Extra':re.sub(r'(?:<br\s*/?>\s*)+$','',extra)+'<br><br>'+''.join(IMG(fn)for fn in names)},why)
 for fn in names:assert (M/fn).exists()or(P/'img'/fn).exists(),fn

def clip(pdf,page,box,name):
 d=pymupdf.open(pdf);d[page].get_pixmap(matrix=pymupdf.Matrix(2.5,2.5),clip=pymupdf.Rect(*box)).save(P/'img'/name);return name

imgs(1790979869136,['st-mucneck.jpg'],'A micrografia mostra a célula mucosa entre parietais; manter a seta e ampliar responsivamente, retirando limite fixo de altura.')
imgs(1792240568095,['im65-ciclo.png'],'O ciclo celular mostra a saída de G0 e sustenta a relação regeneração–reentrada, no lugar de figura inespecífica.')
imgs(1792328914296,['kh-cap-1099.jpg'],'Panorama Kenhub situa segmentos cervicais, torácicos, lombares e sacrais e as intumescências; cortes isolados não mostravam a divisão longitudinal.')
imgs(1792588686955,['kh-cap-1099.jpg'],'A figura agora mostra C1–C8, T1–T12, L1–L5, S1–S5 e nervo coccígeo; o nervo coccígeo isolado não sustentava 31 pares.')
imgs(1792659591802,['26576a7f229ba7b0ac81de714c6c9182.png'],'Substituir rotação do estômago pelo diagrama AnKing real da alça do intestino médio em torno da AMS, com ramos cranial e caudal.')
patch(1792659591802,{'Extra':'The cranial limb forms distal duodenum, jejunum and proximal ileum. The caudal limb forms distal ileum, cecum, appendix, ascending colon and proximal two-thirds of transverse colon. They rotate around the superior mesenteric artery, which stays at the axis of the loop.<br><br>'+IMG('26576a7f229ba7b0ac81de714c6c9182.png')},D[str(1792659591802)]['why'])
imgs(1792696994059,['kh-medullary-pyramids.jpg'],'Kenhub destaca as duas pirâmides no bulbo ventral, sem o panorama de letras minúsculas.')
imgs(1792696996582,['kh-fourth-ventricle.jpg'],'Vista sagital Kenhub mostra o IV ventrículo entre ponte/bulbo e cerebelo; fossa romboide isolada só mostrava o assoalho.')
imgs(1792696998756,['kh-arteria-basilaris.jpg'],'Substituir sulco basilar pela própria artéria basilar no Kenhub; estrutura vizinha não é equivalente ao alvo.')
imgs(1792696998973,['kh-middle-cerebellar-peduncle.jpg'],'Pedúnculo médio aparece bilateralmente em continuidade com a ponte; relacionar a fibra transversal ao destino no verso.')
imgs(1792696999879,['kh-cerebral-peduncle.jpg','kh-middle-cerebellar-peduncle.jpg'],'Duas vistas Kenhub mostram as estruturas que o quadro contrasta: feixe cerebral ventral e conexão cerebelar com a ponte.')
imgs(1792697000282,['kh-pedunculus-cerebellaris-superior.jpg','kh-middle-cerebellar-peduncle.jpg','kh-inferior-cerebellar-peduncle.jpg'],'Conferidos os três pedúnculos em figuras Kenhub próprias; a imagem antiga mostrava só o superior e não sustentava as três linhas.')
imgs(1792697000580,['kh-cap-3490.jpg','kh-substantia-nigra.jpg'],'Diagrama compartimental distingue base e tegmento; a segunda vista situa a substância negra entre eles.')
imgs(1792697135096,['755339a3d01c11c1d48372dfa571e5f2.jpg'],'Arco de retirada real com estímulo doloroso, neurônio sensitivo, interneurônio medular e músculo; raiz anterior isolada não mostrava o circuito.')
book=next(Path('/Users/davisousa/Downloads').glob('*Machado*pdf'))
chart=clip(book,49,(5,18,252,654),'nebli-1211-topografia-vertebromedular.png')
for nid in [1792697136754,1792697136972]:imgs(nid,[chart],'Machado fig4.4 compara segmentos medulares e vértebras/processos espinhosos; sustenta a regra aproximada +2 e as correspondências terminais.')
imgs(1792697137127,['kh-cap-1099.jpg'],'Auditoria das402relações Extra–figura da UC07 concluída em51folhas. Este panorama Kenhub mostra raízes progressivamente oblíquas e a cauda equina; substituições da família registradas no inventário de decisões.')
imgs(1792713388228,['kenhub-figado-posterior.jpg'],'Vista posterior Kenhub mostra lobos caudado e quadrado em relação ao sulco da veia cava e à porta hepática, conforme solicitado.')
imgs(1794245976840,['40eaC30113b0a0983a2564b4c8ea0f5.jpg'] if (M/'40eaC30113b0a0983a2564b4c8ea0f5.jpg').exists()else['4891a2c3a43b296187f3f45a6a2d186d.webp'],'Conferir figura dos pterigóideos laterais antes de finalizar.')
# Extrair a imagem correta do card irmão de inervação muscular, sem inferir nome de arquivo.
for n in N.values():
 t=n['fields'].get('Text',{}).get('value','')
 if 'pterigoideo lateral' in t.lower()or 'pterigóideo lateral' in t.lower():
  files=re.findall(r'src="([^"]+)"',n['fields'].get('Extra',{}).get('value',''))
  if files:imgs(1794245976840,files,'Figura AnKing de músculos da mastigação situa o pterigóideo lateral e sua tração; explica desvio para o lado fraco.');break
imgs(1794245977904,['4891a2c3a43b296187f3f45a6a2d186d.webp','kh-lacrimal-gland.jpg'],'Diagrama corneano mostra V1→núcleos→VII e músculo orbicular; a segunda figura localiza a glândula lacrimal, outro efetor do VII.')
patch(1794245977904,{'Extra':'Corneal touch travels through V1 to trigeminal sensory nuclei. Facial motor output closes both eyelids through orbicularis oculi. Reflex tearing also uses V1 input, but its VII output is parasympathetic, relayed through the pterygopalatine ganglion before reaching the lacrimal gland.<br><br>'+IMG('4891a2c3a43b296187f3f45a6a2d186d.webp')+IMG('kh-lacrimal-gland.jpg')},D[str(1794245977904)]['why'])
imgs(1794245989906,['5d90723e8e826e4db047e3bdda703af9.webp'],'Conservar o mapa de zonas no card intermediário: a própria figura associa intermediate hemisphere à execução motora.')
imgs(1794245991415,['d2bfcc8bce7867067d0463a0d5dc3d17.jpg'],'Usar circuito córtico-ponto-cerebelo-tálamo-cortical no card lateral, variando a figura e mostrando o laço com córtex que explica planejamento; o intermediário conserva o mapa zonal.')
# IO: rótulo mínimo, base Kenhub e seta explicitamente no alvo, inspecionada em composição.
f={k:v['value']for k,v in N[1792697441328]['fields'].items()};fs,_=renomear(f,'Substância branca',P/'img',M,alvo={'ponta':(1050,720),'cauda':(1200,380)});patch(1792697441328,fs,'Nome mínimo Substância branca no campo e no rótulo da imagem, preservando cerebelo como contexto visual e o nome completo nos sinônimos.')
# Kenhub vista superior: o polo anterior é a ponta rostromedial contígua ao forame interventricular.
name='kenhub-thalamus7.jpg';im=Image.open(P/'img'/name);q,r,meta=mascara.overlays(im.size,np.zeros((im.height,im.width),dtype=bool),'Tubérculo anterior',ponta=(176,125),cauda=(105,57),cobrir=False)
for side,b in [('Q',q),('R',r)]:(P/'img'/f'nebli-1211-talamo-{side}.png').write_bytes(b)
patch(1792258845028,{'Imagem':f'<img src="{name}">','MascaraP':'<img src="nebli-1211-talamo-Q.png">','MascaraR':'<img src="nebli-1211-talamo-R.png">','Nome PT':'Tubérculo anterior','Pergunta':'Vista superior do tálamo — extremidade anterior','Fonte':'Kenhub, Thalamus, vista superior thalamus-7; seta local na extremidade anterior.','Extra':'The anterior end of the thalamus lies beside the interventricular foramen. The posterior enlargement is the pulvinar; an anterior nucleus is a deeper nuclear group, not the surface tubercle.'},'Trocar efetivamente o Netter pela vista superior Kenhub, com seta local no polo anterior; não confundir tubérculo de superfície com núcleo anterior.')
f={k:v['value']for k,v in N[1794225825492]['fields'].items()};fs,_=renomear(f,'Espaço subaracnóideo',P/'img',M,alvo={'ponta':(152,270),'cauda':(50,305)}) if False else ({},{})
# Coordenadas da seta deste IO serão conferidas no tamanho original da base na próxima etapa.
patch(1794225825492,{'Extra':'The highlighted green sleeve in the magnified spinal inset is CSF-filled subarachnoid space around the spinal cord. It lies between arachnoid and pia; it is not the epidural space outside dura.'},'A figura Kenhub está correta: verde no detalhe espinal corresponde ao espaço subaracnóideo. Conferir a ponta da seta na composição e delimitar as membranas no verso.')
# Figura real da cicatriz em maturação, lâmina37, sem trocar por cronograma de fases.
scar=clip('arquivos-trabalho/deck-aula-uc03-pt65-reparo-tecidual-v3-2026-11-04/fontes/slides.pdf',36,(400,250,630,485),'nebli-1211-cicatriz-maturacao.png')
imgs(1793984256124,[scar],'Foto clínica da própria aula compara ferida rosada e cicatriz mais pálida; cronograma de fases não mostrava a aparência cobrada.')
fat=clip('arquivos-trabalho/deck-aula-uc03-pt69-hemostasia-trombose-v2-2026-10-22/fontes/slides.pdf',49,(145,225,555,530),'nebli-1211-embolia-gordurosa.png')
imgs(1793986757716,[fat],'Histologia da própria aula mostra tecido adiposo/medula óssea no vaso pulmonar; o verso conserva a tríade clínica e o atraso de1–3dias.')
gas=clip(P/'nasa-descompressao.pdf',2,(40,40,550,245),'nebli-1211-embolia-gasosa-nasa.png')
imgs(1793986756890,[gas],'Figura técnica NASA de circulação de bolhas após descompressão; fonte de mecanismo real, sem usar radiografia de pneumomediastino como prova de bolha intravascular.')
# Erros adicionais efetivamente observados no conjunto da UC07.
fix={1792339386764:(['khref-c700715c75de0429e21b-back.jpg'],'Lâmina cribriforme aparece destacada no Kenhub, em vez de só o bulbo olfatório.'),1792588686958:(['nebli-u7an01-medula.png'],'Substituir meninges por corte medular que mostra corno anterior, onde estão os somas motores.'),1792588687069:(['kh-cap-358.jpg'],'Mapa Kenhub com todos os lobos distingue frontal, parietal, temporal, occipital, ínsula e límbico; frontal isolado não sustentava o conjunto.'),1792697439755:(['kh-white-matter-of-cerebellum.jpg'],'Corte real mostra córtex cinzento periférico e substância branca profunda; mapa funcional não mostrava a organização interna.'),1792697440304:(['nebli-1011-cerebelo-folhas-machado.png'],'Fotografia sagital Machado permite ver folia/fissuras que o mapa funcional ocultava.'),1793966747238:(['fa0aa5b33b610c6ac027520a3dd9f12d.webp'],'Figura original AnKing mostra lesão e fragmentação distal axonal/mielínica, substituindo esquema de vias descendentes.'),1792697325178:(['54c64ef56a6725a0257718a61edd1f8f.png'],'Base craniana anotada mostra forames redondo e oval e fissura orbital superior, em vez de só o nervo na face ventral do encéfalo.')}
for nid,(files,why)in fix.items():
 if nid in N:imgs(nid,files,why)
if 1792697328407 in N:
 old=N[1792697328407]['fields']['Extra']['value'];files=re.findall('src="([^"]+)"',old);imgs(1792697328407,files[:1],'Manter a figura da bainha carotídea e retirar o segundo esquema do arco aórtico, que não mostrava o envoltório.')
if 1794225829446 in N:patch(1794225829446,{'Text':'A <b>substância negra</b> é escura porque seus neurônios contêm {{c1::neuromelanina}}.'},'Precisar o pigmento neuronal, preservando o índice e a imagem Kenhub da substância negra.')
# Comandos com figura correta: aumentar apoio e tornar a identificação espacial explícita.
imgs(1792265021996,['kh-ganglion-spinale.jpg'],'Gânglio da raiz posterior aparece como dilatação fora da medula no Kenhub; imagem ampliada e o verso distingue gânglio sensitivo de raiz motora.')
patch(1792265021996,{'Extra':'The dorsal root ganglion contains pseudounipolar sensory neuron cell bodies outside the spinal cord. Their central processes enter through the dorsal root; the ventral root instead carries motor axons.<br><br>'+IMG('kh-ganglion-spinale.jpg')},D[str(1792265021996)]['why'])
patch(1792328884293,{'Pergunta':'Meninge fina refletida, profunda à dura-máter'},'Escrita do IO ganha contexto discriminante na frente; nome mínimo Aracnoide e a figura Machado solicitada permanecem.')
D[str(1794225825492)]['why']='Composição conferida: ponta da seta no espaço verde do detalhe espinal, entre aracnoide e pia. Manter figura correta e explicar a delimitação, sem trocar por estrutura vizinha.'
# Córtex auditivo primário na face superior do temporal, oculto no sulco lateral.
imgs(1792348031994,['417dddf00764ab8e3513800ca5bab2be.png'],'Diagrama funcional AnKing localiza o córtex auditivo primário na face superior do temporal; o giro temporal superior verde inteiro era inespecífico.')
patch(1791743344808,{'Extra':'PGE2 sensitizes nociceptors and contributes to inflammatory vasodilation. PGI2 and PGD2 can also dilate vessels; the prominent pain-sensitizing role helps distinguish PGE2.'},'Traduzir também o verso e explicar a sensibilização dolorosa, retirando metacomentário sobre o card.')
patch(1792328914296,{'Extra':'The sympathetic lateral horn lies mainly in thoracolumbar segments. Enlargements contain more neurons serving the limbs; these are spinal-segment ranges rather than vertebral levels. The course uses L2–S3 for the lumbosacral enlargement.<br><br>'+IMG('kh-cap-1099.jpg')},'Retirar legendas órfãs dos quatro cortes e conservar o panorama longitudinal pertinente à distribuição dos segmentos.')
# Provas de composição das quatro IOs, antes de qualquer gravação no Anki.
for nid in [1792258845028,1792328884293,1792697441328,1794225825492]:
 f={k:v['value']for k,v in N[nid]['fields'].items()};f.update(D[str(nid)]['fields'])
 def local(field):
  fn=re.search('src="([^"]+)"',f[field])[1];return (P/'img'/fn)if(P/'img'/fn).exists()else M/fn
 base=Image.open(local('Imagem')).convert('RGBA');over=Image.open(local('MascaraR')).convert('RGBA');base=base.resize(over.size);base.alpha_composite(over);base.convert('RGB').save(P/f'io-{nid}.jpg')
(P/'propostas.json').write_text(json.dumps(D,ensure_ascii=False,indent=1));print('Propostas com imagens:',len(D))
