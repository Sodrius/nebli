"""Para nids AnKing, acha cópias NEBLI vivas (tag NEBLI::source::nid-<nid>). Uso: python3 copias.py nid ..."""
import sys
sys.path.insert(0, "/Users/davisousa/NEBLI")
from nebli.semantica import call
def copias(nids):
    q = " OR ".join(f'"tag:NEBLI::source::nid-{n}"' for n in nids)
    cards = call("cardsInfo", cards=call("findCards", query=f"({q})"))
    notas = {c["note"] for c in cards}
    info = {n["noteId"]: n for n in call("notesInfo", notes=list(notas))}
    out = {str(n): [] for n in nids}
    for nid, n in info.items():
        src = next(t.split("nid-")[1] for t in n["tags"] if t.startswith("NEBLI::source::nid-"))
        decks = sorted({c["deckName"].split("::")[-1][:40] for c in cards if c["note"] == nid})
        sus = all(c["queue"] == -1 for c in cards if c["note"] == nid)
        out.setdefault(src, []).append((nid, decks, "SUSP" if sus else ""))
    return out
if __name__ == "__main__":
    for k, v in copias(sys.argv[1:]).items(): print(k, v)
