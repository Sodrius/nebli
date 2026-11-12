"""Aplica o plano AN06 numa janela única de nebli.decks.escrita (sync=False), protegendo tela/irmãos; readback no fim.
Sem --aplicar: prepara mídia (renomes), monta o lote e mostra o resumo."""
import base64, importlib.util, json, re, sys, time
from pathlib import Path
from nebli.decks import Anki, escrita, em_tela, now
from nebli.kenhub.renomear import renomear

R = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("p", R / "plano_an06.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
P = m.P
A = Anki()
MD = Path.home() / "Library/Application Support/Anki2/User 1/collection.media"
L = "NEBLI::2026-uc07-anatomia-06-meninges-ventriculos-liquor"
BASE = "NEBLI::UC07::P1::Anatomia::06 Meninges, ventrículos e líquor"
RUN = "NEBLI::run::uc07-an06-20261112"
COR = {"io": "verde", "ak": "azul", "au": "rosa", "mig": None, "sh": None}
FLAG = {"verde": 3, "azul": 4, "rosa": 5}
AKO = json.loads((R / "busca/ak-originais.json").read_text())
IMG = 'style="width:100%;max-width:850px;height:auto"'

notas = {n["noteId"]: n for n in A("notesInfo", notes=[x["nid"] for x in P if "nid" in x])}
lote = []
for i, x in enumerate(P, 1):
    x["ordem"] = f"u7an06-{i:02d}"
    if x["t"] in ("io", "mig", "sh"):
        n = notas[x["nid"]]
        x["cards"] = n["cards"]
        if x["t"] == "mig":
            x["cor"] = "verde" if "IO" in n["modelName"] else ("azul" if any(t == "NEBLI::origem::AnKing" for t in n["tags"]) else "rosa")
        elif x["t"] == "sh":
            x["cor"] = "verde" if "Kenhub" in n["modelName"] else ("azul" if any(t == "NEBLI::origem::AnKing" for t in n["tags"]) else "rosa")
        else:
            x["cor"] = "verde"
        if x.get("nome"):
            campos = {k: v["value"] for k, v in n["fields"].items()}
            novos, midia = renomear(campos, x["nome"], R / "midia", MD)
            x["novos"], x["midia"] = novos, {k: str(v) for k, v in midia.items()}
    elif x["t"] == "ak":
        o = AKO[str(x["src"])]
        img = (o["imgs"][:1] or [""])[0]
        img = re.sub(r'\s(width|height|style)="[^"]*"', "", img).replace("<img ", f"<img {IMG} ") if img else ""
        x["extra_full"] = x["extra"] + ("<br><br>" + img if img else "")
        x["tags"] = [L, f"NEBLI::cor::{L[7:]}::azul", f"NEBLI::ordem::{x['ordem']}", RUN, "NEBLI::escopo::aula",
                     "NEBLI::origem::AnKing", f"NEBLI::source::nid-{x['src']}"] + o["tags"]
        x["cor"] = "azul"
    else:
        x["extra_full"] = x["extra"]
        x["tags"] = [L, f"NEBLI::cor::{L[7:]}::rosa", f"NEBLI::ordem::{x['ordem']}", RUN, "NEBLI::escopo::aula",
                     "NEBLI::origem::Autoral", f"NEBLI::author::u7an06-{x['key']}"]
        x["cor"] = "rosa"
from collections import Counter
print(Counter(x["t"] for x in P), "inativos", sum(1 for x in P if x.get("ativo") is False), "renomes", sum(1 for x in P if x.get("novos")))
if "--aplicar" not in sys.argv:
    raise SystemExit

rec = {"inicio": now(), "novas": {}, "protegidos": [], "erros": []}
with escrita(A, "UC07 AN06 Meninges, ventrículos e líquor", sync=False):
    prot = em_tela(A)
    for sub in sorted({x["sub"] for x in P}):
        A("createDeck", deck=f"{BASE}::{sub}")
    for x in P:
        deck = f"{BASE}::{x['sub']}"
        tags = f"{L} NEBLI::cor::{L[7:]}::{x['cor']} NEBLI::ordem::{x['ordem']} {RUN}"
        if x["t"] in ("io", "mig", "sh"):
            if x["nid"] in prot:
                rec["protegidos"].append(x["nid"]); continue
            A("addTags", notes=[x["nid"]], tags=tags)
            if x["t"] == "sh":
                continue
            for f, p in x.get("midia", {}).items():
                A("storeMediaFile", filename=f, data=base64.b64encode(Path(p).read_bytes()).decode())
            if x.get("novos"):
                A("updateNoteFields", note={"id": x["nid"], "fields": x["novos"]})
            A("changeDeck", cards=x["cards"], deck=deck)
            A("unsuspend" if x["ativo"] else "suspend", cards=x["cards"])
            if x["t"] == "io":
                info = A("cardsInfo", cards=x["cards"])
                for c in info:
                    if c.get("flags", 0) == 0:
                        A("setSpecificValueOfCard", card=c["cardId"], keys=["flags"], newValues=[3])
        else:
            nid = A("addNote", note={"deckName": deck, "modelName": "NEBLI AnKing independente - v3",
                                      "fields": {"Text": x["text"], "Extra": x["extra_full"]}, "tags": x["tags"],
                                      "options": {"allowDuplicate": True}})
            cs = A("notesInfo", notes=[nid])[0]["cards"]
            rec["novas"][x.get("key") or f"ak-{x['src']}"] = nid
            if not x["ativo"]:
                A("suspend", cards=cs)
            for c in cs:
                A("setSpecificValueOfCard", card=c, keys=["flags"], newValues=[FLAG[x["cor"]]])
    rec["fim"] = now()
(R / "aplicacao.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
cids = A("findCards", query=f'"tag:{L}"'); s = A("areSuspended", cards=cids)
print("na tag", len(cids), "ativos", s.count(False), "suspensos", s.count(True), "protegidos", rec["protegidos"])
