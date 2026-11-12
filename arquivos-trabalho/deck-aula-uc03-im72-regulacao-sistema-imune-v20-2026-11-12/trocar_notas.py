"""Autorizado por Davi (12/11): apaga, com backup, as 13 notas criadas direto hoje na 72 (0 revisões, 0 comentários)
e tira as tags de ordem antigas (im72-NN) das associadas, para o apply do molde instalar o plano v20."""
import json, sys
from pathlib import Path
from nebli.decks import Anki, escrita, em_tela, now
R = Path(__file__).resolve().parent
OLD = Path("arquivos-trabalho/deck-aula-uc03-im72-regulacao-sistema-imune-2026-11-12/aplicacao.json")
A = Anki()
ns = list(json.loads(OLD.read_text())["novas"].values())
info = A("notesInfo", notes=ns)
cards = A("cardsInfo", cards=[c for n in info for c in n["cards"]])
assert len(info) == 13 and all(c["reps"] == 0 for c in cards), "nota com histórico: parar"
assert not any(n["fields"].get("NEBLI_Comentario", {}).get("value", "").strip() for n in info), "nota com comentário: parar"
bk = Path("arquivos-trabalho/backups-apagadas") / f"uc03-im72-direto-{now()[:10]}.json"
bk.parent.mkdir(exist_ok=True); bk.write_text(json.dumps({"notas": info, "cards": cards}, ensure_ascii=False))
L = "NEBLI::2026-uc03-imunologia-72-regulacao-sistema-imune"
sh = A("findNotes", query=f'"tag:{L}"')
sh = [n for n in sh if n not in ns]
import re
PLANO_SH = {int(x) for x in re.findall(r"sh\((\d+),", (R / "spec.py").read_text())}
print("fora do plano", [n for n in sh if n not in PLANO_SH])
print("apagar", len(ns), "backup", bk, "associadas", len(sh))
if "--aplicar" not in sys.argv: raise SystemExit
with escrita(A, "UC03 72: trocar notas diretas pelo apply v20", sync=False):
    assert not (set(ns) & em_tela(A)), "nota em tela"
    A("deleteNotes", notes=ns)
    for n in A("notesInfo", notes=sh):
        old = " ".join(t for t in n["tags"] if t.startswith("NEBLI::ordem::im72-") or t == "NEBLI::run::uc03-im72-20261112")
        plano = {e["nid"] for e in json.loads((R / "plan.json").read_text()).get("compartilhados", [])} or PLANO_SH
        if n["noteId"] not in plano:
            old += " " + " ".join(t for t in n["tags"] if t == L or t.startswith("NEBLI::cor::2026-uc03-imunologia-72"))
        if old.strip(): A("removeTags", notes=[n["noteId"]], tags=old.strip())
print("feito")
