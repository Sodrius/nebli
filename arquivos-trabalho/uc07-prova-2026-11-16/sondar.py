import json,urllib.request,re,sys
def ac(a,**p): return json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8765',json.dumps({'action':a,'version':6,'params':p}).encode()),timeout=120).read())['result']
ITENS=[l.split(" | ") for l in open(sys.argv[1]).read().strip().splitlines()]
out=[]
for item,q in ITENS:
    u=ac("findNotes",query=f'"deck:NEBLI*UC07*" -is:suspended ({q})')
    us=ac("findNotes",query=f'"deck:NEBLI*UC07*" is:suspended ({q})')
    o=ac("findNotes",query=f'deck:NEBLI* -"deck:NEBLI*UC07*" ({q})')
    ak=ac("findNotes",query=f'-deck:NEBLI* -deck:Refer* ({q})')
    out.append((item,len(u),len(us),len(o),len(ak)))
    print(f"{len(u):3} {len(us):3} {len(o):3} {len(ak):4}  {item}")
