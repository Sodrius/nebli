"""Depois da nebli.delta (09/11, F-20261109-CLAUDE-01): (1) nota compartilhada que saiu do plano mas já tinha sido puxada para o
deck da aula volta ao deck de origem (diário do apply), suspensa, sem as tags desta aula; (2) todo card próprio do deck vai para o
subdeck da sua estrutura (bloco da aula). Uma janela curta de escrita."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))
from nebli.decks import Anki, escrita
from nebli.rotulos import canonical as canon

A = Anki()
plan = json.loads((HERE / "plan.json").read_text())
DECK, LESSON, SHORT = plan["deck"], plan["lesson_id"], plan["short"]
SUB = [(27, "01 Medula espinal"), (40, "02 Tronco encefálico"), (54, "03 Nervos cranianos"), (62, "04 Cerebelo")]
sub_de = lambda bloco: next(nome for lim, nome in SUB if int(str(bloco).split("-")[-1]) <= lim)

origem = {}
for l in (HERE / "journal.jsonl").read_text().splitlines():
    j = json.loads(l)
    if j.get("op") == "puxado-para-reavaliar":
        origem[int(j["nid"])] = j["de"][0]


def log(**k):
    with open(HERE / "journal.jsonl", "a") as f:
        f.write(json.dumps({**k, "op": k.pop("op")}, ensure_ascii=False) + "\n")


with escrita(A, f"{SHORT.upper()} pos-delta"):
    na_aula = set(A("findNotes", query=f'"tag:NEBLI::{LESSON}"'))
    plano_sh = {int(n) for n in plan["compartilhados"]}
    receipt = json.loads((HERE / "receipt.json").read_text())
    proprias = {int(r["nid"]) for r in receipt["notes"]}
    saiu = sorted(n for n in na_aula - plano_sh - proprias if any(t.startswith("NEBLI::compartilhado::" + SHORT) for t in A("notesInfo", notes=[n])[0]["tags"]))
    for n in saiu:
        info = A("notesInfo", notes=[n])[0]
        A("removeTags", notes=[n], tags=" ".join(t for t in info["tags"] if LESSON in t or t == f"NEBLI::compartilhado::{SHORT}" or t.startswith(f"NEBLI::ordem::{SHORT}") or t == f"NEBLI::reavaliar::{LESSON}"))
        cs = [c["cardId"] for c in A("cardsInfo", cards=info["cards"]) if canon(c["deckName"]).startswith(DECK)]
        if cs and n in origem:
            A("changeDeck", cards=cs, deck=origem[n]); A("suspend", cards=cs)
        log(op="pos-delta-saiu", nid=n, de_volta=origem.get(n), cards=cs)
    mover = {}
    for n in A("notesInfo", notes=sorted(set(A("findNotes", query=f'"tag:NEBLI::{LESSON}"')) - set(saiu))):
        ordem = next((t for t in n["tags"] if t.startswith(f"NEBLI::ordem::{SHORT}-")), None)
        if not ordem:
            continue
        pos = int(ordem.rsplit("-", 1)[1])
        cs = [c["cardId"] for c in A("cardsInfo", cards=n["cards"]) if canon(c["deckName"]).startswith(DECK)]
        if cs:
            mover.setdefault(pos, []).extend(cs)
    # posição na aula → bloco: plano ordenado pelas unidades
    ordem_bloco = {}
    for e in plan["entries"]:
        ordem_bloco[int(e["ordem_tag"].rsplit("-", 1)[1]) if e.get("ordem_tag") else e["order"]] = e["bloco"]
    for n, s in plan["compartilhados"].items():
        ordem_bloco[int(s["ordem_tag"].rsplit("-", 1)[1])] = s["bloco"]
    por_sub = {}
    for pos, cs in mover.items():
        por_sub.setdefault(sub_de(ordem_bloco.get(pos, "A-62")), []).extend(cs)
    for nome, cs in por_sub.items():
        A("changeDeck", cards=cs, deck=f"{DECK}::{nome}")
        log(op="subdeck", deck=nome, n=len(cs))
    print(json.dumps({"saiu": saiu, "subdecks": {k: len(v) for k, v in por_sub.items()}}, ensure_ascii=False))
