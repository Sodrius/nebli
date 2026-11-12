"""Aplica plano.json da revisão de fisiologia (12/11): retira (suspende com tag, ou devolve à aula dona) e cria autorais.
Nada é apagado. Nota em tela é pulada. Registro em journal.jsonl. Uso: PYTHONPATH=<repo> python3 aplicar.py [--simular]"""
import json, sys
from pathlib import Path
from nebli.decks import Anki, escrita, em_tela, now

AQUI = Path(__file__).resolve().parent
P = json.loads((AQUI / "plano.json").read_text())
A = Anki(); SIM = "--simular" in sys.argv
J = (AQUI / "journal.jsonl").open("a")
FLAG = {"verde": 3, "azul": 4, "rosa": 5}

def log(**k):
    k["at"] = now(); J.write(json.dumps(k, ensure_ascii=False) + "\n"); J.flush(); print(k)

def bandeira(cards, c):
    for cid in cards:
        try:
            A("setSpecificValueOfCard", card=cid, keys=["flags"], newValues=[FLAG[c["cor"]]], warning_check=True)
        except RuntimeError as e:
            if "Close the affected editor" not in str(e): raise
            log(acao="bandeira-pendente-editor-aberto", key=c["key"], card=cid)

def corpo():
    tela = em_tela(A)
    for a in P["aulas"]:
        les, short = a["lesson"], a["short"]
        for r in a["retirar"]:
            nid = r["nid"]
            if nid in tela: log(acao="pulado-em-tela", nid=nid); continue
            n = A("notesInfo", notes=[nid])[0]
            if "mover_para" in r:
                m = r["mover_para"]
                tira = [t for t in n["tags"] if t == f"NEBLI::{les}" or t.startswith(f"NEBLI::cor::{les}::") or t.startswith(f"NEBLI::ordem::{short}-")]
                if not SIM:
                    A("changeDeck", cards=n["cards"], deck=m["deck"])
                    A("removeTags", notes=[nid], tags=" ".join(tira))
                    A("addTags", notes=[nid], tags=f"NEBLI::retirado::de-{short} {P['run_tag']}")
                log(acao="devolvido", nid=nid, deck=m["deck"], tags_tiradas=tira, motivo=r["motivo"])
            else:
                if not SIM:
                    A("suspend", cards=n["cards"])
                    A("addTags", notes=[nid], tags=f"NEBLI::retirado::fora-da-aula-{short} {P['run_tag']}")
                log(acao="suspenso", nid=nid, cards=n["cards"], motivo=r["motivo"])
        for c in a["novos"]:
            tags = [f"NEBLI::{les}", f"NEBLI::cor::{les}::{c['cor']}", "NEBLI::escopo::aula", f"NEBLI::author::{c['key']}",
                    f"NEBLI::ordem::{c['ordem']}", "NEBLI::origem::Autoral", P["run_tag"]]
            ja = A("findNotes", query=f'"tag:NEBLI::author::{c["key"]}"')
            if ja:
                log(acao="ja-existe", key=c["key"], nid=ja[0]); bandeira(A("findCards", query=f"nid:{ja[0]}"), c); continue
            note = {"deckName": a["deck"], "modelName": "NEBLI AnKing independente - v3",
                    "fields": {"Text": c["text"], "Extra": c["extra"]}, "tags": tags,
                    "options": {"allowDuplicate": False, "duplicateScope": "deck"}}
            if SIM: log(acao="criaria", key=c["key"], deck=a["deck"]); continue
            nid = A("addNote", note=note)
            cards = A("findCards", query=f"nid:{nid}")
            bandeira(cards, c)
            log(acao="criado", key=c["key"], nid=nid, cards=cards, deck=a["deck"])

if SIM:
    corpo()
else:
    with escrita(A, "revisao fisiologia 12/11", sync=True):
        corpo()
