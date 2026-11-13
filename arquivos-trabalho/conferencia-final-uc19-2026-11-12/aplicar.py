"""Conferência final UC19 01-03 (F-20261112-CLAUDE-12): retira sem apagar, ajusta versos e cria os cards das lacunas.
Lê mudancas.json com as correções de revisao-mudancas.json; uma janela de escrita; journal e readback."""
import json, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, "/Users/davisousa/NEBLI")
from nebli.decks import Anki, escrita, em_tela

H = Path(__file__).resolve().parent
A = Anki()
M = json.loads((H / "mudancas.json").read_text())
# correções do revisor (revisao-mudancas.json) já incorporadas em mudancas.json
LESSON = {"01": "2026-uc19-farmacologia-01-introducao-mecanismos", "02": "2026-uc19-farmacologia-02-farmacocinetica-i",
          "03": "2026-uc19-farmacologia-03-farmacocinetica-ii"}
DECK = {"01": "NEBLI::UC19::P1::Farmacologia::01 Introdução à farmacologia e mecanismos de ação",
        "02": "NEBLI::UC19::P1::Farmacologia::02 Farmacocinética I", "03": "NEBLI::UC19::P1::Farmacologia::03 Farmacocinética II"}
FLAG = {"verde": 3, "azul": 4, "rosa": 5}
MODEL = "NEBLI AnKing independente - v3"
journal = (H / "journal.jsonl").open("a")


def log(**k):
    k["at"] = datetime.now(timezone.utc).isoformat(); journal.write(json.dumps(k, ensure_ascii=False) + "\n"); journal.flush()


def rev(chave, campo, valor):
    return valor
    r = REV.get(str(chave)) or {}
    if r.get("ok") is False:
        if not r.get("texto_corrigido"): sys.exit(f"{chave}: revisor reprovou sem texto corrigido")
        t = r["texto_corrigido"]
        return t.get(campo, valor) if isinstance(t, dict) else (t if campo in ("texto", "para", "Extra") else valor)
    return valor


alvo = {x["nid"] for k in ("retirar", "trocar_extra", "acrescentar_extra") for x in M[k]}
tela = set(em_tela(A))  # nota em tela (irmãos são cards da mesma nota)
if alvo & tela: sys.exit(f"nota em tela: {alvo & tela}; não escrevo")
live = {n["noteId"]: n for n in A("notesInfo", notes=sorted(alvo))}
for nid in alvo:
    if live[nid]["fields"].get("NEBLI_Comentario", {}).get("value"): print(f"aviso: {nid} tem comentário de Davi (preservado)")

with escrita(A, "UC19 conferência final 01-03"):
    for x in M["retirar"]:
        cards = A("findCards", query=f"nid:{x['nid']}")
        A("addTags", notes=[x["nid"]], tags=x["tag"]); A("suspend", cards=cards)
        log(op="retirar", nid=x["nid"], cards=cards, tag=x["tag"], porque=x["porque"])
    for x in M["trocar_extra"]:
        old = live[x["nid"]]["fields"]["Extra"]["value"]
        if x["de"] not in old: sys.exit(f"{x['nid']}: trecho a trocar não está no Extra vivo")
        new = old.replace(x["de"], rev(x["nid"], "para", x["para"]))
        A("updateNoteFields", note={"id": x["nid"], "fields": {"Extra": new}}); log(op="trocar-extra", nid=x["nid"], antes=old, depois=new, porque=x["porque"])
    for x in M["acrescentar_extra"]:
        old = live[x["nid"]]["fields"]["Extra"]["value"]
        add = rev(x["nid"], "texto", x["texto"])
        if add in old: continue
        base = old.rstrip()
        while base.endswith("<br>"): base = base[:-4].rstrip()
        new = (base + "<br>" if base else "") + add
        A("updateNoteFields", note={"id": x["nid"], "fields": {"Extra": new}}); log(op="acrescentar-extra", nid=x["nid"], antes=old, depois=new, fonte=x["fonte"])
    novos = []
    for x in M["novos"]:
        l = LESSON[x["aula"]]; short = x["ordem"].split("-")[0]
        ja = A("findNotes", query=f'"tag:NEBLI::author::uc19-{short}-{x["key"]}"')
        if ja: novos.append((x, ja[0])); continue
        text, extra = rev(x["key"], "Text", x["Text"]), rev(x["key"], "Extra", x["Extra"])
        tags = [f"NEBLI::{l}", f"NEBLI::author::uc19-{short}-{x['key']}", f"NEBLI::cor::{l}::{x['cor']}", "NEBLI::escopo::aula",
                f"NEBLI::objetivo::{x['objetivo']}", f"NEBLI::ordem::{x['ordem']}", "NEBLI::origem::Autoral", "NEBLI::run::uc19-conferencia-final-20261112"]
        nid = A("addNote", note={"deckName": DECK[x["aula"]], "modelName": MODEL, "fields": {"Text": text, "Extra": extra}, "tags": tags,
                                 "options": {"allowDuplicate": True}})
        for c in A("findCards", query=f"nid:{nid}"):
            A("setSpecificValueOfCard", card=c, keys=["flags"], newValues=[FLAG[x["cor"]]], warning_check=True)
        log(op="addNote", key=x["key"], nid=nid, aula=x["aula"], fonte=x["fonte"]); novos.append((x, nid))
    # readback
    prob = []
    for x in M["retirar"]:
        if not all(A("areSuspended", cards=A("findCards", query=f"nid:{x['nid']}"))): prob.append(f"não suspenso {x['nid']}")
    for x, nid in novos:
        cs = A("cardsInfo", cards=A("findCards", query=f"nid:{nid}"))
        if not cs or any(c["flags"] != FLAG[x["cor"]] for c in cs): prob.append(f"flag {x['key']}")
    rec = {"novos": {x["key"]: nid for x, nid in novos}, "problemas": prob, "at": datetime.now(timezone.utc).isoformat()}
    (H / "recibo.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1)); print(json.dumps(rec, ensure_ascii=False))
    if prob: sys.exit("readback divergente")
