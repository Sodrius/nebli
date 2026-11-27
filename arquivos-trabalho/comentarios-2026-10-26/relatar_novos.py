"""Acrescenta antes/depois dos comentários surgidos em 27/10 ao guia único."""
import html
import json
import re
from pathlib import Path

R=Path(__file__).resolve().parent
target=R.parents[1]/'flashcards/projeto/CORRECOES-COMENTADAS-2026-10-26.md'
text=target.read_text()
marker='## Comentários novos durante o estudo · 27/10/2026'
if marker in text:
 print('já registrado');raise SystemExit()
rows=json.loads((R/'novos-propostas.json').read_text())
ret={int(k):v for k,v in json.loads((R/'aposentados-respostas.json').read_text()).items()}
snap={n['noteId']:n for n in json.loads((R/'novos-snapshot.json').read_text())['notes']}
def clean(s):
 s=re.sub(r'<img\b[^>]*src="([^"]+)"[^>]*>',r'[imagem: \1]',s or '')
 return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
out=['',marker,'','Esses comentários foram escritos depois do retrato inicial e tratados em uma segunda coleta.','']
for x in rows:
 b=x['before'];a=x['after'];out += [f"### Nota {x['nid']}",f"- **Antes:** {clean(b['Text'])}",f"- **Comentário:** {clean(b['NEBLI_Comentario'])}",f"- **Depois:** {clean(a.get('Text',b['Text']))}",f"- **Verso depois:** {clean(a.get('Extra',b['Extra']))}",f"- **Análise:** {x['motivo']}",f"- **Fonte:** {x['fonte']}",'']
for nid,response in ret.items():
 n=snap[nid];f=n['fields'];out += [f'### Nota {nid} · repetição aposentada',f"- **Antes:** {clean(f['Text']['value'])}",f"- **Comentário:** {clean(f['NEBLI_Comentario']['value'])}",'- **Depois:** nota preservada e suspensa; alvo recuperado em outro card.','- **Análise:** '+response,'']
target.write_text(text+'\n'.join(out)+'\n')
print('registrados',len(rows)+len(ret),'casos')
