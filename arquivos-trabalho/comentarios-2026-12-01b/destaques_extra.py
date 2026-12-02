import json
from pathlib import Path
P=Path(__file__).resolve().parent;r=json.loads((P/'RODADA.json').read_text());it={i['nid']:i for i in r['itens']};out=[]
for nid,replacements in {
1792350098885:[('<b>artéria</b> do labirinto','<u>artéria do labirinto</u>'),('para a orelha interna','para a <u>orelha interna</u>')],
1794421452605:[('<b>artérias cerebrais</b>','<u>artérias cerebrais</u>'),('<b>lateral</b>','<u>lateral</u>'),('<b>medial</b>','<u>medial</u>'),('<b>Occipital</b>','<u>Occipital</u>')],
1794844466828:[('In chronic hepatitis','In <u>chronic hepatitis</u>')],
1795205203573:[('(on a stalk)','(on a <u>stalk</u>)')]
}.items():
 t=it[nid]['antes_campos']['Text']
 for a,b in replacements:t=t.replace(a,b)
 out.append({'nid':nid,'fields':{'Text':t},'modelo':{'tipo':'T4','nid':'1793784423639'},'diagnostico':'Pistas discriminantes sublinhadas e respostas em negrito preservadas; texto e índices idênticos.'})
(P/'destaques/propostas-extra.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
