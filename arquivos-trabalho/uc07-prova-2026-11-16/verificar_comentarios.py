import json,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parent; sys.path.insert(0,str(R.parents[1]))
from nebli import explicacoes
explicacoes.MODEL="sonnet"
P="""Você é revisor de anatomia (Machado, Moore, Gray). Para cada item {"id","estrutura","comentario"}, julgue se o comentário é FACTUALMENTE CORRETO para AQUELA estrutura específica (não para uma vizinha) e se o negrito está na palavra que carrega o fato.
Responda SOMENTE um objeto JSON {"<id>": {"ok": true|false, "motivo": "<curto, só se false>", "correcao": "<comentário corrigido em português, 4 a 12 palavras, um <b>…</b>, sem ponto final, só se false>"}}.
Marque false se: fato errado, fato de outra estrutura, afirmação duvidosa ou exagerada, negrito em palavra sem importância."""
d=json.loads((R/"io-comentario-pt.json").read_text())
itens=sorted(d.items()); out=R/"verificacao-comentarios.json"
res=json.loads(out.read_text()) if out.exists() else {}
falta=[(k,v) for k,v in itens if k not in res]
lotes=[falta[i:i+30] for i in range(0,len(falta),30)]
def um(b):
    pay=[{"id":str(i),"estrutura":k,"comentario":v} for i,(k,v) in enumerate(b)]
    for _ in range(2):
        try:
            r,_x=explicacoes.claude(P,pay); return {k:r.get(str(i)) for i,(k,v) in enumerate(b) if r.get(str(i))}
        except Exception as e: err=e
    return {}
with ThreadPoolExecutor(3) as ex:
    for j,r in enumerate(ex.map(um,lotes),1):
        res.update(r); out.write_text(json.dumps(res,ensure_ascii=False,indent=1)); print(f"lote {j}/{len(lotes)}",flush=True)
bad={k:v for k,v in res.items() if not v.get("ok")}
print(len(res),"verificados;",len(bad),"marcados")
