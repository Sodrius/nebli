"""F-20261031-CLAUDE-03: cards pedidos por Davi em aulas já entregues (BT03 e MB50). As aulas antigas não passam nos gates de fontes
posteriores, então os cards entram como correção pontual (MEMORY, pipeline de correção): mesmas entradas do plan.json recém-construído
(campos, modelo, tags, cores), uma escrita curta por nebli.decks.escrita(), readback dos campos. Recibo em avulsos-31-10.json de cada corrida.
    /usr/bin/python3 instalar-avulsos-2026-10-31.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from nebli.decks import Anki, escrita  # noqa: E402

PEDIDOS = {"deck-aula-uc08-bt03-estrutura-estomago-2026-10-02": ["tronco-istmo", "eec-organizador"],
           "deck-aula-uc03-mb50-micoses-sistemicas-v2-2026-10-16": ["integrador-sistemicas"]}
A = Anki()
with escrita(A, "cards pedidos por Davi 31/10 (BT03, MB50)", sync=False):
    for run, keys in PEDIDOS.items():
        plan = json.loads((HERE / run / "plan.json").read_text(encoding="utf-8"))
        E = {e["key"]: e for e in plan["entries"]}
        feitos = []
        for k in keys:
            e = E[k]
            ja = A("findNotes", query=f'"tag:{plan["deck"] and "NEBLI::" + plan["lesson_id"]}" "Text:{e["fields"]["Text"][:40]}*"')
            if ja:
                feitos.append({"key": k, "nid": ja[0], "ja_existia": True}); continue
            nid = A("addNote", note={"deckName": plan["deck"], "modelName": e["model"], "fields": e["fields"], "tags": e["tags"],
                                     "options": {"allowDuplicate": True}})
            cards = A("cardsInfo", cards=A("findCards", query=f"nid:{nid}"))
            for c in cards:
                flag = next(x["flag"] for x in e["cards"] if x["ord"] == c["ord"])
                A("setSpecificValueOfCard", card=c["cardId"], keys=["flags"], newValues=[flag], warning_check=True)
            n = A("notesInfo", notes=[nid])[0]
            ok = all(n["fields"][f]["value"] == v for f, v in e["fields"].items())
            feitos.append({"key": k, "nid": nid, "cartas": len(cards), "campos_ok": ok})
        (HERE / run / "avulsos-31-10.json").write_text(json.dumps(feitos, ensure_ascii=False, indent=1), encoding="utf-8")
        print(run[:40], feitos)
