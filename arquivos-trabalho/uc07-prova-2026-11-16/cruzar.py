import json,re,unicodedata,collections,html
from pathlib import Path
R=Path("arquivos-trabalho/uc07-prova-2026-11-16")
def norm(s):
    s=html.unescape(re.sub(r"<[^>]+>"," ",s or ""))
    s=unicodedata.normalize("NFKD",s).encode("ascii","ignore").decode().lower()
    s=re.sub(r"(?<=[a-z])-(?=[a-z])","",s)
    s=re.sub(r"[^a-z0-9]+"," ",s)
    return " ".join(sing(w) for w in s.split())
def sing(w):
    if len(w)<=4: return w
    for a,b in (("oes","ao"),("aes","ao"),("ais","al"),("eis","el"),("ois","ol"),("uis","ul")):
        if w.endswith(a): return w[:-3]+b
    if re.search(r"[rlz]es$",w): return w[:-2]
    if w.endswith("s"): return w[:-1]
    return w
corpus={}
for f in sorted((R/"fontes").glob("*.txt")): corpus[f.stem]=" "+norm(f.read_text(errors="replace"))+" "
corpus["lista"]=" "+norm((R/"lista-provas-exercicios.md").read_text())+" "
d=json.load(open(R/"inventario.json"))
GEN={"posterior","anterior","lateral","medial","mediano","marginal","proprio","vestibular","tenia","tuber","piramide","atrio","superior","inferior","central","intermedio","declive","folium","nucleo","giro","sulco","nervo","ramo","arteria","veia","raiz","trato","lobo","fissura","corno","tronco","lamina","fasciculo","area","seio","forame","parte","face","polo"}
def nomes(n):
    f=n["fields"]; out=[f.get("Nome PT","")]+[s for s in re.split(r"[;,]",f.get("Sinonimos","")) ]
    base=[norm(x) for x in out if x.strip()]
    out=[]
    for x in base:
        out.append(x)
        y=re.sub(r"\b(d[oae]s?|n[oa]) (cerebelo|verme|talamo|medula espinal|hipotalamo|tronco encefalico|ventriculo lateral|nervo [a-z]+|cerebro|encefalo|bulbo|bulbo raquidiano)$","",x).strip()
        y=re.sub(r"\bde brodmann\b","",y).strip()
        y=re.sub(r"^nucleo (do nervo )?","nucleo ",y)
        if y!=x: out.append(y)
        if x.startswith("nucleo ") and len(x.split())>=2: out.append(x[7:])
        m=re.match(r"area (\d+)",y)
        if m: out+= [f"area {m.group(1)}"]
    out=[re.sub(r" \(.*$","",x) for x in out]
    return [x for x in out if x and x not in GEN and len(x)>=4 and x not in ("area","talamo ventral") and not re.search(r"\bcranialis\b|hemispherii|lobulus|\bnc\b",x)]
def achar(nm):
    hits={}
    for k,t in corpus.items():
        i=t.find(" "+nm+" ")
        if i>=0: hits[k]=i
    return hits
est={}  # estrutura slug -> {nomes, hits}
res={"io":{},"txt":{}}
for grp in ("ref","uc07","reserva"):
    for nid,n in d[grp]["notes"].items():
        if n["model"]!="NEBLI Kenhub IO v1": continue
        ns=nomes(n); hits={}
        for nm in ns:
            for k,i in achar(nm).items(): hits.setdefault(k,[]).append(nm)
        res["io"][nid]={"grp":grp,"nome":n["fields"]["Nome PT"],"hits":hits}
        for t in n["tags"]:
            if t.startswith("NEBLI::estrutura::"):
                e=est.setdefault(t.split("::")[-1],{"nomes":set(),"hits":set()}); e["nomes"].update(ns); e["hits"].update(hits)
# text notes: structure cobrada + answer near structure name
def respostas(txt): return [norm(a.split("::")[0]) for a in re.findall(r"\{\{c\d+::(.*?)\}\}",txt)]
for grp in ("ref","uc07","reserva"):
    for nid,n in d[grp]["notes"].items():
        if n["model"]=="NEBLI Kenhub IO v1" or "NEBLI::fonte::kenhub" not in n["tags"]: continue
        es=[t.split("::")[-1] for t in n["tags"] if t.startswith("NEBLI::estrutura::")]
        txt=n["fields"].get("Text","")
        ans=[a for a in respostas(txt) if len(a)>=3]
        ok=[]; 
        for e in es:
            if e not in est: continue
            for nm in est[e]["nomes"]:
                for k,t in corpus.items():
                    for m in re.finditer(" "+re.escape(nm)+" ",t):
                        win=t[max(0,m.start()-350):m.end()+350]
                        if ans and all(" "+a+" " in win for a in ans): ok.append((k,nm))
        res["txt"][nid]={"grp":grp,"es":es,"txt":norm(txt)[:140],"ok":sorted(set(ok))[:5],"est_cobrada":any(est.get(e,{}).get("hits") for e in es)}
json.dump(res,open(R/"cruzamento.json","w"),ensure_ascii=False,indent=0)
io=res["io"].values(); tx=res["txt"].values()
print("IO total",len(res["io"]),"cobrados",sum(1 for v in io if v["hits"]))
print("txt total",len(res["txt"]),"fato citado",sum(1 for v in tx if v["ok"]),"estrutura cobrada",sum(1 for v in tx if v["est_cobrada"]))
c=collections.Counter(k for v in io for k in v["hits"]); print(c)
