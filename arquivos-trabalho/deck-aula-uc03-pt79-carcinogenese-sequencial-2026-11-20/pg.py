import json,sys,re
R="arquivos-trabalho/deck-aula-uc03-pt79-carcinogenese-sequencial-2026-11-20"
d=json.load(open(R+"/fontes.json"));fs={a["id"]:a for a in d["arquivos"]}
fid=sys.argv[1]; pags=[int(x) for x in sys.argv[2].split(",")]
x=fs[fid]["texto"]; import os; t=open(x if os.path.exists(x) else R+"/"+x).read()
parts=re.split(r"===== página (\d+) =====",t)
m={int(parts[i]):parts[i+1] for i in range(1,len(parts),2)}
for p in pags: print(f"##### {fid} p{p}\n{m.get(p,'')[:int(sys.argv[3]) if len(sys.argv)>3 else 99999]}")
