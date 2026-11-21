"""Instala no Anki a revisão pós-entrega de uma aula já instalada (F-20261113-CLAUDE-01/03/04).

    /usr/bin/python3 -m nebli.rpe_instalar <corrida> [--simular]

Compara o plan.json atual com o receipt.json da instalação e, numa única janela de escrita (`nebli.decks.escrita`):
- entrada nova do plano → addNote no deck da aula, bandeira da cor, fila na ordem da lâmina e **suspensa** se a aula é
  antiga (o recibo diz que o deck entrou suspenso);
- entrada que já existe e mudou → atualiza campos só se nenhum card dela tiver revisão; tags de ordem/cor/aula seguem o
  plano, tags pessoais ficam;
- compartilhado novo → tags da aula, cor e ordem (como o apply.py);
- compartilhado que saiu do plano → só tira as tags desta aula (não move, não suspende);
- entrada instalada que saiu do plano → suspensa com `NEBLI::retirado::<motivo do plano ou rpe>`, nada apagado.
Nunca toca nota em tela. Atualiza receipt.json (notas novas, readback) e grava o diário em journal.jsonl.
"""
import argparse, json, sys
from datetime import datetime, timezone
from pathlib import Path

from nebli.decks import Anki, escrita, em_tela
from nebli.rotulos import arvore, canonical

