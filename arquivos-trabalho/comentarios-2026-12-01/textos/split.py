import json,re
from pathlib import Path
B=Path('arquivos-trabalho/comentarios-2026-12-01')
p=json.loads((B/'textos/propostas.json').read_text()); a={i['nid']:i for i in json.loads((B/'RODADA.json').read_text())['itens']}
css='<style>.card1 .nebli-split-2{display:none!important}.card2 .nebli-split-1{display:none!important}</style>'
t=css+'<div class="nebli-split-1">Each <u>sympathetic</u> preganglionic neuron activates many postganglionic neurons, making its effect {{c1::<b>diffuse</b>}}</div><div class="nebli-split-2"><u>Parasympathetic</u> ganglia lie near their target organs with little neuronal divergence, making their effects {{c2::<b>local</b>}}</div>'
e='<div class="nebli-split-1">Adrenal adrenaline reinforces this spread through the blood</div><div class="nebli-split-2">Discrete ganglia let one organ respond without recruiting the whole system</div><br><br>'+''.join(re.findall(r'<img\b[^>]*>',a[1794828454272]['antes_campos']['Extra']))
item={'nid':1794828454272,'fields':{'Text':t,'Extra':e},'diagnostico':'Duas frentes independentes por CSS local .card1/.card2, preservando o mesmo nid e os índices c1 diffuse/c2 local. Cada frente mostra apenas seu mecanismo e seu verso específico. Não cria nota nova nem esvazia card histórico.','modelo':{'tipo':'T1','nid':'1791631347467'},'render_evidencia':'textos/split-render-evidencia.json','observacao':'Anki fornece classe body card1/card2 pelo ordinal; template lido via modelTemplates usa cloze:Text nos dois lados. CSS específico só se aplica às classes neblisplit desta nota.'}
p=[x for x in p if x['nid']!=item['nid']]+[item]
(B/'textos/propostas.json').write_text(json.dumps(p,ensure_ascii=False,indent=2))
for ord in [1,2]:
 for side in ['question','answer']:
  def cl(m):
   idx=int(m.group(1)); val=m.group(2)
   if idx!=ord:return val
   return '<span class="cloze">'+('[...]' if side=='question' else val)+'</span>'
  text=re.sub(r'\{\{c(\d+)::(.*?)\}\}',cl,t)
  temp=json.loads((B/'textos/templates-split.json').read_text())
  h='<!doctype html><html><head><meta charset="utf-8"><style>'+temp['styling']['css']+'</style></head><body class="card card'+str(ord)+'"><div id="text">'+text+'</div>'+(('<hr><div id="extra">'+re.sub('<img[^>]*>','',e)+'</div>') if side=='answer' else '')+'</body></html>'
  (B/'textos'/f'split-{ord}-{side}.html').write_text(h)
