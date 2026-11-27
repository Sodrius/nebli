"""Descobre e coleta as próximas 50 aulas oficiais da Referência Kenhub."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

from playwright.sync_api import sync_playwright
from nebli.kenhub.navegador import conectar

BASE = Path.home() / "NEBLI-privado/kenhub/referencia-externa"
OUT = BASE / "lote-004"
OUT.mkdir(parents=True, exist_ok=True)
PAGES = [
    (6, "Abdome", "abdome", "abdomen-pelvis"),
    (7, "Cabeça e pescoço", "cabeca-e-pescoco", "head-neck"),
]

# Reaproveita coletas já concluídas mesmo quando a correção da ordem oficial
# altera apenas o prefixo numérico da pasta.
EXISTING = {}
for item_file in (BASE / "anatomia").glob("*/*/itens.json"):
    try:
        payload = json.loads(item_file.read_text())
        if payload.get("unidade"):
            EXISTING[payload["unidade"]] = item_file.parent
    except Exception:
        pass


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")


def page_units(page, locale: str, page_slug: str):
    for attempt in range(3):
        try:
            page.goto(f"https://www.kenhub.com/{locale}/start/{page_slug}", wait_until="domcontentloaded", timeout=60000)
            break
        except Exception:
            if attempt == 2:
                raise
    page.wait_for_timeout(1000)
    return page.evaluate("""()=>{let sec='',so=0,uo=0,out=[];for(const e of document.querySelectorAll('h2,a[href*="/study/"]')){
    if(e.tagName==='H2'){sec=e.innerText.trim();so++;uo=0}else if(e.tagName==='A' && ['STUDY','ESTUDAR'].includes(e.innerText.trim())){
    uo++;out.push({section:sec,section_order:so,unit_order:uo,slug:e.getAttribute('href').split('/').pop(),title:e.parentElement.innerText.trim().split('\\n')[0]})}}
    return out}""")


with sync_playwright() as playwright:
    ctx = conectar(playwright)
    page = ctx.new_page()
    discovered = []
    for module_order, module, module_slug, page_slug in PAGES:
        en = page_units(page, "en", page_slug)
        pt = page_units(page, "pt", page_slug)
        if page_slug == "abdomen-pelvis" and len(en) == 38 and len(pt) == 37:
            # O catálogo PT troca a ordem bolsa/omento e omite apenas a aula da
            # aorta abdominal que existe no catálogo EN. Preservamos a ordem EN.
            translated_units = pt[:7] + [pt[8], pt[7]] + pt[9:31] + [{
                "title": "Aorta abdominal e seus ramos", "section": pt[30]["section"],
                "section_order": en[31]["section_order"], "unit_order": en[31]["unit_order"],
            }] + pt[31:]
        elif len(en) == len(pt):
            translated_units = pt
        else:
            raise SystemExit(f"catálogo divergente {page_slug}: {len(en)} EN != {len(pt)} PT")
        for source, translated in zip(en, translated_units):
            discovered.append({
                "slug": source["slug"], "title": translated["title"], "domain": "Anatomia", "domain_order": 1,
                "module": module, "module_slug": module_slug, "module_order": module_order,
                "section": translated["section"], "section_order": source["section_order"],
                "unit_order": source["unit_order"],
                "source_dir": str(EXISTING.get(source["slug"], BASE / "anatomia" / f"{module_order:02d}-{module_slug}" /
                                  f"{source['section_order']:02d}-{source['unit_order']:02d}-{slugify(translated['title'])}")),
            })
    page.close()

done = set()
for catalog in BASE.glob("lote-*/catalogo*.json"):
    if catalog.parent == OUT:
        continue
    try:
        done.update(item["slug"] for item in json.loads(catalog.read_text()).get("units", []))
    except Exception:
        pass
done.update({"main-arteries-found-in-upper-limb", "upper-arm-bones-and-ligaments", "types-of-loose-connective-tissue"})
units = [unit for unit in discovered if unit["slug"] not in done][:50]
if len(units) != 50:
    raise SystemExit(f"G40 descoberta retornou {len(units)} aulas")
(OUT / "catalogo-descoberto.json").write_text(json.dumps({"batch": 4, "units": units}, ensure_ascii=False, indent=2) + "\n")

for index, unit in enumerate(units, 1):
    target = Path(unit["source_dir"])
    relative = target.relative_to(Path.home() / "NEBLI-privado/kenhub")
    if not (target / "itens.json").exists():
        print(f"[{index:02d}/50] {unit['module']} › {unit['section']} › {unit['title']}", flush=True)
        command = [sys.executable, "-m", "nebli.kenhub.coleta", unit["slug"], str(relative.parent), relative.name]
        for attempt in range(3):
            if subprocess.run(command).returncode == 0:
                break
        else:
            raise SystemExit(f"coleta falhou após 3 tentativas: {unit['slug']}")
    command = [sys.executable, "-m", "nebli.kenhub.coleta_texto", str(relative)]
    for attempt in range(3):
        if subprocess.run(command).returncode == 0:
            break
    else:
        raise SystemExit(f"texto falhou após 3 tentativas: {unit['slug']}")

print(OUT / "catalogo-descoberto.json")
