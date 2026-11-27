exec((__import__('pathlib').Path(__file__).parent/'preparar.py').read_text())
import sys,numpy as np
sys.path.insert(0,str(P.resolve().parents[1]))
from nebli.kenhub import mascara
# Missing sources: actual clinical picture and hormone localization from lecture.
def pdfclip(path,page,box,out):
 d=pymupdf.open(path);d[page].get_pixmap(matrix=pymupdf.Matrix(2.5,2.5),clip=pymupdf.Rect(*box)).save(P/'img'/out);return out
ped=pdfclip('arquivos-trabalho/deck-aula-uc03-mb44-micoses-cutaneas-v2-2026-10-16/fontes/slides.pdf',17,(18,100,365,408),'nebli-1011-tinea-pedis.png')
imgs(1791626777678,[ped],'Fotografia clínica da lâmina18 de micoses cutâneas, uma foto por vez, sem Sketchy como substituto da lesão.')
gr=pdfclip('arquivos-trabalho/deck-aula-uc03-bm46-eucariotos-i-v2-2026-10-23/fontes/slides.pdf',34,(295,100,775,465),'nebli-1011-receptor-gr.png')
for nid in [1791627550403,1791627550527]:imgs(nid,[gr],'Figura da própria aula35: localização citoplasmática versus nuclear, cortisol ausente/presente.')
# Crop actual puborectalis figure; remove lecture title and margins.
for nid in [1790974694881,1790974695006]:imgs(nid,['nebli-uc08-an02-s19-puborretal.jpeg'])
# CRISPR two-RNA diagram: use the original Cas9 scaffold figure with explicit limitation.
imgs(1791630174420,['05414206798260c55156f352d358eea1.jpg'],'Figura original AnKing1519849576725 do complexo Cas9/guia; conferir que discrimina crRNA e tracrRNA na ampliação.')
# Generic spinal nerve: say why it is mixed, retaining structure name.
for nid in [1792264996814,1792572870664]:
 put(nid,{'Nome PT':'Nervo espinal (misto)','Pergunta':'Após a união das raízes anterior e posterior','Extra':'The short spinal nerve contains both sensory and motor fibers. It forms after dorsal and ventral roots join and then divides into posterior and anterior rami; each ramus remains mixed.'},'Imagem mostra o curto nervo misto, não uma raiz isolada; contexto discrimina o alvo da família.','anatomia-io')
 # regenerate label against exact image, no altered target
 f=fields(nid);im=Image.open(M/re.search('src="([^"]+)"',f['Imagem'])[1]);mask=mascara.regiao(str(M/re.search('src="([^"]+)"',f['Imagem'])[1]));q,b,meta=mascara.overlays(im.size,mask,'Nervo espinal (misto)',cobrir=False)
 for side,data in [('Q',q),('R',b)]:(P/'img'/f'nebli-1011-nervo-{nid}-{side}.png').write_bytes(data)
 put(nid,{'MascaraP':f'<img src="nebli-1011-nervo-{nid}-Q.png">','MascaraR':f'<img src="nebli-1011-nervo-{nid}-R.png">'},'Rótulo desenhado atualizado junto com o campo.','anatomia-io')
# Arachnoid from Machado fig4.3: crop only anatomy, no printed name.
d=pymupdf.open(next(Path('/Users/davisousa/Downloads').glob('*Machado*pdf')));page=d[48];scale=2.4/1.5
# coordinate rectangle measured on machado-48.png (1.5x)
clip=pymupdf.Rect(210/1.5,70/1.5,603/1.5,780/1.5);px=page.get_pixmap(matrix=pymupdf.Matrix(2.4,2.4),clip=clip);name='nebli-1011-aracnoide-machado.png';px.save(P/'img'/name);im=Image.open(P/'img'/name)
# original guide Aracnoide ends on reflected arachnoid at x265,y515; crop origin210,70
point=((265-210)*scale,(515-70)*scale);tail=(330*scale,530*scale)
q,b,meta=mascara.overlays(im.size,np.zeros((im.height,im.width),dtype=bool),'Aracnoide',ponta=point,cauda=tail,cobrir=False)
for side,data in [('Q',q),('R',b)]:(P/'img'/f'nebli-1011-aracnoide-{side}.png').write_bytes(data)
put(1792328884293,{'Nome PT':'Aracnoide','Imagem':f'<img src="{name}">','MascaraP':'<img src="nebli-1011-aracnoide-Q.png">','MascaraR':'<img src="nebli-1011-aracnoide-R.png">','Fonte':'Machado, Neuroanatomia Funcional,3ªed,fig4.3,p40.','Extra':'The arachnoid lies deep to dura. Its trabeculae cross the CSF-filled subarachnoid space toward pia, which adheres to the spinal cord.'},'Substitui figura Kenhub pela figura4.3 do manual como pedido; seta no ponto da linha-guia da aracnoide.','anatomia-io')
extra(1792697133330,'Gracile fibers from the lower body run medially. Above approximately T6, fibers from the upper body join laterally as the cuneate fasciculus. Their separation corresponds to the posterior intermediate sulcus. Funiculus names a region of white matter; a fasciculus is a fiber bundle within it.','Explicação completa preservada antes da retirada por redundância com1792697132505.')
# Azole image: one focal inset, original overview separately available by click.
name=crop('1208651b2b9faf1a6523a710eff3180c.jpg',(425,180,864,560),'nebli-1011-azol-alvo.jpg');imgs(1792170504428,[name],'Recorte do setor ergosterol/14α-desmetilase em vez do panorama comprimido com todos os alvos.')
# Keep useful image contents responsive in all explicit q targets.
for i in R['itens']:
 nid=i['nid']
 if any('imagem'in t for t in i['tipos']) and str(nid)in D:
  s=get(nid,'Extra')
  def normalize(m):
   src=re.search(r'src="([^"]+)"',m[0]);return image(src[1]) if src else m[0]
  put(nid,{'Extra':re.sub(r'<img\b[^>]*>',normalize,s)},'Comando q inclui tamanho: largura responsiva conferida também quando a imagem já existia.','imagem-foco')
# Preserve prior ids for replaced text/IO, annotate explicit retirement reasons.
ret=json.loads((OLD/'retiradas-textos.json').read_text())
for row in ret:
 if row['nid']in N:put(row['nid'],{},row['motivo'],'redundancia');D[str(row['nid'])]['retirar_para']=row['manter']
for row in json.loads((OLD/'duplicatas-io.json').read_text()):
 for nid in row['retirar']:
  if nid in N and row['manter']in N:
   put(nid,{},row['motivo'],'redundancia');D[str(nid)]['retirar_para']=row['manter']
# Liver: five image questions in existing cloze note preserve original two card ids
# and create only the three additional requested views. All five use one atlas field.
# Source image is the book diagram from lecture, cropped; printed labels excluded.
base=Image.open(M/'an11-impressoes.png');base.crop((730,368,1200,650)).save(P/'img/nebli-1011-figado-impressoes-base.png')
# Better exact regional overlays prepared below after inspection; placeholder not marked done.
put(1792713394868,{},'Pedido de cinco IOs: preparar cinco regiões na figura do livro, um alvo por card e mesmos IDs dos dois irmãos já existentes.','anatomia-io')
(P/'propostas.json').write_text(json.dumps(D,ensure_ascii=False,indent=1));(P/'fontes-recortes.json').write_text(json.dumps(refs,ensure_ascii=False,indent=1));print(len(D),'propostas; faltam',[i['nid']for i in R['itens']if str(i['nid'])not in D])
