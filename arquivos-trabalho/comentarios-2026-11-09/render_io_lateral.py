import json,re
from pathlib import Path
from playwright.sync_api import sync_playwright
P=Path(__file__).parent.resolve();D=json.loads((P/'uc07-final/proposta-io-lateral.json').read_text());F=D['fields'];css=json.loads((P/'css-vivo.json').read_text())[D['modelName']];out=P/'uc07-final/render-io-lateral';out.mkdir(exist_ok=True);rows=[]
with sync_playwright()as pw:
 b=pw.chromium.launch()
 for mode,width in [('pc',1280),('celular',390)]:
  page=b.new_page(viewport={'width':width,'height':1000})
  for side in ['frente','verso']:
   body='<div id="kh-topo"><div id="'+('kh-perg'if side=='frente'else'kh-nome')+'">'+F['Pergunta'if side=='frente'else'Nome PT']+'</div></div><div id="kh-wrap"><div id="kh-img">'+F['Imagem']+'</div><div class="kh-over">'+F['MascaraP'if side=='frente'else'MascaraR']+'</div></div>'
   if side=='verso':body+='<div id="kh-extra">'+F['Extra']+'</div>'
   body=re.sub('src="([^"]+)"',lambda m:'src="'+(P/'img'/m[1]).as_uri()+'"',body)
   file=out/f'{mode}-{side}.html';file.write_text('<html><meta charset="utf-8"><style>'+css+'</style><body class="card nightMode">'+body+'</body></html>');page.goto(file.as_uri());page.screenshot(path=str(file.with_suffix('.png')),full_page=True);rows.append({'modo':mode,'lado':side,**page.evaluate('''()=>({overflow:document.documentElement.scrollWidth>innerWidth+2,missing:[...document.images].filter(i=>!i.complete||!i.naturalWidth).length,titulo:parseFloat(getComputedStyle(document.querySelector('#kh-topo')).fontSize)})''')})
 b.close()
(P/'uc07-final/render-io-lateral.json').write_text(json.dumps(rows,indent=1));print(rows)
