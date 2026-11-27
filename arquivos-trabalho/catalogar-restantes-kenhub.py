"""Cataloga, sem coletar midia, as aulas restantes da Referencia Kenhub.

Conecta-se ao Chromium headless ja iniciado por ``nebli.kenhub.navegador`` e
grava apenas JSON privado. A execucao e idempotente: os arquivos 005--009 sao
reescritos atomicamente a partir do catalogo mestre atual.
"""
from __future__ import annotations

import json
import os
import re
import tempfile
import unicodedata
from collections import Counter
from datetime import datetime
from pathlib import Path

from playwright.sync_api import sync_playwright

from nebli.kenhub.navegador import conectar


BASE = Path.home() / "NEBLI-privado/kenhub/referencia-externa"
MASTER_DIR = BASE / "catalogo-mestre-2026-10-21"
BATCH_SIZES = (50, 50, 50, 50, 35)

# Ordem solicitada. module_order e por dominio; a insercao oficial de Pelve
# revela que as 19 aulas de Cabeca do lote 004 usaram provisoriamente ordem 7.
PAGES = (
    ("Anatomia", 1, 7, "Pelve e períneo", "pelve-e-perineo", "pelvis-and-perineum"),
    ("Anatomia", 1, 8, "Cabeça e pescoço", "cabeca-e-pescoco", "head-neck"),
    ("Anatomia", 1, 9, "Secções transversais", "seccoes-transversais", "cross-sections"),
    ("Anatomia", 1, 10, "Anatomia radiológica", "anatomia-radiologica", "radiological-anatomy"),
    ("Histologia", 2, 1, "Tipos de tecidos", "tipos-de-tecidos", "general-histology"),
    ("Histologia", 2, 2, "Sistemas corporais", "sistemas-corporais", "systems-histology"),
    ("Fisiologia", 3, 1, "Introdução", "introducao", "introduction-to-physiology"),
    ("Fisiologia", 3, 2, "Sistema muscular", "sistema-muscular", "muscular-system"),
    ("Fisiologia", 3, 3, "Sistema nervoso", "sistema-nervoso", "nervous-system"),
)

JS_UNITS = r"""()=>{let sec='',so=0,uo=0,out=[];
for(const e of document.querySelectorAll('h2,a[href*="/study/"]')){
 if(e.tagName==='H2'){sec=e.innerText.trim();so++;uo=0}
 else if(e.tagName==='A' && ['STUDY','ESTUDAR'].includes(e.innerText.trim())){
  uo++;out.push({section:sec,section_order:so,unit_order:uo,
   slug:e.getAttribute('href').split('/').pop(),
   title:e.parentElement.innerText.trim().split('\n')[0]})}}
return out}"""


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")