FLAG = {"verde": 3, "azul": 4, "rosa": 5}
RANK = {3: 3, 4: 2, 5: 1}


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("corrida"); ap.add_argument("--simular", action="store_true")
    ap.add_argument("--retirado", default="rpe-fora-da-aula")
    a = ap.parse_args(argv)
    run = Path(a.corrida); plan = json.loads((run / "plan.json").read_text()); rec = json.loads((run / "receipt.json").read_text())
    rp = run / "revisao-profunda"  # 20/11: plano refeito do spec desfaria correção feita só no vivo; exigir a mescla de três vias
    if (rp / "estado.json").exists():
        est = json.loads((rp / "estado.json").read_text())
        mz = json.loads((rp / "mesclagem.json").read_text()) if (rp / "mesclagem.json").exists() else {}
        if plan["selection_hash"] != est.get("plan_hash_instalado") and mz.get("plan_hash") != plan["selection_hash"]:
            raise SystemExit("revisão profunda aberta: rode `python3 -m nebli.revisao_profunda mesclar <corrida>` depois do build; nada escrito")
    _A = Anki()

    def A(action, **p):  # sync/escrita de outra sessão: esperar a coleção liberar e repetir
        import time
        for _ in range(60):
            try:
                return _A(action, **p)
            except RuntimeError as err:
                if "operation is active" not in str(err): raise
                time.sleep(10)
        raise SystemExit("Anki ocupado por 10 min")
    mp = run / "retirado-motivos.json"; motivos = json.loads(mp.read_text()) if mp.exists() else {}
    DECK = arvore(plan["deck"]); LESSON = plan["lesson_id"]; TAG = f"NEBLI::{LESSON}"
    inst = {n["key"]: n["nid"] for n in rec["notes"]}
    ent = {e["key"]: e for e in plan["entries"]}
    novas = [e for e in plan["entries"] if e["key"] not in inst]
    mudadas = [k for k in ent if k in inst]
    saidas = [k for k in inst if k not in ent]
    sh_plan = {int(k): v for k, v in plan["compartilhados"].items()}
    sh_rec = set(rec.get("compartilhados_tag", []))
    sh_novos = [n for n in sh_plan if n not in sh_rec]
    sh_saidos = [n for n in sh_rec if n not in sh_plan]
    cards_inst = [c for n in A("notesInfo", notes=list(inst.values())) if n for c in n["cards"]] if inst else []
    suspenso = bool(cards_inst) and all(c.get("queue") == -1 for c in A("cardsInfo", cards=cards_inst))
    print(json.dumps({"novas": [e["key"] for e in novas], "ja_instaladas": len(mudadas), "saidas": saidas, "compartilhados_novos": sh_novos,
                      "compartilhados_saidos": sh_saidos, "aula_suspensa": suspenso}, ensure_ascii=False))
    if a.simular:
        return
    journal = (run / "journal.jsonl").open("a")
    def log(**k):
        k["at"] = datetime.now(timezone.utc).isoformat(); journal.write(json.dumps(k, ensure_ascii=False) + "\n"); journal.flush()
    cfg = json.loads((Path(__file__).parents[1] / "config" / "fila-novos.json").read_text())
    BASE = cfg["faixas"].get(plan["short"], 0)
    import time
    for _ in range(40):  # outra sessão em sync/escrita: esperar a coleção liberar
        try:
            tela = set(em_tela(A)); break
        except RuntimeError as err:
            if "operation is active" not in str(err): raise
            time.sleep(15)
    else:
        raise SystemExit("Anki ocupado por 10 min; nada escrito")
    problems = []
    pend_flag = rec.setdefault("flags_pendentes", [])  # editor aberto no Anki recusa setSpecificValueOfCard: guardar e seguir

    def flag_card(card, flag):
        try:
            A("setSpecificValueOfCard", card=card, keys=["flags"], newValues=[flag], warning_check=True)
            return True
        except RuntimeError as err:
            if "affected editor" not in str(err): raise
            pend_flag.append({"card": card, "flag": flag}); return False
    with escrita(A, f"{plan['short'].upper()} rpe {plan['run_id']}"):
        for name, rel in plan.get("media", {}).items():
            if not A("retrieveMediaFile", filename=name):
                import base64
                A("storeMediaFile", filename=name, data=base64.b64encode((run / rel).read_bytes()).decode()); log(op="media", file=name)
        for e in novas:
            nid = A("addNote", note={"deckName": DECK, "modelName": e["model"], "fields": e["fields"], "tags": e["tags"], "options": {"allowDuplicate": True}})
            rec["notes"].append({"key": e["key"], "nid": nid}); log(op="rpe-addNote-criada", key=e["key"], nid=nid)
            cards = A("cardsInfo", cards=A("findCards", query=f"nid:{nid}"))
            for c in cards:
                flag = next(x["flag"] for x in e["cards"] if x["ord"] == c["ord"])
                flag_card(c["cardId"], flag)
                try:
                    A("setSpecificValueOfCard", card=c["cardId"], keys=["due"], newValues=[BASE + e["order"] * 10 + c["ord"]], warning_check=True)
                except RuntimeError:
                    pass
            if suspenso:
                A("suspend", cards=[c["cardId"] for c in cards])
            log(op="rpe-addNote", key=e["key"], nid=nid, suspenso=suspenso)
        for k in mudadas:
            e = ent[k]; nid = inst[k]
            if nid in tela:
                problems.append(f"{k} em tela, não alterado"); continue
            n = A("notesInfo", notes=[nid])[0]
            difs = {f: v for f, v in e["fields"].items() if n["fields"].get(f, {}).get("value") != v}
            if difs:
                if any(c["reps"] > 0 for c in A("cardsInfo", cards=n["cards"])):
                    problems.append(f"{k} tem revisão: campos não alterados")
                else:
                    A("updateNoteFields", note={"id": nid, "fields": difs}); log(op="rpe-updateFields", key=k, nid=nid, campos=sorted(difs))
            velhas = [t for t in n["tags"] if (t.startswith(f"NEBLI::ordem::{plan['short']}-") or t.startswith(f"NEBLI::cor::{LESSON}::")) and t not in e["tags"]]  # só a ordem DESTA aula: a nota pode ser associada em outra (15/11)
            faltam = [t for t in e["tags"] if t not in n["tags"]]
            if velhas: A("removeTags", notes=[nid], tags=" ".join(velhas))
            if faltam: A("addTags", notes=[nid], tags=" ".join(faltam))
            if velhas or faltam: log(op="rpe-tags", key=k, nid=nid, tira=velhas, poe=faltam)
            for c in A("cardsInfo", cards=n["cards"]):
                want = next((x["flag"] for x in e["cards"] if x["ord"] == c["ord"]), None)
                if want and (c["flags"] in RANK or (c["flags"] == 0 and c["reps"] == 0)) and c["flags"] != want:
                    flag_card(c["cardId"], want)
        for k in saidas:
            nid = inst[k]
            if nid in tela:
                problems.append(f"{k} em tela, não retirado"); continue
            n = A("notesInfo", notes=[nid])[0]
            if not n or "cards" not in n:  # já apagada (retirada antes e apagada com backup): nada a fazer
                log(op="rpe-retirado-ja-apagado", key=k, nid=nid); continue
            motivo = motivos.get(str(nid), a.retirado)  # retirado-motivos.json da corrida: motivo por nota (ex.: clinica-uc01)
            A("suspend", cards=n["cards"]); A("addTags", notes=[nid], tags=f"NEBLI::retirado::{motivo}")
            log(op="rpe-retirado", key=k, nid=nid, tag=f"NEBLI::retirado::{motivo}")
        for nid in sh_novos:
            s = sh_plan[nid]
            A("addTags", notes=[nid], tags=f"{TAG} NEBLI::compartilhado::{plan['short']} NEBLI::cor::{LESSON}::{s['cor']} {s['ordem_tag']}")
            log(op="rpe-compartilhado-novo", nid=nid)
        for nid in [n for n in sh_plan if n not in sh_novos]:  # associada que ficou: posição pode ter mudado com os cards novos
            n = A("notesInfo", notes=[nid])[0]
            velhas = [t for t in n["tags"] if t.startswith(f"NEBLI::ordem::{plan['short']}-") and t != sh_plan[nid]["ordem_tag"]]
            if velhas: A("removeTags", notes=[nid], tags=" ".join(velhas))
            if sh_plan[nid]["ordem_tag"] not in n["tags"]: A("addTags", notes=[nid], tags=sh_plan[nid]["ordem_tag"])
            if velhas: log(op="rpe-ordem-compartilhado", nid=nid, tira=velhas, poe=sh_plan[nid]["ordem_tag"])
        for nid in sh_saidos:
            n = A("notesInfo", notes=[nid])[0]
            if not n or "tags" not in n: continue  # associada já apagada
            tags = [t for t in n["tags"] if t == TAG or t == f"NEBLI::compartilhado::{plan['short']}" or t.startswith(f"NEBLI::cor::{LESSON}::")
                    or t.startswith(f"NEBLI::ordem::{plan['short']}-")]
            if tags: A("removeTags", notes=[nid], tags=" ".join(tags))
            log(op="rpe-compartilhado-saido", nid=nid, tags=tags)
        rec["compartilhados_tag"] = sorted(sh_plan)
        # readback
        for e in plan["entries"]:
            nid = next(n["nid"] for n in rec["notes"] if n["key"] == e["key"])
            n = A("notesInfo", notes=[nid])[0]
            if any(n["fields"][f]["value"] != v for f, v in e["fields"].items()): problems.append(f"campos {e['key']}")
            for c in A("cardsInfo", cards=n["cards"]):
                if canonical(c["deckName"]) != DECK: problems.append(f"deck {e['key']}")
        rec["notes"] = [n for n in rec["notes"] if n["key"] in ent] + [{"key": k, "nid": inst[k], "retirado": True} for k in saidas]
        rec["selection_hash"] = plan["selection_hash"]; rec["cards_new_lesson"] = sum(len(e["cards"]) for e in plan["entries"])
        feitos = []
        for x in list(pend_flag):  # segunda tentativa no fim da janela
            if flag_card(x["card"], x["flag"]): feitos.append(x)
        rec["flags_pendentes"] = [x for x in pend_flag if x not in feitos]
        dedup = {(x["card"], x["flag"]) for x in rec["flags_pendentes"]}
        rec["flags_pendentes"] = [{"card": c, "flag": f} for c, f in sorted(dedup)]
        if rec["flags_pendentes"]: problems.append(f"{len(rec['flags_pendentes'])} bandeiras pendentes (editor aberto no Anki): rodar de novo depois")
        rec["expected"] = plan["totais"]["cards"]; rec["problems"] = problems; rec["rpe_at"] = datetime.now(timezone.utc).isoformat()
        (run / "receipt.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
        (run / "plan-aplicado.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1))
    print(json.dumps({"novas": len(novas), "retiradas": len(saidas), "problems": problems}, ensure_ascii=False))
    if problems:
        sys.exit(1)
    from nebli.cores_drive import depois_de_instalar
    depois_de_instalar(A, run)


if __name__ == "__main__":
    main()
