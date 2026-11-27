"""Instala a aula (plan.json) com lock, diário, snapshot e readback. Uso: apply.py"""
import base64, json, re, sys
from datetime import datetime, timezone
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))
from nebli.decks import Anki, escrita
from nebli.rotulos import canonical

A = Anki(); plan = json.loads((HERE / "plan.json").read_text())
DECK, LESSON, LESSON_TAG = plan["deck"], plan["lesson_id"], f'NEBLI::{plan["lesson_id"]}'
RANK = {3: 3, 4: 2, 5: 1}  # verde > azul > rosa
FLAG = {"verde": 3, "azul": 4, "rosa": 5}

_RECUSADOS = []


def set_due(A, card, due):
    """Fila de novos na ordem dos slides. AnkiConnect recente recusa `due` ("protected state", 14/10): o card entra em
    _RECUSADOS e pedir_reposicao() pede ao add-on nebli_decks o reposicionamento nativo (executa fora da tela de revisão)."""
    try:
        A("setSpecificValueOfCard", card=card, keys=["due"], newValues=[due], warning_check=True)
    except RuntimeError as err:
        if "protected state" not in str(err): raise
        _RECUSADOS.append((due, card))


def pedir_reposicao(deck):
    if not _RECUSADOS:
        return None
    pedido = Path(__file__).resolve().parents[2] / "arquivos-trabalho" / "anki-acao-pedido.json"
    if pedido.exists():
        raise SystemExit(f"Já há um pedido pendente para o add-on ({pedido}); repetir depois que ele for consumido")
    ordem = sorted(_RECUSADOS)
    pedido.write_text(json.dumps({"acao": "reposicionar", "deck": deck, "inicio": ordem[0][0], "cards": [c for _, c in ordem]}))
    return len(ordem)

def faixa(short):
    """Faixa da aula na fila de novos (config/fila-novos.json); aula nova recebe o próximo bloco livre e fica registrada."""
    cfg_path = HERE.parents[1] / "config" / "fila-novos.json"
    cfg = json.loads(cfg_path.read_text())
    if short not in cfg["faixas"]:
        cfg["faixas"][short] = max(cfg["faixas"].values(), default=0) + 20000
        cfg_path.write_text(json.dumps(cfg, indent=1))
    return cfg["faixas"][short]


BASE = faixa(plan["short"])  # faixa da aula na fila de novos
journal = (HERE / "journal.jsonl").open("a")
canon = canonical



def log(**k):
    k["at"] = datetime.now(timezone.utc).isoformat(); journal.write(json.dumps(k, ensure_ascii=False) + "\n"); journal.flush()


def ensure_clones():
    """Clona os tipos NEBLI v1 (sem NEBLI_Comentario) em v2 com o campo ao fim; tipo novo não muda o esquema dos existentes."""
    for new, old in plan.get("clones", {}).items():
        if new in A("modelNames"):
            continue
        t = A("modelTemplates", modelName=old)
        A("createModel", modelName=new, inOrderFields=A("modelFieldNames", modelName=old) + ["NEBLI_Comentario"],
          css=A("modelStyling", modelName=old)["css"], isCloze=any("{{cloze:" in v["Front"] for v in t.values()),
          cardTemplates=[{"Name": k, "Front": v["Front"], "Back": v["Back"]} for k, v in t.items()])
        got = A("modelTemplates", modelName=new)
        if list(got) != list(t) or any(got[k] != t[k] for k in t):
            raise SystemExit(f"clone {new}: templates divergem de {old}")
        log(op="createModel", model=new, clone_of=old)


def gate_duro():
    """F-20261015-CLAUDE-06: nada é instalado sem os gates duros do pipeline AnKing-primeiro (busca nos 3 caminhos em todos os
    acervos, matriz de cobertura, prova de lacuna e rechecagem de cada autoral, irmãos completos)."""
    from nebli import gates
    if not gates.pipeline_novo(HERE, plan):
        return
    falhas = [label for label, ok in gates.cobertura_anking(HERE, plan) if ok is not True]
    if falhas:
        raise SystemExit("Gate duro reprovado — não instalar:\n  " + "\n  ".join(falhas))


