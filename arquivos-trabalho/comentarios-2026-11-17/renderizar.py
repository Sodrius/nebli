import json,re,html
from pathlib import Path

R=Path(__file__).resolve().parent
M=Path('/Users/davisousa/Library/Application Support/Anki2/User 1/collection.media')
models=json.loads((R/'modelos.json').read_text())
props=json.loads((R/'propostas.json').read_text())
if (R/'readback.json').exists():
    existentes={p['nid'] for p in props}
    for n in json.loads((R/'readback.json').read_text()):
        if n['noteId'] not in existentes:
            props.append({'nid':n['noteId'],'model':n['modelName'],'depois':{k:v['value'] for k,v in n['fields'].items()}})
    rec=json.loads((R/'aplicacao.json').read_text())
    for novo in json.loads((R/'novos.json').read_text()):
        for p in props:
            if p['nid']==rec['novos'].get(novo['key']):p['depois'].update(Text=novo['text'],Extra=novo['extra'])
if (R/'css-readback.json').exists():
    for name,css in json.loads((R/'css-readback.json').read_text()).items():models[name]['css']=css
H=R/'render';H.mkdir(exist_ok=True)

IO_CSS='''
/* 17/11: comentário legível sem corte; reserva espaço real antes de dimensionar a figura */
#kh-card #kh-extra { font-size:24px!important; line-height:1.3!important; max-height:none!important; overflow:visible!important; margin:8px auto 0!important; }
#kh-card.com #kh-img img { max-height:calc(100vh - 150px)!important; }
#kh-card.com #kh-topo + #kh-wrap #kh-img img { max-height:calc(100vh - 214px)!important; }
@media(max-width:600px) {
 #kh-card #kh-extra { font-size:22px!important; }
 #kh-card.com #kh-img img { max-height:calc(100vh - 175px)!important; }
 #kh-card.com #kh-topo + #kh-wrap #kh-img img { max-height:calc(100vh - 239px)!important; }
}
'''
(R/'io-css-proposto.txt').write_text(IO_CSS)

def substitute(t,fields):
    t=re.sub(r'<script\b.*?</script>','',t,flags=re.S|re.I)
    while re.search(r'{{[#^]',t):
        t=re.sub(r'{{([#^])([^}]+)}}((?:(?!{{[#^]).)*?){{/\2}}',lambda m:m[3] if bool(fields.get(m[2]))==(m[1]=='#') else '',t,flags=re.S)
    return re.sub(r'{{([^}]+)}}',lambda m:fields.get(m[1],''),t)

def urls(t):
    def repl(m):
        src=html.unescape(m[2]);p=R/'img'/src
        if not p.exists():p=M/src
        assert p.exists(),src
        return m[1]+p.as_uri()+m[3]
    return re.sub(r'(src=["\x27])([^"\x27]+)(["\x27])',repl,t)

manifest=[]
for p in props:
    f=p['depois'];model=p['model'];css=models[model]['css']['css']
    if model=='NEBLI Kenhub IO v1' and IO_CSS not in css:css+=IO_CSS
    for side in ['Front','Back']:
        if 'Text'in f:
            indices=sorted({int(x) for x in re.findall(r'{{c(\d+)::',f['Text'])}) or [1]
            # Mostra cada frente de recuperação, não apaga irmãos de outros índices.
            selected=indices if side=='Front' else [indices[0]]
            for idx in selected:
                def cl(m):
                    parts=m[2].split('::');s=parts[0]
                    if int(m[1])==idx:return '<span class="cloze">'+(s if side=='Back' else '['+(parts[1] if len(parts)>1 else '...')+']')+'</span>'
                    return s
                text=re.sub(r'{{c(\d+)::(.*?)}}',cl,f['Text'],flags=re.S)
                body='<div id="text">'+text+'</div>'
                if side=='Back':body+='<hr id="answer"><div id="extra">'+f.get('Extra','')+'</div>'
                name=f"{p['nid']}-{side}-{idx}.html"
                (H/name).write_text('<!doctype html><meta charset="utf-8"><style>'+css+'</style><body class="card"><div id="qa">'+urls(body)+'</div></body>')
                manifest.append(dict(nid=p['nid'],model=model,side=side,index=idx,file=str(H/name)))
        else:
            template=next(iter(models[model]['templates'].values()))[side]
            body=substitute(template,f)
            if 'Image'in f:
                # Equivale ao callback loaded() do template real, omitido junto
                # aos scripts de interação no preview.
                body+='<style>#io-original{visibility:visible}</style>'
            name=f"{p['nid']}-{side}.html"
            (H/name).write_text('<!doctype html><meta charset="utf-8"><style>'+css+'</style><body class="card"><div id="qa">'+urls(body)+'</div></body>')
            manifest.append(dict(nid=p['nid'],model=model,side=side,index=0,file=str(H/name)))
(R/'render-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=1))
print(len(manifest),'faces montadas com CSS vivo; scripts de interação omitidos no preview')
