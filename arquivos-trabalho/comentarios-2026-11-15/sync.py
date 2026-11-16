import json,time,sys
sys.path.insert(0,'/Users/davisousa/NEBLI')
from nebli.decks import Anki, em_tela
A=Anki()
for i in range(40):
    try:
        if not em_tela(A):
            A("sync"); p='/Users/davisousa/NEBLI/arquivos-trabalho/comentarios-2026-11-15/RODADA.json'
            r=json.load(open(p)); r['sync']=True; json.dump(r,open(p,'w'),ensure_ascii=False,indent=1); print('sync feito'); break
    except Exception as e: pass
    time.sleep(180)
