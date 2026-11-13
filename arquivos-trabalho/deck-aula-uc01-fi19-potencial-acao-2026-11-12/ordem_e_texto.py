"""Acerta no vivo as tags de ordem (as notas novas deslocaram a sequência) e o texto do nav-estados (um só índice)."""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE.parents[1]))
from nebli.decks import Anki, escrita
A = Anki(); plan = json.loads((HERE / "plan.json").read_text())
nid = {x["key"]: x["nid"] for x in json.loads((HERE / "receipt.json").read_text())["notes"]}
with escrita(A, "uc01-fi19 ordem", sync=False):
    for e in plan["entries"]:
        n = nid[e["key"]]; live = A("notesInfo", notes=[n])[0]
        velhas = [t for t in live["tags"] if t.startswith("NEBLI::ordem::fi19")]
        novas = [t for t in e["tags"] if t.startswith("NEBLI::ordem::fi19")]
        if set(velhas) != set(novas):
            if velhas: A("removeTags", notes=[n], tags=" ".join(velhas))
            A("addTags", notes=[n], tags=" ".join(novas))
        if e["key"] == "nav-estados" and live["fields"]["Text"]["value"] != e["fields"]["Text"]:
            A("updateNoteFields", note={"id": n, "fields": {"Text": e["fields"]["Text"]}})
    for k, s in plan["compartilhados"].items():
        live = A("notesInfo", notes=[int(k)])[0]
        velhas = [t for t in live["tags"] if t.startswith("NEBLI::ordem::fi19")]
        if velhas != [s["ordem_tag"]]:
            if velhas: A("removeTags", notes=[int(k)], tags=" ".join(velhas))
            A("addTags", notes=[int(k)], tags=s["ordem_tag"])
print("ok")
