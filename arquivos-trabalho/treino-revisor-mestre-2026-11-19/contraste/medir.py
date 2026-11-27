import json,re
from pathlib import Path
from nebli.revisor_mestre import medir
d=Path(__file__).parent
def load(p):return json.loads(p.read_text())
out={}
for prefix in ('','x-'):
    gold=load(d/f'{prefix}gabarito.json')
    for mode in ('base','pareado','acrescimo'):
        root=f'{prefix}{mode}'
        p=d/f'{root}-exec.json'
        if not p.exists(): continue
        assert load(p)['exit']==0,root
        s=(d/f'{root}.txt').read_text()
        votes=re.findall(r'(?mi)^\s*(?:[-*]\s*)?\**(P\d+)\**[\s:–—-]+\**(bom|defeito|incerto)\b',s)
        pred={k.upper():v.lower() for k,v in votes}
        assert len(votes)==len(gold) and set(pred)==set(gold),(root,set(gold)-set(pred))
        events=[json.loads(l) for l in (d/f'{root}.jsonl').read_text().splitlines()]
        assert not any(e.get('item',{}).get('type') in {'command_execution','mcp_tool_call','web_search','file_change'} for e in events)
        m=medir({k:x['rotulo'] for k,x in gold.items()},pred)
        groups={}
        for g in sorted({x['grupo'] for x in gold.values()}):
            expected={k:x['rotulo'] for k,x in gold.items() if x['grupo']==g}
            groups[g]=medir(expected,{k:pred[k] for k in expected})
        out[root]={'metricas':m,'por_grupo':groups,'predicoes':pred,
                   'usage':next(e['usage'] for e in reversed(events) if 'usage' in e)}
        print(root,[(k,f"{v['n']}/{v['d']}") for k,v in m.items()])
(d/'metricas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
