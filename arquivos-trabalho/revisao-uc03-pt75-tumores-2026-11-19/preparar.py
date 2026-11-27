import html
import json
import re
from pathlib import Path

import pymupdf

from conteudo import FIX, NEW, TRAD
from nebli.decks import Anki

PREFIXO_TRADUCAO = "<b>Em português</b><br>"
P = Path(__file__).resolve().parent
A = Anki()
MODEL = "NEBLI AnKing independente - v3"
SLUG = "2026-uc03-patologia-75-biologia-crescimento-tumores"
TAG = f"NEBLI::{SLUG}"
RUN = "NEBLI::run::pt75-revisao-20261119"
EXAM_IMG = "nebli-uc03-p4-2017-q14-histologia-20261119.jpg"
GRAPH_IMG = "nebli-uc03-pt74-siegel2019-mortalidade-20261119.jpg"


def read(name):
    return json.loads((P / name).read_text())


def save(name, value):
    (P / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def fields(note):
    return {k: v["value"] for k, v in note["fields"].items()}


def translated(original, translation):
    lines = [html.escape(term, quote=False) for term in translation.split("; ")]
    block = PREFIXO_TRADUCAO + "<br>".join(lines)
    return f"{block}<br><br>{original}" if original else block


def clozes(text):
    return set(re.findall(r"\{\{c(\d+)::", text))


def extract_figures():
    exam = next(Path(".cache/fontes/UC03").glob("4074*.pdf"))
    with pymupdf.open(exam) as doc:
        page = doc[2]
        clip = pymupdf.Rect(98.4, 413.2, 515.2, 566.0)
        page.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5), clip=clip).save(P / EXAM_IMG)
    slide = next(s["arquivo"] for s in read("fontes-pessoais.json") if s["id"] == "74-B")
    with pymupdf.open(slide) as doc:
        page = doc[5]
        clip = pymupdf.Rect(123, 100, 371, 486)
        page.get_pixmap(matrix=pymupdf.Matrix(1.75, 1.75), clip=clip).save(P / GRAPH_IMG)


def main():
    extract_figures()
    before = {n["noteId"]: n for n in read("antes.json")["notas"]}
    bank = {n["noteId"]: n for n in read("busca-anking.json")["notas"]}
    cards = {c["cardId"]: c for c in read("antes.json")["cards"]}
    operations = []
    review = []
    for nid in sorted(FIX.keys() | TRAD.keys()):
        old = fields(before[nid])
        changed = {}
        source = "74-B p. 8–11; nomenclatura da frente"
        if nid in FIX:
            text, extra, source = FIX[nid]
            if text is not None:
                assert clozes(text) == clozes(old["Text"]), nid
                changed["Text"] = text
            if extra is not None:
                changed["Extra"] = extra
        if nid in TRAD:
            changed["Extra"] = translated(changed.get("Extra", old["Extra"]), TRAD[nid])
        original = {k: old[k] for k in changed}
        operations.append({"id": nid, "acao": "atualiza", "antes": original, "campos": changed,
                           "fonte": source, "cards": before[nid]["cards"], "traducao": nid in TRAD})
        review.append({"id": nid, "origem": "vivo", "fonte": source,
                       "antes": {k: old[k] for k in ("Text", "Extra", "NEBLI_Comentario")},
                       "campos": {k: changed.get(k, old[k]) for k in ("Text", "Extra", "NEBLI_Comentario")}})
    blue = {"cistadenocarcinoma", "urotelio", "meningioma", "mola", "embrionario", "imaturo", "salivar-invasivo", "dez"}
    for key, goal, order, origin, text, extra, source, model, translation in NEW:
        color = "azul" if key in blue else "verde"
        tags = [TAG, RUN, "NEBLI::escopo::aula", f"NEBLI::objetivo::{goal}", f"NEBLI::ordem::pt75-{order}",
                f"NEBLI::cor::{SLUG}::{color}", f"NEBLI::author::pt75-rev-{key}"]
        operation = {"id": key, "acao": "nova", "fonte": source, "tags": tags, "flag": 4 if color == "azul" else 3}
        if origin == "Autoral":
            if key == "mucina":
                text = (f'Lung biopsy (left) and normal lung (right). Which diagnosis fits the '
                        f'<b>abnormal epithelium in the left panel</b>?<br>'
                        f'<img src="{EXAM_IMG}" style="width:100%;max-width:850px;height:auto"><br><br>'
                        '{{c1::Adenocarcinoma}}')
            if key == "contagem":
                extra += (f'<br><br><img src="{GRAPH_IMG}" style="width:100%;max-width:850px;height:auto">'
                          '<br>Blue shows observed deaths. Red estimates deaths if the peak age-specific rates had persisted.')
            operation["campos"] = {"Text": text, "Extra": extra}
            operation["modelo_autoral"] = model
            tags.append("NEBLI::origem::Autoral")
        else:
            note = bank[origin]
            assert "#AK_Other::Only_Step_2" not in note["tags"], origin
            operation["nid_fonte"] = origin
            operation["campos"] = {k: v for k, v in fields(note).items()
                                  if k not in {"NEBLI_Comentario", "NEBLI_Resposta"}}
            tags.append("NEBLI::origem::AnKing" if origin != 1794544518090 else "NEBLI::origem::Autoral")
            tags.append(f"NEBLI::source::nid-{origin}")
            tags.extend(t for t in note["tags"] if not t.startswith("NEBLI") and not t.startswith("marked"))
            # Um card existente continua no local em que está. A tag o vincula à aula.
            if key == "meningioma":
                operation["campos"]["Text"] = operation["campos"]["Text"].replace("is a(n)", "is usually a(n)")
            if note["modelName"] == MODEL:
                assert not translation
                operation["acao"] = "associa"
                operation["tags"] = [TAG, RUN, f"NEBLI::ordem::pt75-{order}", f"NEBLI::cor::{SLUG}::{color}"]
                operation["cards"] = note["cards"]
        if translation:
            operation["campos"]["Extra"] = translated(operation["campos"].get("Extra", ""), translation)
        operation["traducao"] = bool(translation)
        assert clozes(operation["campos"]["Text"]), key
        operations.append(operation)
        review.append({"id": key, "origem": origin, "fonte": source, "modelo_autoral": model,
                       "campos": {k: v for k, v in operation["campos"].items()
                                 if k in {"Text", "Extra", "NEBLI_Comentario"}},
                       "render": [str(P / name) for name in (EXAM_IMG, GRAPH_IMG)
                                  if any(name in v for v in operation["campos"].values())]})
    assert set(cards) == {cid for n in before.values() for cid in n["cards"]}
    save("mutacoes.json", operations)
    save("itens-revisor.json", review)
    print(f"{len(operations)} operações, {len(TRAD)} traduções em notas existentes")


if __name__ == "__main__":
    main()