def atomic_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", dir=path.parent)
    try:
        with os.fdopen(fd, "w") as stream:
            json.dump(payload, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def page_units(page, locale: str, page_slug: str) -> list[dict]:
    page.goto(
        f"https://www.kenhub.com/{locale}/start/{page_slug}",
        wait_until="domcontentloaded",
        timeout=60_000,
    )
    page.wait_for_timeout(500)
    return page.evaluate(JS_UNITS)


def align(page_slug: str, en: list[dict], pt: list[dict]) -> tuple[list[dict | None], list[dict]]:
    """Alinha o indice PT ao EN sem inventar traducao para lacunas oficiais."""
    divergences: list[dict] = []
    if len(en) == len(pt):
        return list(pt), divergences
    if page_slug == "introduction-to-physiology" and (len(en), len(pt)) == (10, 2):
        divergences.append({"page": page_slug, "kind": "pt_missing_tail", "en": 10, "pt": 2,
                            "missing_en_indices": list(range(3, 11))})
        return [*pt, *([None] * 8)], divergences
    if page_slug == "muscular-system" and (len(en), len(pt)) == (8, 0):
        divergences.append({"page": page_slug, "kind": "pt_page_without_units", "en": 8, "pt": 0,
                            "missing_en_indices": list(range(1, 9))})
        return [None] * 8, divergences
    if page_slug == "nervous-system" and (len(en), len(pt)) == (24, 23):
        # O indice PT omite Functional anatomy of the cerebrum (EN #21).
        divergences.append({"page": page_slug, "kind": "pt_missing_internal", "en": 24, "pt": 23,
                            "missing_en_indices": [21], "missing_slugs": [en[20]["slug"]]})
        return [*pt[:20], None, *pt[20:]], divergences
    raise RuntimeError(f"assimetria nao catalogada em {page_slug}: EN={len(en)} PT={len(pt)}")


def prior_units() -> tuple[list[dict], dict[str, list[str]]]:
    records: list[dict] = []
    origins: dict[str, list[str]] = {}
    preferred = {
        1: "catalogo.json",
        2: "catalogo-50.json",
        3: "catalogo-50.json",
        4: "catalogo-50.json",
    }
    for number, name in preferred.items():
        path = BASE / f"lote-{number:03d}" / name
        for item in json.loads(path.read_text())["units"]:
            records.append(item)
            origins.setdefault(item["slug"], []).append(f"lote-{number:03d}")
    # O piloto de histologia foi integrado fora dos quatro catalogos.
    origins.setdefault("types-of-loose-connective-tissue", []).append("piloto-integrado")
    return records, origins


def main() -> None:
    previous, origins = prior_units()
    done = set(origins)
    all_official: list[dict] = []
    divergences: list[dict] = []
    page_counts: list[dict] = []
    with sync_playwright() as playwright:
        context = conectar(playwright)
        page = context.new_page()
        for domain, domain_order, module_order, module, module_slug, page_slug in PAGES:
            en = page_units(page, "en", page_slug)
            pt = page_units(page, "pt", page_slug)
            aligned_pt, diffs = align(page_slug, en, pt)
            divergences.extend(diffs)
            page_counts.append({"page": page_slug, "en": len(en), "pt": len(pt)})
            for source, translated in zip(en, aligned_pt):
                title = translated["title"] if translated else source["title"]
                section = translated["section"] if translated else source["section"]
                all_official.append({
                    "slug": source["slug"],
                    "title": title,
                    "title_pt": translated["title"] if translated else None,
                    "title_en": source["title"],
                    "domain": domain,
                    "domain_order": domain_order,
                    "module": module,
                    "module_slug": module_slug,
                    "module_order": module_order,
                    "section": section,
                    "section_pt": translated["section"] if translated else None,
                    "section_en": source["section"],
                    # Indices EN sao canonicos, especialmente nas assimetrias.
                    "section_order": source["section_order"],
                    "unit_order": source["unit_order"],
                    "catalog_page": page_slug,
                    "pt_available": translated is not None,
                    "source_dir": str(BASE / domain.lower() / f"{module_order:02d}-{module_slug}" /
                                      f"{source['section_order']:02d}-{source['unit_order']:02d}-{slugify(title)}"),
                })
        # Neuro e somente conjunto de exclusao/auditoria; nao entra nos lotes.
        neuro_en = page_units(page, "en", "neuroanatomy")
        neuro_pt = page_units(page, "pt", "neuroanatomy")
        page.close()

    remaining = [item for item in all_official if item["slug"] not in done]
    duplicate_official = sorted(slug for slug, count in Counter(x["slug"] for x in all_official).items() if count > 1)
    overlap_prior = sorted(set(x["slug"] for x in all_official) & set(x["slug"] for x in previous))
    overlap_neuro_remaining = sorted(set(x["slug"] for x in neuro_en) & set(x["slug"] for x in remaining))
    neuro_saved_path = Path.home() / "NEBLI-privado/kenhub/unidades-neuroanatomia.json"
    neuro_saved = json.loads(neuro_saved_path.read_text())
    neuro_current_slugs = {x["slug"] for x in neuro_en}
    neuro_saved_slugs = {x["slug"] for x in neuro_saved}
    if len(remaining) != sum(BATCH_SIZES):
        raise RuntimeError(f"catalogo restante tem {len(remaining)}, esperado {sum(BATCH_SIZES)}")
    if duplicate_official or overlap_neuro_remaining:
        raise RuntimeError(f"slug duplicado={duplicate_official}; neuro/restante={overlap_neuro_remaining}")

    # Divergencia historica objetiva: Cabeca foi numerada como modulo 7 no lote 004,
    # antes da insercao de Pelve e perineo na arvore completa.
    old_head = [x for x in previous if x.get("module_slug") == "cabeca-e-pescoco" and x.get("module_order") != 8]
    if old_head:
        divergences.append({"kind": "prior_module_order_drift", "module": "Cabeça e pescoço",
                            "official_order": 8, "prior_order": sorted({x.get('module_order') for x in old_head}),
                            "affected": len(old_head), "slugs": [x["slug"] for x in old_head]})

    cursor = 0
    batches = []
    for number, size in zip(range(5, 10), BATCH_SIZES):
        units = remaining[cursor:cursor + size]
        cursor += size
        payload = {
            "batch": number,
            "catalog_version": "2026-10-21",
            "expected_units": size,
            "final_batch": number == 9,
            "units": units,
        }
        atomic_json(BASE / f"lote-{number:03d}" / "catalogo-descoberto.json", payload)
        batches.append({"batch": number, "count": len(units), "expected_units": size,
                        "final_batch": number == 9, "first": units[0]["slug"],
                        "last": units[-1]["slug"], "by_module": dict(Counter(x["module"] for x in units))})

    report = {
        "generated_at": datetime.now().astimezone().isoformat(),
        "scope": "catalog_only_no_media_no_anki",
        "prior_catalog_units": len(previous),
        "prior_unique_slugs": len(set(x["slug"] for x in previous)),
        "pilot_extra_done": ["types-of-loose-connective-tissue"],
        "official_scope_units": len(all_official),
        "official_scope_already_done": len(overlap_prior) + 1,
        "remaining": len(remaining),
        "page_counts": page_counts,
        "remaining_by_module": dict(Counter(x["module"] for x in remaining)),
        "neuro_current": {"en": len(neuro_en), "pt": len(neuro_pt),
                          "saved": len(neuro_saved),
                          "added_since_saved": sorted(neuro_current_slugs - neuro_saved_slugs),
                          "missing_since_saved": sorted(neuro_saved_slugs - neuro_current_slugs),
                          "overlap_with_remaining": overlap_neuro_remaining},
        "batches": batches,
        "divergences": divergences,
    }
    atomic_json(MASTER_DIR / "catalogo-mestre-restante.json", {"report": report, "units": remaining})
    atomic_json(MASTER_DIR / "auditoria.json", report)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
