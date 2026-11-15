import base64, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent
sys.path.insert(0, str(R)); sys.path.insert(0, str(R.parents[1]))
import plano
from nebli.decks import Anki, escrita
from nebli import rotulos
A = Anki(); FLAG = {"verde": 3, "azul": 4, "rosa": 5}; log = []
ja = A("findNotes", query="tag:NEBLI::author::coment-1511-*")
feitos = {t.split("coment-1511-")[1] for n in A("notesInfo", notes=ja) for t in n["tags"] if "coment-1511-" in t} if ja else set()
with escrita(A, "comentarios-2026-11-15-novos", sync=False):
    A("storeMediaFile", filename="pt65-forca-semanas-v2.png", data=base64.b64encode((R/"img/pt65-forca-semanas-v2.png").read_bytes()).decode())
    for e in plano.NEW:
        if e["key"] in feitos: continue
        irm = A("notesInfo", notes=[e["irmao"]])[0]
        c0 = A("cardsInfo", cards=A("findCards", query=f"nid:{e['irmao']}"))[0]
        deck = rotulos.canonical(c0["deckName"])
        aula = [t for t in irm["tags"] if re.match(r"NEBLI::\d{4}-uc", t) or t.startswith("NEBLI::ordem::")]
        licao = [t.split("::")[1] for t in aula if not t.startswith("NEBLI::ordem::")]
        tags = aula + [f"NEBLI::cor::{l}::{e['cor']}" for l in licao] + ["NEBLI::origem::Autoral", "NEBLI::comentarios-2026-11-15", f"NEBLI::author::coment-1511-{e['key']}"]
        nid = A("addNote", note={"deckName": deck, "modelName": "NEBLI AnKing independente - v3",
                "fields": {"Text": e["text"], "Extra": e["extra"] + "<br><br>"}, "tags": tags, "options": {"allowDuplicate": True}})
        cs = A("findCards", query=f"nid:{nid}")
        for c in cs: A("setSpecificValueOfCard", card=c, keys=["flags"], newValues=[FLAG[e["cor"]]], warning_check=True)
        if c0["queue"] == -1: A("suspend", cards=cs)
        log.append({"novo": e["key"], "nid": nid, "deck": deck, "suspenso": c0["queue"] == -1})
(R/"novos.json").write_text(json.dumps(log, ensure_ascii=False, indent=1)); print(log)
