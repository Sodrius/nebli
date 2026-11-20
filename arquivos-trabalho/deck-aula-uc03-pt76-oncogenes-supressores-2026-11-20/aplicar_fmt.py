# -*- coding: utf-8 -*-
"""Aplica no Anki vivo as correções do conferente de formatação final (uma janela curta de escrita)."""
import json, sys, time
sys.path.insert(0, "/Users/davisousa/NEBLI")
from nebli.decks import Anki, escrita

d = json.load(open("formatacao-final.json"))
por_nota = {}
for r in d["reprovados"]:
    por_nota.setdefault(r["nid"], {})[r["campo"]] = r["correcao"]
# figura nova da incidência por idade
anki = Anki()
with escrita(anki, "UC03 76 formatação final", sync=False):
    anki("storeMediaFile", filename="pt76-incidencia-idade.png", path=str(__import__("pathlib").Path("img/pt76-incidencia-idade.png").resolve()))
    aplicadas = 0
    for nid, campos in por_nota.items():
        anki("updateNoteFields", note={"id": nid, "fields": campos})
        aplicadas += 1
        time.sleep(0.05)
print(json.dumps({"notas_corrigidas": aplicadas, "campos": sum(len(v) for v in por_nota.values())}))
