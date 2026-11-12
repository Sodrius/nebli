import sys,re
from corpus import P,R,fold
def ev(term,n=3,w=110):
    t=fold(term).strip(); out=[]
    for src,lab in ((P,'PROVA'),(R,'RESUMO')):
        for name,txt in src.items():
            ft=fold(txt)
            for m in re.finditer(re.escape(t),ft):
                s=ft[max(0,m.start()-w):m.end()+w]
                out.append(f"  {lab}:{name[:22]}: …{s}…")
                if len([o for o in out if lab in o])>=n: break
    return out
for term in sys.argv[1:]:
    o=ev(term); print(f"## {term} ({len(o)})"); print("\n".join(o[:6]))
