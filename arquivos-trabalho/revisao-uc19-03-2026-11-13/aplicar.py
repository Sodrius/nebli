"""Revisão pós-entrega UC19 03 (13/11, pedido de Davi): AnKing que faltavam, associações, 2 autorais e 3 correções.
Lê mudancas.json; uma janela de escrita por nebli.decks.escrita; journal e readback. Idempotente."""
import json, re, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, "/Users/davisousa/NEBLI")
from nebli.decks import Anki, escrita, em_tela

H = Path(__file__).resolve().parent
A = Anki()
M = json.loads((H / "mudancas.json").read_text())
L, DECK = M["lesson"], M["deck"]
FLAG = {"verde": 3, "azul": 4, "rosa": 5}
MODEL = "NEBLI AnKing independente - v3"
RUN = "NEBLI::run::uc19-fc03-revisao-20261113"
FIELDS = set(A("modelFieldNames", modelName=MODEL))
journal = (H / "journal.jsonl").open("a")


def log(**k):
    k["at"] = datetime.now(timezone.utc).isoformat(); journal.write(json.dumps(k, ensure_ascii=False) + "\n"); journal.flush()


def base_tags(cor, ordem, objetivo):
    return [f"NEBLI::{L}", f"NEBLI::cor::{L}::{cor}", "NEBLI::escopo::aula", f"NEBLI::objetivo::{objetivo}",
            f"NEBLI::ordem::u19fc03-{ordem}", RUN]


def add(fields, tags, cor):
    nid = A("addNote", note={"deckName": DECK, "modelName": MODEL, "fields": fields, "tags": tags, "options": {"allowDuplicate": True}})
    for c in A("findCards", query=f"nid:{nid}"):
        A("setSpecificValueOfCard", card=c, keys=["flags"], newValues=[FLAG[cor]], warning_check=True)
    return nid


alvo = {x["nid"] for x in M["editar"]} | {x["nid"] for x in M["associar"]}
tela = set(em_tela(A))
if alvo & tela: sys.exit(f"nota em tela: {alvo & tela}; não escrevo")
live = {n["noteId"]: n for n in A("notesInfo", notes=sorted(alvo))}
for x in M["editar"]:
    v = live[x["nid"]]["fields"][x["campo"]]["value"]
    if x["de"] not in v and x["para"] not in v: sys.exit(f"{x['key']} {x['campo']}: trecho vivo diferente do esperado")

feitos = {}
with escrita(A, "UC19 03 revisão pós-entrega 13/11"):
    for x in M["anking"]:
        ja = A("findNotes", query=f'"tag:NEBLI::source::nid-{x["src"]}" "tag:NEBLI::{L}"')
        if ja: feitos[x["key"]] = ja[0]; continue
        src = A("notesInfo", notes=[x["src"]])[0]
        fields = {k: v["value"] for k, v in src["fields"].items() if k in FIELDS and v["value"]}
        antes = fields.get("Text", "")
        fields["Text"] = re.sub(r"\{\{(c\d+)::(.*?)\}\}", lambda m: "{{%s::%s}}" % (m.group(1), re.sub(r"</?(b|u|i)>", "", m.group(2)).strip()), antes)
        if fields["Text"] != antes:
            log(op="relatorio-anking", key=x["key"], src=x["src"], campo="Text", antes=antes, depois=fields["Text"],
                porque="destaque (negrito/sublinhado) dentro da lacuna removido; conteúdo igual (gate de forma)")
        tags = [t for t in src["tags"] if not t.startswith("NEBLI")] + base_tags(x["cor"], x["ordem"], x["objetivo"]) + \
               ["NEBLI::origem::AnKing", f"NEBLI::source::nid-{x['src']}"]
        nid = add(fields, tags, x["cor"]); feitos[x["key"]] = nid
        log(op="addNote-anking", key=x["key"], nid=nid, src=x["src"], porque=x["porque"], campos_alterados="nenhum")
    for x in M["associar"]:
        tags = [f"NEBLI::{L}", f"NEBLI::cor::{L}::{x['cor']}", f"NEBLI::ordem::u19fc03-{x['ordem']}", "NEBLI::compartilhado::u19fc03"]
        A("addTags", notes=[x["nid"]], tags=" ".join(tags)); log(op="associar", nid=x["nid"], tags=tags, porque=x["porque"])
    for x in M["novos"]:
        ja = A("findNotes", query=f'"tag:NEBLI::author::uc19-u19fc03-{x["key"]}"')
        if ja: feitos[x["key"]] = ja[0]; continue
        tags = base_tags(x["cor"], x["ordem"], x["objetivo"]) + ["NEBLI::origem::Autoral", f"NEBLI::author::uc19-u19fc03-{x['key']}"]
        nid = add({"Text": x["Text"], "Extra": x["Extra"]}, tags, x["cor"]); feitos[x["key"]] = nid
        log(op="addNote-autoral", key=x["key"], nid=nid, fonte=x["fonte"])
    for x in M["editar"]:
        old = A("notesInfo", notes=[x["nid"]])[0]["fields"][x["campo"]]["value"]
        if x["para"] in old: continue
        new = old.replace(x["de"], x["para"])
        A("updateNoteFields", note={"id": x["nid"], "fields": {x["campo"]: new}})
        log(op="editar", nid=x["nid"], key=x["key"], campo=x["campo"], antes=old, depois=new, porque=x["porque"])
    prob = []
    for x in M["anking"] + M["novos"]:
        cs = A("cardsInfo", cards=A("findCards", query=f"nid:{feitos[x['key']]}"))
        if not cs or any(c["flags"] != FLAG[x["cor"]] or c["deckName"] != DECK for c in cs): prob.append(f"flag/deck {x['key']}")
    for x in M["editar"]:
        if x["para"] not in A("notesInfo", notes=[x["nid"]])[0]["fields"][x["campo"]]["value"]: prob.append(f"edição {x['key']}")
    for x in M["associar"]:
        if f"NEBLI::{L}" not in A("notesInfo", notes=[x["nid"]])[0]["tags"]: prob.append(f"associação {x['nid']}")
    rec = {"notas": feitos, "problemas": prob, "at": datetime.now(timezone.utc).isoformat()}
    (H / "recibo.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1)); print(json.dumps(rec, ensure_ascii=False))
    if prob: sys.exit("readback divergente")
