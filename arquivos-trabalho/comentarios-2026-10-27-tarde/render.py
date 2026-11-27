"""Prévia offline dos campos propostos em largura de celular e desktop."""
import html
import json
import re
import base64
import mimetypes
from pathlib import Path

from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parent
media = Path.home() / 'Library/Application Support/Anki2/User 1/collection.media'
rows = json.loads((R / 'propostas.json').read_text())
out = R / 'renders'
out.mkdir(exist_ok=True)


def markup(value):
    value = re.sub(r'\{\{c\d+::(.*?)(?:::[^}]*)?\}\}',
                   lambda m: '<strong class="answer">' + html.escape(m.group(1)) + '</strong>', value)
    def file_url(match):
        name = match.group(1)
        path = media / name
        if not path.exists():
            path = R / 'media' / name
        mime = mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
        return 'src="data:' + mime + ';base64,' + base64.b64encode(path.read_bytes()).decode() + '"'
    return re.sub(r'src="([^"]+)"', file_url, value)


with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    results = []
    for width in (390, 1280):
        page = browser.new_page(viewport={'width': width, 'height': 800}, device_scale_factor=1)
        for row in rows:
            fields = dict(row['before'])
            fields.update(row['after'])
            if 'Text' not in fields:
                continue
            body = (f'<article><h1>{row["nid"]}</h1><section>{markup(fields.get("Text", ""))}</section>'
                    f'<div class="extra">{markup(fields.get("Extra", ""))}</div></article>')
            page.set_content('<!doctype html><html><head><style>body{margin:0;font:24px Arial,sans-serif;color:#192b3c}article{box-sizing:border-box;width:100%;padding:24px;overflow-wrap:anywhere}h1{font-size:16px;color:#64748b}.extra{font-size:20px;line-height:1.4;margin-top:24px}.answer{color:#126aa1}img{max-width:100%;height:auto}</style></head><body>' + body + '</body></html>')
            page.wait_for_timeout(70)
            result = page.evaluate('''() => ({overflow:document.documentElement.scrollWidth>innerWidth,broken:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),height:document.body.scrollHeight})''')
            result.update(nid=row['nid'], width=width)
            results.append(result)
            if row['nid'] in (1792328914296,1792624457762,1792659592302,1792695036313,1792713407879):
                page.screenshot(path=str(out / f'{row["nid"]}-{width}.png'), full_page=True)
        page.close()
    browser.close()
(R / 'render-audit.json').write_text(json.dumps(results, ensure_ascii=False, indent=2))
problems = [x for x in results if x['overflow'] or x['broken']]
print(json.dumps({'pages':len(results),'problems':problems},ensure_ascii=False))
raise SystemExit(bool(problems))
