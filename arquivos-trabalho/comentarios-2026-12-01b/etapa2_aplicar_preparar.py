from pathlib import Path
import json
P=Path(__file__).resolve().parent;Q=P/'etapa2';r=json.loads((Q/'RODADA.json').read_text());r['sync']=False;(Q/'RODADA.json').write_text(json.dumps(r,ensure_ascii=False,indent=1))
s=(P/'aplicar.py').read_text();s=s.replace('sys.path.insert(0,str(P.parents[1]))','sys.path.insert(0,str(P.parents[2]))').replace('Comentários 01/12b — aplicação final','Comentários 01/12b — novas marcações');(Q/'aplicar.py').write_text(s)
