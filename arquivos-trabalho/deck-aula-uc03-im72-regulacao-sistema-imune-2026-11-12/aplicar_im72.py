"""Aplica o plano da 72 numa janela de nebli.decks.escrita (sync=False), protegendo tela/irmãos. Sem --aplicar: resumo."""
import importlib.util, json, re, sys
from pathlib import Path
from nebli.decks import Anki, escrita, em_tela, now
R = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("p", R / "plano_im72.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
P = m.P; A = Anki()
L = "NEBLI::2026-uc03-imunologia-72-regulacao-sistema-imune"
DECK = "NEBLI::UC03::P4::Imunologia::72 Regulação do sistema imune"
RUN = "NEBLI::run::uc03-im72-20261112"
FLAG = {"verde": 3, "azul": 4, "rosa": 5}
IMG = 'style="width:100%;max-width:850px;height:auto"'
srcs = [x["src"] for x in P if x["t"] == "ak"]
orig = {n["noteId"]: n for n in A("notesInfo", notes=srcs)}
for i, x in enumerate(P, 1):
    x["ordem"] = f"im72-{i:02d}"
    if x["t"] == "ak":
        o = orig[x["src"]]; imgs = re.findall(r"<img[^>]+>", o["fields"]["Extra"]["value"])
        img = re.sub(r'\s(width|height|style)="[^"]*"', "", imgs[0]).replace("<img ", f"<img {IMG} ") if imgs else ""
        x["extra_full"] = x["extra"] + ("<br><br>" + img if img else "")
        x["tags"] = [L, f"NEBLI::cor::{L[7:]}::{x['cor']}", f"NEBLI::ordem::{x['ordem']}", RUN, "NEBLI::escopo::aula", "NEBLI::origem::AnKing", f"NEBLI::source::nid-{x['src']}"] + [t for t in o["tags"] if t.startswith("#AK")]
    elif x["t"] == "au":
        x["extra_full"] = x["extra"]
        x["tags"] = [L, f"NEBLI::cor::{L[7:]}::{x['cor']}", f"NEBLI::ordem::{x['ordem']}", RUN, "NEBLI::escopo::aula", "NEBLI::origem::Autoral", f"NEBLI::author::im72-{x['key']}"]
from collections import Counter
print(Counter(x["t"] for x in P))
if "--aplicar" not in sys.argv:
    raise SystemExit
rec = {"inicio": now(), "novas": {}, "puxados": [], "protegidos": []}
with escrita(A, "UC03 72 Regulação do sistema imune", sync=False):
    prot = em_tela(A)
    A("createDeck", deck=DECK)
    for x in P:
        if x["t"] == "sh":
            if x["nid"] in prot:
                rec["protegidos"].append(x["nid"]); continue
            n = A("notesInfo", notes=[x["nid"]])[0]
            cor = "verde" if any("HighYield" in t and ("1-" in t or "2-" in t) for t in n["tags"]) else "azul"
            if L in n["tags"]: continue
            A("addTags", notes=[x["nid"]], tags=f"{L} NEBLI::cor::{L[7:]}::{cor} NEBLI::ordem::{x['ordem']} {RUN}")
            sus = [c for c, s in zip(n["cards"], A("areSuspended", cards=n["cards"])) if s]
            if sus:  # puxar_suspensos (F-20261110-CLAUDE-03)
                A("changeDeck", cards=sus, deck=DECK); A("unsuspend", cards=sus)
                A("addTags", notes=[x["nid"]], tags=f"NEBLI::reavaliar::{L[7:]}"); rec["puxados"] += sus
        else:
            q = f'"tag:NEBLI::author::im72-{x["key"]}"' if x["t"] == "au" else f'"tag:{L}" "tag:NEBLI::source::nid-{x["src"]}"'
            ex = A("findNotes", query=q)
            if ex:
                nid = ex[0]; A("updateNoteFields", note={"id": nid, "fields": {"Text": x["text"], "Extra": x["extra_full"]}})
            else:
                nid = A("addNote", note={"deckName": DECK, "modelName": "NEBLI AnKing independente - v3",
                                          "fields": {"Text": x["text"], "Extra": x["extra_full"]}, "tags": x["tags"], "options": {"allowDuplicate": True}})
            rec["novas"][x.get("key") or f"ak-{x['src']}"] = nid
            for c in A("notesInfo", notes=[nid])[0]["cards"]:
                try:
                    A("setSpecificValueOfCard", card=c, keys=["flags"], newValues=[FLAG[x["cor"]]])
                except RuntimeError:
                    rec.setdefault("flags_pendentes", []).append([c, FLAG[x["cor"]]])
    rec["fim"] = now()
(R / "aplicacao.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
cids = A("findCards", query=f'"tag:{L}"'); s = A("areSuspended", cards=cids)
print("na tag", len(cids), "ativos", s.count(False), "suspensos", s.count(True), rec)
