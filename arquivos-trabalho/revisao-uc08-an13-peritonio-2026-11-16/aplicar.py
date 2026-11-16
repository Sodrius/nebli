"""Aplica spec.json (revisão do deck UC08 Anatomia 13 Cavidade abdominal e peritônio) no Anki vivo, numa janela de escrita.

    /usr/bin/python3 arquivos-trabalho/revisao-im67-mucosas-2026-11-15/aplicar.py [--simular]

Preserva IDs, histórico, bandeiras e comentários: reescrita = updateNoteFields; retirada = suspensão + tag;
nada é apagado. A nota na tela de Davi (e irmãos) fica para depois (pendentes.json); rodar de novo é idempotente.
Diário em journal.jsonl; recibo em receipt.json.
"""
import base64, json, sys, time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki, escrita, em_tela  # noqa: E402

RUN = Path(__file__).parent
S = json.loads((RUN / "spec.json").read_text())
LESSON, DECK = S["lesson"], S["deck"]
TAG, SHORT = f"NEBLI::{LESSON}", "an13"
FLAG = {"verde": 3, "azul": 4, "rosa": 5}
MODEL = "NEBLI AnKing independente - v3"
SIM = "--simular" in sys.argv
_A = Anki()


def A(action, **p):
    for _ in range(60):
        try:
            return _A(action, **p)
        except RuntimeError as err:
            if "operation is active" not in str(err):
                raise
            time.sleep(10)
    raise SystemExit("Anki ocupado por 10 min")


journal = (RUN / "journal.jsonl").open("a")


def log(**k):
    k["at"] = datetime.now(timezone.utc).isoformat()
    journal.write(json.dumps(k, ensure_ascii=False) + "\n"); journal.flush()


rec_path = RUN / "receipt.json"
rec = json.loads(rec_path.read_text()) if rec_path.exists() else {"novas": {}, "feito": []}


def feito(op):
    return op in rec["feito"]


def marca(op):
    rec["feito"].append(op); rec_path.write_text(json.dumps(rec, ensure_ascii=False, indent=1))


def main():
    tela = em_tela(A)
    pend = []
    print("nota na tela:", tela)
    if SIM:
        print(json.dumps({k: len(S[k]) for k in ("new", "edit", "sh_new", "sh_out", "retirar", "ordem")}))
        return
    with escrita(A, "rev-an13-peritonio", sync=True):
        # 1. mídia
        for nome, caminho in S["midia"]:
            if feito(f"midia:{nome}"):
                continue
            A("storeMediaFile", filename=nome, data=base64.b64encode((RUN / caminho).read_bytes()).decode())
            log(op="midia", f=nome); marca(f"midia:{nome}")
        # 2. reescritas
        for nid, campos in S["edit"].items():
            op = f"edit:{nid}"
            if feito(op):
                continue
            if int(nid) in tela:
                pend.append(op); continue
            antes = A("notesInfo", notes=[int(nid)])[0]["fields"]
            A("updateNoteFields", note={"id": int(nid), "fields": campos})
            log(op="edit", nid=int(nid), antes={k: antes[k]["value"] for k in campos}, depois=campos); marca(op)
        # 3. notas novas
        for key, e in S["new"].items():
            op = f"new:{key}"
            if feito(op):
                continue
            tags = [TAG, f"NEBLI::cor::{LESSON}::{e['cor']}", "NEBLI::escopo::aula", "NEBLI::origem::Autoral",
                    "NEBLI::run::uc08-an13-20261116r", f"NEBLI::author::uc08-an13-{key}"]
            nid = A("addNote", note={"deckName": DECK, "modelName": MODEL,
                                     "fields": {"Text": e["Text"], "Extra": e["Extra"]}, "tags": tags,
                                     "options": {"allowDuplicate": True}})
            cards = A("findCards", query=f"nid:{nid}")
            for c in cards:
                A("setSpecificValueOfCard", card=c, keys=["flags"], newValues=[FLAG[e["cor"]]], warning_check=True)
            rec["novas"][key] = nid
            log(op="new", key=key, nid=nid, cards=cards); marca(op)
        # 4. associações novas
        for nid, s in S["sh_new"].items():
            op = f"sh:{nid}"
            if feito(op):
                continue
            A("addTags", notes=[int(nid)], tags=f"{TAG} NEBLI::compartilhado::{SHORT} NEBLI::cor::{LESSON}::{s['cor']}")
            log(op="sh", nid=int(nid), cor=s["cor"]); marca(op)
        # 5. saem desta aula (só as tags da 67)
        for nid, motivo in S["sh_out"].items():
            op = f"out:{nid}"
            if feito(op):
                continue
            n = A("notesInfo", notes=[int(nid)])[0]
            tirar = [t for t in n["tags"] if t == TAG or t == f"NEBLI::compartilhado::{SHORT}"
                     or t.startswith(f"NEBLI::cor::{LESSON}::") or t.startswith(f"NEBLI::ordem::{SHORT}-")]
            if tirar:
                A("removeTags", notes=[int(nid)], tags=" ".join(tirar))
            log(op="sh_out", nid=int(nid), tags=tirar, motivo=motivo); marca(op)
        # 6. retiradas (suspensas, nada apagado)
        for nid, motivo in S["retirar"].items():
            op = f"ret:{nid}"
            if feito(op):
                continue
            if int(nid) in tela:
                pend.append(op); continue
            cards = A("findCards", query=f"nid:{nid}")
            A("suspend", cards=cards)
            A("addTags", notes=[int(nid)], tags=f"NEBLI::retirado::{motivo}")
            log(op="retirar", nid=int(nid), cards=cards, motivo=motivo); marca(op)
        # 7. ordem
        nids = [rec["novas"].get(k) or int(k) for k in S["ordem"]]
        for i, nid in enumerate(nids, 1):
            n = A("notesInfo", notes=[nid])[0]
            velhas = [t for t in n["tags"] if t.startswith(f"NEBLI::ordem::{SHORT}-")]
            nova = f"NEBLI::ordem::{SHORT}-{i:02d}"
            if velhas != [nova]:
                if velhas:
                    A("removeTags", notes=[nid], tags=" ".join(velhas))
                A("addTags", notes=[nid], tags=nova)
        log(op="ordem", n=len(nids))
        # 8. comentários atendidos e comandos resolvidos
        for nid in S["corrigido"]:
            op = f"corr:{nid}"
            if feito(op):
                continue
            if nid in tela:
                pend.append(op); continue
            v = A("notesInfo", notes=[nid])[0]["fields"]["NEBLI_Comentario"]["value"]
            A("updateNoteFields", note={"id": nid, "fields": {"NEBLI_Comentario": v + "<br>CORRIGIDO, 15, 11, 26."}})
            log(op="corrigido", nid=nid); marca(op)
        for nid, cmds in S["comandos"].items():
            op = f"cmd:{nid}"
            if feito(op):
                continue
            A("removeTags", notes=[int(nid)], tags=" ".join(f"NEBLI::comando::{c}" for c in cmds))
            log(op="comando", nid=int(nid), cmds=cmds); marca(op)
    (RUN / "pendentes.json").write_text(json.dumps(pend, ensure_ascii=False))
    print("feito:", len(rec["feito"]), "pendentes (nota na tela):", pend)


if __name__ == "__main__":
    main()
