import json
from pathlib import Path
from playwright.sync_api import sync_playwright
B=Path('arquivos-trabalho/comentarios-2026-12-01/textos').resolve()
out=[]
with sync_playwright() as p:
 b=p.chromium.launch(headless=True)
 page=b.new_page(viewport={'width':900,'height':800})
 for n in [1,2]:
  for side in ['question','answer']:
   page.goto((B/f'split-{n}-{side}.html').as_uri())
   visible=[]
   for x in [1,2]:
    loc=page.locator('#text .nebli-split-'+str(x))
    if loc.is_visible(): visible.append(x)
   assert visible==[n],(n,side,visible)
   if side=='answer':
    assert page.locator('#extra .nebli-split-'+str(n)).is_visible()
    assert not page.locator('#extra .nebli-split-'+str(3-n)).is_visible()
   page.screenshot(path=str(B/f'split-{n}-{side}.png'))
   out.append({'ord':n-1,'body_class':'card card'+str(n),'side':side,'visible_block':visible,'text':page.locator('#text').inner_text(),'screenshot':f'split-{n}-{side}.png','pass':True})
 b.close()
(B/'split-render-evidencia.json').write_text(json.dumps({'verificacao':'Playwright Chromium1187, CSS do modelo vivo lido via AnkiConnect, body class por índice simulada; sem mídia e scripts do complemento','renders':out},ensure_ascii=False,indent=2))
print('4/4 renders: somente bloco correspondente visível na frente e verso')
