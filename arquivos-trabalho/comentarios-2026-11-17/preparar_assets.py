"""Recortes e máscaras locais; nenhuma escrita na coleção."""
import json, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

R=Path(__file__).resolve().parent
M=Path('/Users/davisousa/Library/Application Support/Anki2/User 1/collection.media')
I=R/'img'; I.mkdir(exist_ok=True)
FONT='/System/Library/Fonts/Supplemental/Arial.ttf'
REG=[]

def crop(src, name, box):
    path=I/src if (I/src).exists() else M/src
    im=Image.open(path).convert('RGB'); w,h=im.size
    px=tuple(round(x*(w if j%2==0 else h)) for j,x in enumerate(box))
    im.crop(px).save(I/name)
    REG.append(dict(arquivo=name, origem=str(path), recorte=px, tamanho=Image.open(I/name).size))
    return name

crop('coment1711-mb39-p25.png','coment1711-barreira.png',(.468,.24,.968,.709))
crop('coment1711-mb39-p39.png','coment1711-higiene.png',(.04,.012,.97,.993))
crop('88e6f391ba20815528648cf0741def8d.webp','coment1711-acino.png',(.008,.052,.99,.672))
crop('7622bdccaa72d53bb3fae2ccf397d414.webp','coment1711-serosa.png',(.025,.37,.93,.855))
crop('nebli-0411-mb48-35.png','coment1711-micetoma.png',(.520,.260,.690,.468))
crop('nebli-uc08-fi06-p04f.png','coment1711-somatostatina.png',(.08,.20,.94,.88))
crop('67b38361dac283741647b3565f25f20f.jpg','coment1711-esplenorrenal.png',(.0,.0,1,.91))
crop('a10fc17517aad74736e4bb8bd3204683.webp','coment1711-foliculo.png',(.025,.055,.985,.865))
crop('bd7599533e7dd0b78fdb602cb7176044.jpg','coment1711-plaqueta.png',(.48,.0,1,1))
crop('nebli-1211-topografia-vertebromedular.png','coment1711-medula-lombossacral.png',(.05,.50,.98,1))
crop('nebli-uc08-an13-fig15-recessos.png','coment1711-bolsa-recessos.png',(.0,.0,.94,.98))
crop('nebli-uc08-an13-fig19-subida.png','coment1711-drenagem-subida.png',(.04,.035,.96,.94))
crop('nebli-uc08-an13-fig18-drenagem.png','coment1711-drenagem-inferior.png',(.015,.005,.99,.99))
crop('4c4240e176397786adeee7e022be7839.jpg','coment1711-seio-reto.png',(.1,.0,.98,.86))
crop('nebli-uc08-an13-cadaver-pregas.png','coment1711-pregas.png',(.0,.0,1,.88))
crop('nebli-uc08-an13-cadaver-anel-inguinal.png','coment1711-fossas.png',(.0,.0,1,.89))
crop('u7-netter-lateral-muscular-ramus.jpg','coment1711-ramo-lateral.jpg',(.19,.19,.998,.62))

def masks(stem,size,start,end,label,where):
    for state in ['Q','R']:
        im=Image.new('RGBA',size,(0,0,0,0));d=ImageDraw.Draw(im)
        dx=end[0]-start[0];dy=end[1]-start[1];a=math.atan2(dy,dx)
        d.line([start,end],fill='#e12626',width=6)
        head=[end,(end[0]-23*math.cos(a-.43),end[1]-23*math.sin(a-.43)),(end[0]-23*math.cos(a+.43),end[1]-23*math.sin(a+.43))]
        d.polygon(head,fill='#e12626')
        if state=='R':
            font=ImageFont.truetype(FONT,48); bb=d.multiline_textbbox(where,label,font=font,spacing=4)
            d.rounded_rectangle((bb[0]-10,bb[1]-8,bb[2]+10,bb[3]+8),radius=6,fill='white',outline='black',width=2)
            d.multiline_text(where,label,font=font,fill='black',spacing=4)
        name=f'coment1711-{stem}-{state}.png';im.save(I/name);REG.append(dict(arquivo=name,alvo=end,rotulo=label))

masks('intralaminar',(1000,1000),(680,505),(786,673),'Núcleos\nintralaminares',(525,422))
masks('acessorio',(900,960),(220,678),(435,797),'Núcleo espinal\ndo acessório',(35,585))
masks('ramo-lateral',Image.open(I/'coment1711-ramo-lateral.jpg').size,(180,70),(405,165),'Ramo lateral',(15,12))

crop('341242f96d2a6d0cffb5e18bcfcc1e5d.jpg','coment1711-quilomicron.png',(.0,.34,1,1))
crop('im69-destino-esquema.png','coment1711-organizacao-trombo.png',(.43,.49,1,1))
crop('97186b6410ea97ff4e13c04b19ea46df.webp','coment1711-hemorragias.png',(.0,.0,1,.65))
crop('nebli-moore-fig-5-54.png','coment1711-colateral.png',(.0,.0,.61,1))
crop('coment1711-tolerancia-f1.jpg','coment1711-dc-epitelio.png',(.0,.20,.42,.55))
crop('im67-mcelula-junqueira.png','coment1711-mcell-dc.png',(.0,.0,.56,.83))
crop('coment1711-tolerancia-f2.jpg','coment1711-th3-tr1.png',(.0,.20,1,1))
crop('MSA-Anterior_and_Posterior_Chambers_of_the_Eye79.jpg','coment1711-camara-anterior.png',(.46,.12,1,.66))

# IO da lâmina: remove o título e o espaço branco mantendo a mesma geometria
# nos três SVGs. Nenhum nome/índice do card é recriado.
base=Image.open(M/'nebli-uc08-an13-p10b.png');base.crop((120,240,970,708)).save(I/'coment1711-gastrofrenico-base.png')
for suf in ['Q','A','O']:
    src=M/f'nebli-uc08-an13-io-gastrofrenico-{suf}-r2.svg'
    s=src.read_text().replace('width="1104" height="708"','width="850" height="468" viewBox="120 240 850 468"')
    (I/f'coment1711-gastrofrenico-{suf}.svg').write_text(s)
REG.append(dict(arquivo='coment1711-gastrofrenico-base.png',origem='lâmina 10, painel inferior',recorte=[120,240,970,708],mascaras='mesmo viewBox nos três SVGs'))

# Máscara do IO gastrocólico na figura Kenhub nova; fonte integral e marca preservadas.
for suf in ['Q','A','O']:
    label='' if suf!='A' else '<rect x="45" y="265" width="190" height="58" rx="4" fill="white" stroke="#222"/><text x="54" y="289" font-family="Arial" font-size="21" fill="black">Ligamento</text><text x="54" y="314" font-family="Arial" font-size="21" fill="black">gastrocólico</text>'
    arrow='' if suf=='O' else '<path d="M220 302 L278 319" stroke="#db2020" stroke-width="3"/><path d="M278 319 L267 310 L265 321 Z" fill="#db2020"/>'
    (I/f'coment1711-gastrocolico-{suf}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="413" height="413">{label}{arrow}</svg>')

(R/'assets.json').write_text(json.dumps(REG,ensure_ascii=False,indent=1))
print(len(REG),'assets preparados')
