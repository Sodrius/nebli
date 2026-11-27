"""Checa existência dos endereços distintos usados pelas referências dos rascunhos."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import json
from pathlib import Path
import sqlite3
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

folder = Path(__file__).resolve().parent
report_path = folder / "links.json"
seen = json.loads(report_path.read_text()) if report_path.exists() else {}
urls = set()
for file in ("rascunhos.sqlite", "adicional.sqlite", "retentativas.sqlite", "terceira.sqlite", "quarta.sqlite", "final-retentativa.sqlite", "ultimos.sqlite", "reserva.sqlite", "conferidos.sqlite"):
    path = folder / file
    if path.exists():
        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
            urls.update(u for u, in db.execute("select distinct url from explicacao_fontes"))

def check(url):
    try:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0", "Range": "bytes=0-2047"})
        with urlopen(req, timeout=8) as stream:
            return url, {"http": stream.status, "final": stream.url}
    except HTTPError as exc:
        return url, {"http": exc.code}
    except (URLError, TimeoutError, ValueError) as exc:
        return url, {"erro": str(exc)[:150]}

with ThreadPoolExecutor(max_workers=20) as pool:
    for url, outcome in pool.map(check, sorted(urls - seen.keys())):
        seen[url] = outcome
report_path.write_text(json.dumps(seen, ensure_ascii=False, indent=1))
print(len(urls), "URLs", sum(item.get("http") in (404, 410) for item in seen.values()), "com 404/410")
