"""F-20261110-CODEX-01: tamanho computado, não só atributo HTML.

Recebe medições feitas no navegador com CSS real. Não decide se a imagem
mostra a estrutura certa nem se seus rótulos são legíveis: isso exige leitura.
"""
def problemas(medidas):
    rows=list(medidas)
    if not rows:
        return ['nenhuma figura medida no navegador']
    out=[]
    for r in rows:
        if r.get('decorativa'):
            continue
        key=r.get('key','?')
        if not r.get('naturalWidth') or not r.get('naturalHeight'):
            out.append(f'{key}: mídia ausente')
            continue
        width=r.get('width',0)
        available=r.get('available',0)
        if width<=0 or available<=0:
            out.append(f'{key}: figura sem área visível')
        elif width < min(available*.85,500):
            out.append(f'{key}: figura ocupa só {width:.0f}px de {available:.0f}px disponíveis')
        if r.get('overflow'):
            out.append(f'{key}: figura ultrapassa a tela')
    return out


def verificar_arquivo(run, plan):
    """Relatório tem de cobrir cada figura e o hash do campo atual a390px."""
    import json,re,hashlib
    from pathlib import Path
    expected={}
    for entry in plan.get('entries',[]):
        for field in ('Text','Extra','Header','Back Extra'):
            value=(entry.get('fields')or{}).get(field,'')or''
            if re.search(r'<img\b',value,re.I):
                expected[f"{entry['key']}:{field}"]=hashlib.sha256(value.encode()).hexdigest()
    if not expected:return [] # Não há figura no plano; outros gates verificam ausência de cards.
    path=Path(run)/'imagens-layout.json'
    if not path.exists():return ['imagens-layout.json ausente; rodar python -m nebli.layout_imagens <corrida>']
    data=json.loads(path.read_text());out=[]
    for key,digest in expected.items():
        row=data.get('campos',{}).get(key)
        if not row or row.get('sha256')!=digest or row.get('viewport')!=390:
            out.append(f'{key}: medição ausente/desatualizada')
        else:out+=problemas(row.get('medidas',[]))
    return out


def main():
    import json,re,hashlib,sys,html
    from pathlib import Path
    from playwright.sync_api import sync_playwright
    from nebli.decks import Anki
    from nebli.imagens_cards import MEDIA
    run=Path(sys.argv[1]);plan=json.loads((run/'plan.json').read_text());call=Anki();styles={};report={'campos':{}}
    with sync_playwright()as pw:
        browser=pw.chromium.launch();page=browser.new_page(viewport={'width':390,'height':844})
        for entry in plan.get('entries',[]):
            model=entry.get('model');fields=entry.get('fields')or{}
            for field in ('Text','Extra','Header','Back Extra'):
                value=fields.get(field,'')or''
                if not re.search(r'<img\b',value,re.I):continue
                if model not in styles:styles[model]=call('modelStyling',modelName=model)['css']
                key=f"{entry['key']}:{field}";digest=hashlib.sha256(value.encode()).hexdigest()
                def media(m):
                    name=html.unescape(m[1]);path=MEDIA/name
                    if not path.exists() and (run/'img'/name).exists():path=(run/'img'/name).resolve()  # antes de instalar: figura da corrida
                    return 'src="'+path.as_uri()+'"'
                body=re.sub(r'src="([^"]+)"',media,value)
                temp=run/'.layout-figura.html';temp.write_text('<html class="mobile nightMode"><meta charset="utf-8"><style>'+styles[model]+'</style><body class="card mobile nightMode"><div id="'+('extra'if field=='Extra'else'text')+'">'+body+'</div></body></html>')
                page.goto(temp.resolve().as_uri());page.wait_for_timeout(30)
                measures=page.evaluate('''()=>[...document.images].map(i=>{let r=i.getBoundingClientRect();return {width:r.width,height:r.height,naturalWidth:i.naturalWidth,naturalHeight:i.naturalHeight,available:(i.closest('#extra,#text')||document.body).clientWidth,overflow:r.right>innerWidth+2||r.left< -2}})''')
                for i,row in enumerate(measures):row['key']=key+':'+str(i)
                report['campos'][key]={'sha256':digest,'viewport':390,'medidas':measures}
        browser.close()
    (run/'imagens-layout.json').write_text(json.dumps(report,ensure_ascii=False,indent=1))
    errors=verificar_arquivo(run,plan)
    print(len(report['campos']),'campos medidos;',len(errors),'falhas')
    if errors:print('\n'.join(errors[:30]))
    raise SystemExit(bool(errors))

if __name__=='__main__':main()