def main():
    gate_duro()
    with escrita(A, f"{plan['short'].upper()} {plan['run_id']}"):
        ensure_clones()
        shared_ids = [int(k) for k in plan["compartilhados"]]
        ja = set(A("findNotes", query=f'"tag:{LESSON_TAG}"')) - set(shared_ids)
        retomar = None
        if ja:  # 09/11: retomada após interrupção (editor aberto); só se o diário cobre exatamente as notas novas
            adds = {}
            for l in (HERE / "journal.jsonl").read_text().splitlines():
                j = json.loads(l)
                if j.get("op") == "addNote": adds[j["key"]] = j["nid"]
            if set(adds.values()) & ja != ja or len(ja) != len(plan["entries"]) or any(e["key"] not in adds for e in plan["entries"]):
                raise SystemExit("A aula já tem cards — reconciliar antes de reaplicar")
            retomar = [{"key": e["key"], "nid": adds[e["key"]]} for e in plan["entries"]]
        shared = A("notesInfo", notes=shared_ids)
        if retomar is None: before = {"decks_uc08": [d for d in A("deckNames") if d.startswith("NEBLI") and "UC08" in d],
                  "compartilhados": {str(n["noteId"]): {"tags": n["tags"], "cards": {str(c["cardId"]): c["flags"] for c in A("cardsInfo", cards=n["cards"])},
                                                     "decks": sorted({canonical(c["deckName"]) for c in A("cardsInfo", cards=n["cards"])})} for n in shared},
                  "at": datetime.now(timezone.utc).isoformat()}
        if retomar is None: (HERE / "before.json").write_text(json.dumps(before, ensure_ascii=False, indent=1))
        else: before = json.loads((HERE / "before.json").read_text())
        for name, rel in plan["media"].items():
            if not A("retrieveMediaFile", filename=name):
                A("storeMediaFile", filename=name, data=base64.b64encode((HERE / rel).read_bytes()).decode()); log(op="media", file=name)
        A("createDeck", deck=DECK); log(op="createDeck", deck=DECK)
        root = A("getDeckConfig", deck="NEBLI")
        chain = ["::".join(DECK.split("::")[:i]) for i in range(2, DECK.count("::") + 2)]
        wrong = [d for d in chain if A("getDeckConfig", deck=d)["id"] != root["id"]]
        if wrong: A("setDeckConfigId", decks=wrong, configId=root["id"]); log(op="preset", decks=wrong)
        results = list(retomar or [])
        for r, e in (zip(retomar, plan["entries"]) if retomar else []):  # retomada: refaz a fila de novos na ordem da aula
            for c in A("cardsInfo", cards=A("findCards", query=f"nid:{r['nid']}")):
                set_due(A, c["cardId"], BASE + e["order"] * 10 + c["ord"])
        for e in ([] if retomar else plan["entries"]):  # ordem do plano = sequência da aula: criação e fila de novos seguem os slides
            nid = A("addNote", note={"deckName": DECK, "modelName": e["model"], "fields": e["fields"], "tags": e["tags"],
                                     "options": {"allowDuplicate": True}})
            log(op="addNote", key=e["key"], nid=nid)
            cards = A("cardsInfo", cards=A("findCards", query=f"nid:{nid}"))
            ords = sorted(c["ord"] for c in cards); want = sorted(x["ord"] for x in e["cards"])
            if ords != want: raise RuntimeError(f"{e['key']}: ords {ords} != {want}")
            for c in cards:
                flag = next(x["flag"] for x in e["cards"] if x["ord"] == c["ord"])
                A("setSpecificValueOfCard", card=c["cardId"], keys=["flags"], newValues=[flag], warning_check=True)
            for c in cards:  # fila de novos na ordem dos slides
                set_due(A, c["cardId"], BASE + e["order"] * 10 + c["ord"])
            results.append({"key": e["key"], "nid": nid})
        # compartilhados: só tags (aula, cor e posição nesta aula); bandeira sobe apenas se a cor nova for maior e não houver marca pessoal
        for n in shared:
            s = plan["compartilhados"][str(n["noteId"])]
            old = " ".join(f"NEBLI::cor::{LESSON}::{x}" for x in FLAG if x != s["cor"])
            A("removeTags", notes=[n["noteId"]], tags=old)
            A("addTags", notes=[n["noteId"]], tags=f"{LESSON_TAG} NEBLI::compartilhado::{plan['short']} NEBLI::cor::{LESSON}::{s['cor']} {s['ordem_tag']}")
            for c in A("cardsInfo", cards=n["cards"]):
                if c["flags"] in RANK and RANK[FLAG[s["cor"]]] > RANK[c["flags"]]:
                    A("setSpecificValueOfCard", card=c["cardId"], keys=["flags"], newValues=[FLAG[s["cor"]]], warning_check=True)
                    log(op="flag-compartilhado", card=c["cardId"], de=c["flags"], para=FLAG[s["cor"]])
            log(op="addTags-compartilhado", nid=n["noteId"], cor=s["cor"], ordem=s["ordem_tag"])
        # F-20261101-CLAUDE-03: compartilhado que Davi suspendeu em outra aula vem para esta, dessuspenso, para ele reavaliar
        from nebli.decks import em_tela
        from nebli.puxar_suspensos import puxar
        tela = set(em_tela(A))
        puxados = [n["noteId"] for n in shared if n["noteId"] not in tela
                   and puxar(A, n, A("cardsInfo", cards=n["cards"]), DECK, LESSON, log)]
        # F-20261109-CLAUDE-01: subdecks por estrutura dentro do deck-aula (cards próprios do deck vão para o subdeck do bloco)
        SUB = [(27, "01 Medula espinal"), (40, "02 Tronco encefálico"), (54, "03 Nervos cranianos"), (62, "04 Cerebelo")]
        sub_de = lambda bloco: next(nome for lim, nome in SUB if int(str(bloco).split("-")[-1]) <= lim)
        mover = {}
        for r, e in zip(results, plan["entries"]):
            mover.setdefault(sub_de(e["bloco"]), []).extend(A("findCards", query=f"nid:{r['nid']}"))
        for n in A("notesInfo", notes=shared_ids):
            s_ = plan["compartilhados"][str(n["noteId"])]
            cs = [c["cardId"] for c in A("cardsInfo", cards=n["cards"]) if canon(c["deckName"]).startswith(DECK)]
            if cs: mover.setdefault(sub_de(s_["bloco"]), []).extend(cs)
        for nome, cs in mover.items():
            A("changeDeck", cards=cs, deck=f"{DECK}::{nome}"); log(op="subdeck", deck=nome, n=len(cs))
        problems = []
        for r, e in zip(results, plan["entries"]):
            n = A("notesInfo", notes=[r["nid"]])[0]
            if any(n["fields"][k]["value"] != v for k, v in e["fields"].items()): problems.append(f"campos {e['key']}")
            if n["fields"]["NEBLI_Comentario"]["value"]: problems.append(f"comentario {e['key']}")
            if set(n["tags"]) != set(e["tags"]): problems.append(f"tags {e['key']}")
            ci = A("cardsInfo", cards=n["cards"])
            for c in ci:
                exp = next(x["flag"] for x in e["cards"] if x["ord"] == c["ord"])
                if c["flags"] != exp: problems.append(f"flag {e['key']}")
                if not canon(c["deckName"]).startswith(DECK + "::"): problems.append(f"deck {e['key']}")
                if c["queue"] == -1: problems.append(f"suspenso {e['key']}")
            r["cards"] = {str(c["cardId"]): {"ord": c["ord"], "flag": c["flags"]} for c in ci}
        for n in A("notesInfo", notes=shared_ids):
            for c in A("cardsInfo", cards=n["cards"]):
                # F-20261016-CLAUDE-08 (refação): nota antiga da própria aula mantida por sh() já morava no deck; só é problema se foi movida agora
                if canon(c["deckName"]).startswith(DECK) and DECK not in before["compartilhados"].get(str(n["noteId"]), {}).get("decks", []) and n["noteId"] not in puxados:
                    problems.append(f"compartilhado movido {n['noteId']}")
        flags = [c["flag"] for r in results for c in r["cards"].values()]
        rec = {"run_id": plan["run_id"], "selection_hash": plan["selection_hash"], "deck": DECK, "notes": results, "puxados_para_reavaliar": puxados,
               "cards_tag_aula": len(A("findCards", query=f'"tag:{LESSON_TAG}"')),
               "cards_new_lesson": len(flags), "expected": plan["totais"]["cards"],
               "green": flags.count(3), "blue": flags.count(4), "pink": flags.count(5),
               "compartilhados_tag": shared_ids, "problems": problems, "at": datetime.now(timezone.utc).isoformat()}
        rec["reposicao_pedida"] = pedir_reposicao(DECK)
        (HERE / "receipt.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
        print(json.dumps({k: rec[k] for k in ("cards_new_lesson", "expected", "green", "blue", "pink", "cards_tag_aula", "problems")}, ensure_ascii=False))
        if problems or rec["cards_new_lesson"] != plan["totais"]["cards"]: raise SystemExit("Readback divergente — ver receipt.json (sem sync)")
        (HERE / "plan-aplicado.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1))  # base da delta: plano instalado (12/10)
    log(op="sync-solicitado-pelo-escrita")


if __name__ == "__main__":
    main()
