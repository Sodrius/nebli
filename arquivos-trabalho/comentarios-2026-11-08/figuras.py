import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import fitz
C=Path(__file__).parent;I=C/'img';M=Path((C/'media-path.txt').read_text());S=json.loads((C/'slides-textos.json').read_text());manifest=json.loads((C/'fontes-figuras.json').read_text())
def crop(name,path,box):
    im=Image.open(path);w,h=im.size;r=tuple(round(a*b)for a,b in zip(box,(w,h,w,h)));im.crop(r).save(I/name);manifest[name]={'source':str(path),'box_fraction':box}
def page(name,key,num,box):
    d=fitz.open(S[key]['path']);p=d[num-1];r=fitz.Rect([box[0]*p.rect.width,box[1]*p.rect.height,box[2]*p.rect.width,box[3]*p.rect.height]);p.get_pixmap(matrix=fitz.Matrix(3,3),clip=r).save(I/name);manifest[name]={'pdf':S[key]['path'],'page':num,'box_fraction':box}
crop('nebli-0811-mucosa.png',I/'nebli-0811-mucosa-base.jpg',(.34,0,.663,1))
crop('nebli-0811-amilase-estomago.png',M/'nebli-uc08-fi05-s04.png',(0,.10,.35,1))
crop('nebli-0811-criptococo-capsula.png',M/'nebli-0511-mb50-p143.png',(.08,.34,.49,.74))
crop('nebli-0811-opsonizacao.png',M/'3ed119296fde59d4589d5fecc6904d56.webp',(.075,.53,.615,.86))
crop('nebli-0811-eosinofilo-efeitos.png',C/'slides-preview/im64-70.png',(.135,.68,.695,.89))
crop('nebli-0811-mastocito-efeitos.png',C/'slides-preview/im64-70.png',(.135,.10,.695,.68))
crop('nebli-0811-ebv-persistencia.png',M/'mb59-ebv-latencia.png',(.61,0,1,1))
crop('nebli-0811-glandula-istmo.png',M/'nebli-0411-bt03-29.png',(.5,.15,.97,.94))
crop('nebli-0811-integrinas.png',M/'im65-integrinas.png',(.24,0,.87,1))
page('nebli-0811-desgranulacao.png','im64',59,(.02,.01,.98,.96))
page('nebli-0811-reacoes-tempo.png','rd56',75,(.055,.28,.97,.45))
page('nebli-0811-polio-rino.png','mb59',50,(.06,.15,.96,.94))
Image.open(M/'kh-meninges.jpg').save(I/'nebli-0811-meninges-fungos.png');manifest['nebli-0811-meninges-fungos.png']={'source':'kh-meninges.jpg','purpose':'anatomia das membranas, não foto de infecção'}
Image.open(M/'kh-anterior-root-of-spinal-nerve.jpg').save(I/'nebli-0811-raizes-kenhub.jpg');manifest['nebli-0811-raizes-kenhub.jpg']={'source':'kh-anterior-root-of-spinal-nerve.jpg'}
Image.open(M/'171e57d74985ce1440f8bf44f11dca1e.webp').save(I/'nebli-0811-granuloma-gigante.png');manifest['nebli-0811-granuloma-gigante.png']={'source':'171e57d74985ce1440f8bf44f11dca1e.webp','nid':1791716425027}
# Retain the existing arrow and identification label, adding the requested functional synonym.
im=Image.open(M/'u7-kh-sensory-neuron-R8.png').convert('RGBA');bb=im.getbbox();dr=ImageDraw.Draw(im);font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',22);text='Aferente';tb=dr.textbbox((0,0),text,font=font);w=tb[2]-tb[0];x=(bb[0]+bb[2]-w)//2;y=min(im.height-34,bb[3]+5);dr.rectangle((x-6,y-3,x+w+6,y+28),fill='white');dr.text((x,y),text,fill='black',font=font);im.save(I/'nebli-0811-sensitivo-rotulo.png');manifest['nebli-0811-sensitivo-rotulo.png']={'source':'u7-kh-sensory-neuron-R8.png','change':'Aferente abaixo do nome, seta preservada'}
# Reflow the existing four-panel hypersensitivity diagram into two full-width rows.
source=Image.open(M/'im64-gell-slide2.png').convert('RGB');w,h=source.size;dest=Image.new('RGB',(w,h),'white');dest.paste(source,(0,0));dest.save(I/'nebli-0811-hipersensibilidades.png');manifest['nebli-0811-hipersensibilidades.png']={'source':'im64-gell-slide2.png','change':'largura responsiva, sem deformar os quatro painéis'}
# The original lecture has real clinical/histological panels; compose only existing images.
p=next(Path('arquivos-trabalho').glob('*mb48*v2*/fontes/slides.pdf'));d=fitz.open(p)
panels=[]
for num,box,label in [(15,(.26,.15,.73,.88),'Sporotrichosis: lymphatic nodules'),(32,(.12,.20,.80,.82),'Chromoblastomycosis: muriform cells'),(36,(.53,.57,.78,.85),'Eumycetoma: fungal grains'),(42,(.59,.34,.83,.81),'Lobomycosis: chained yeasts')]:
    pg=d[num-1];r=fitz.Rect(box[0]*pg.rect.width,box[1]*pg.rect.height,box[2]*pg.rect.width,box[3]*pg.rect.height);name=f'nebli-0811-subcut-{num}.png';pg.get_pixmap(matrix=fitz.Matrix(4,4),clip=r).save(I/name);manifest[name]={'pdf':str(p),'page':num,'box_fraction':box};panels.append((I/name,label))
panels.append((I/'nebli-0811-phaeo.jpg','Phaeohyphomycosis: pigmented hyphae'))
out=Image.new('RGB',(1100,1710),'white');dr=ImageDraw.Draw(out);font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',23)
for j,(path,label)in enumerate(panels):
    pic=Image.open(path).convert('RGB');pic.thumbnail((530,510));x=j%2*550;y=j//2*570;out.paste(pic,(x+(530-pic.width)//2,y+40));dr.text((x+8,y+8),label,font=font,fill='black')
out.save(I/'nebli-0811-subcut-formas.png');manifest['nebli-0811-subcut-formas.png']={'panels':[{'source':str(p),'label':s}for p,s in panels]}
# Use the actual ELISA diagram from AnKing for the biological detection axis.
ns=json.loads((C/'familias-notas.json').read_text());n=next(n for n in ns if n['noteId']==1793199679755)
import re
imgs=re.findall('<img[^>]+src="([^"]+)"',n['fields']['Extra']['value']);print('ELISA candidates',imgs)
if imgs:Image.open(M/imgs[0]).save(I/'nebli-0811-diagnostico-viral.png');manifest['nebli-0811-diagnostico-viral.png']={'source':imgs[0],'nid':1793199679755}
manifest.update({'nebli-0811-cd8-dimeros.jpg':{'url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC3461395/','figure':2},'nebli-0811-mucosa-base.jpg':{'url':'https://digitalhistology.org/organs-systems/digestive/oral-cavity/oral-mucosa/oral-mucosa-1/'},'nebli-0811-memoria-t.png':{'url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC5863745/','figure':2},'nebli-0811-ciclo-viral.png':{'url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC7158286/','figure':'3.1'},'nebli-0811-phaeo.jpg':{'url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC3793363/','figure':1}})
(C/'fontes-figuras.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=1));print(len(manifest),'fontes registradas')
