import json, random, subprocess, tempfile, re, time, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
d=Path(__file__).resolve().parent
old=d.parent.parent/'calibracao-revisor-2026-11-15'
def load(p): return json.loads(p.read_text())
def save(name,data): (d/name).write_text(json.dumps(data,ensure_ascii=False,indent=2))
raw=load(old/'v7-bruto.json')
def card(x):
    def media(s):return re.sub(r'<img\b[^>]*>','[imagem não incluída]',s,flags=re.I)
    return {"frente":media(x['fields'].get('Text','')), "extra":media(x['fields'].get('Extra',''))}
elogios={x['nid']:x for x in raw['elog']}
bons_treino=[1790972069911,1791762420550,1791631347467,1792713403703]
bons_teste=[1790981524153,1791000313954,1792753624591,1792175044587]
misto={1791054012018:'indução',1790980911405:'indução'}
base=load(d.parent/'treino.json')
ids_treino={x['nid'] for x in base}|set(bons_treino)
# Pick the same number of critiques and approvals in the contrast prompt.
neg_treino=[x for x in base if x['rotulo']=='defeito'][:4]
exemplos=[{**card(elogios[i]),'feedback':elogios[i]['davi'],'rotulo':'bom'} for i in bons_treino]
exemplos+= [{**{k:x[k] for k in ('frente','verso','feedback')},'rotulo':'defeito'} for x in neg_treino]
neg=[]; seen=set(elogios)|ids_treino
for x in raw['neg']:
    if x['nid'] not in seen and 'imagem' not in x['temas'] and set(x['temas']) & {'inducao','negrito','ensino','escrita'} and len(x['davi'])>=12:
        seen.add(x['nid']);neg.append(x)
rng=random.Random(731)
rng.shuffle(neg)
pack=[(card(elogios[i]),'bom',elogios[i],'aprovação geral') for i in bons_teste]
pack +=[(card(x),'defeito',x,'crítica textual') for x in neg[:8]]
pack +=[(card(elogios[i])|{'escopo':'Avalie especificamente a indução da lacuna'},'defeito',elogios[i],'feedback misto, indução') for i in misto]
if '--x' in sys.argv:
    x=[c for c in load(d/'x-verificados.json') if c['nid'] not in ids_treino and c['nid'] not in elogios]
    x_treino,x_teste=x[:8],x[8:18]
    assert len(x_teste)>=6
    ids_treino.update(c['nid'] for c in x_treino)
    save('x-treino-ids.json',[c['nid'] for c in x_treino])
    exemplos=[{k:c[k] for k in ('frente','extra','feedback')}|{'rotulo':'bom'} for c in x_treino]
    exemplos += [{k:c[k] for k in ('frente','verso','feedback','rotulo')} for c in base if c['rotulo']=='defeito'][:len(x_treino)]
    pack=[({k:c[k] for k in ('frente','extra')},'bom',{'nid':c['nid'],'davi':'X/gostei verificado'},'X verificado') for c in x_teste]
    reservados={c['nid'] for c in x_teste}
    pack += [(card(c),'defeito',c,'crítica textual') for c in neg if c['nid'] not in reservados and c['nid'] not in ids_treino][:len(x_teste)]
rng.shuffle(pack)
inputs=[dict(id=f'P{i:02}',**a) for i,(a,_,_,_) in enumerate(pack)]
gold={f'P{i:02}':{'rotulo':y,'nid':x['nid'],'feedback':x['davi'],'grupo':g} for i,(_,y,x,g) in enumerate(pack)}
assert not {x['nid'] for x in gold.values()} & ids_treino
prefix = 'x-' if '--x' in sys.argv else ''
save(prefix+'entrada.json',inputs);save(prefix+'gabarito.json',gold);save(prefix+'exemplos-pareados.json',exemplos)
def run(mode):
    guide=('Examine o que o card ensina, se a lacuna exige recuperar a relação, e se o destaque orienta a pista. '
           'Se o item tiver escopo, julgue só esse aspecto. Um elogio pode se aplicar a uma dimensão enquanto outra falha. '
           'Uma possibilidade de reescrita por si só não é defeito. '
           if mode in ('pareado','acrescimo') else 'Calibre-se pelos exemplos rotulados abaixo. ')
    shown=exemplos if mode=='pareado' else [{k:v for k,v in x.items() if k!='nid'} for x in base]
    if mode=='acrescimo':
        shown += [x for x in exemplos if x['rotulo']=='bom']
    start=time.monotonic()
    prompt=('Use somente o prompt, sem arquivos ou ferramentas. Julgue os cards de teste, não os exemplos. '
            'Não julgue imagem ausente. Retorne uma linha por ID: P00 bom ou defeito ou incerto, com evidência curta. '
            +guide+'\nExemplos:\n'+json.dumps(shown,ensure_ascii=False)+'\nTeste:\n'+json.dumps(inputs,ensure_ascii=False))
    with tempfile.TemporaryDirectory() as wd:
        r=subprocess.run(['codex','exec','--ephemeral','--sandbox','read-only','--skip-git-repo-check','--json',
            '-c','model_providers.openai.supports_websockets=false','-o',str(d/f'{prefix}{mode}.txt'),'-'],
            input=prompt,text=True,cwd=wd,capture_output=True,timeout=180)
    (d/f'{prefix}{mode}.jsonl').write_text(r.stdout)
    save(f'{prefix}{mode}-exec.json',{'exit':r.returncode,'segundos':round(time.monotonic()-start,2)})
    print(mode,r.returncode,flush=True)
with ThreadPoolExecutor(max_workers=2) as pool:
    list(pool.map(run,['acrescimo'] if '--acrescimo' in sys.argv else ['base','pareado']))
