"""Aplica o plano da rodada 15/11 numa janela curta de escrita.  python3 aplicar.py [--simular]"""
import base64, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent
sys.path.insert(0, str(R)); sys.path.insert(0, str(R.parents[1]))
import plano
from nebli.decks import Anki, escrita, em_tela

SIM = "--simular" in sys.argv
A = Anki()
HOJE = "16, 11, 26."
FLAG = {"verde": 3, "azul": 4, "rosa": 5}
rod = json.loads((R / "RODADA.json").read_text())
itens = {x["nid"]: x for x in rod["itens"]}
log = []


def clozes(t):
    return {int(n) for n in re.findall(r"\{\{c(\d+)::", t)}


def novo(nid, n, e):
    f = {k: v["value"] for k, v in n["fields"].items()}
    out = {}
    if "text" in e:
        t = e["text"]
        if f["Text"].startswith("<div data-nebli-organizacao"):
            t = '<div data-nebli-organizacao="true">' + t + "</div>"
        out["Text"] = t
    if "extra" in e: out["Extra"] = e["extra"] + "<br><br>"
    if "extra_append" in e: out["Extra"] = re.sub(r"(<br>\s*)+$", "", f["Extra"]) + e["extra_append"] + "<br><br>"
    if "extra_replace" in e:
        a, b = e["extra_replace"]; assert a in f["Extra"], (nid, "extra_replace"); out["Extra"] = f["Extra"].replace(a, b)
    if "src_replace" in e:
        a, b = e["src_replace"]; assert a in f["Extra"], (nid, "src_replace"); out["Extra"] = f["Extra"].replace(a, b)
    if "fields" in e: out.update(e["fields"])
    it = itens.get(nid)
    if it and it["fala"]:
        marca = "VISTO" if e.get("elogio") and e.get("familia") == "negrito-davi" else "CORRIGIDO"
        out["NEBLI_Comentario"] = re.sub(r"(<br>\s*)+$", "", f["NEBLI_Comentario"]) + f"<br>{marca}, {HOJE}"
    return {k: v for k, v in out.items() if v != f.get(k)}


def main():
    nids = list(plano.EDIT)
    info = {n["noteId"]: n for n in A("notesInfo", notes=nids)}
    tela = em_tela(A)
    midia = sorted({m for e in plano.EDIT.values() for v in e.values() if isinstance(v,(str,tuple,dict)) for m in re.findall(r'src="([^"]+)"', json.dumps(v, ensure_ascii=False).replace('\\"','"'))}
                   | {m for e in plano.NEW for m in re.findall(r'src="([^"]+)"', e["extra"])})
    locais = [m for m in midia if (R / "img" / m).exists()]
    plano_aplicar = {}
    for nid, e in plano.EDIT.items():
        if nid in tela: log.append({"nid": nid, "adiado": "em tela"}); continue
        plano_aplicar[nid] = novo(nid, info[nid], e)
    (R / "backup-antes-escrita.json").write_text(json.dumps([info[n] for n in nids], ensure_ascii=False, indent=1))
    if SIM:
        for nid, ch in plano_aplicar.items(): print(nid, {k: v[:90] for k, v in ch.items()})
        print("midia local", locais); return
    with escrita(A, "comentarios-2026-11-15", sync=False):
        for m in locais:
            A("storeMediaFile", filename=m, data=base64.b64encode((R / "img" / m).read_bytes()).decode())
        for nid, ch in plano_aplicar.items():
            e = plano.EDIT[nid]
            if ch: A("updateNoteFields", note={"id": nid, "fields": ch})
            n = info[nid]
            cmd = [t for t in n["tags"] if t.startswith("NEBLI::comando::")]
            if e.get("pendente_img"): cmd = [t for t in cmd if not t.endswith("::imagem")]
            if cmd: A("removeTags", notes=[nid], tags=" ".join(cmd))
            cards = A("findCards", query=f"nid:{nid}")
            ci = A("cardsInfo", cards=cards)
            if "Text" in ch:  # lacuna que sumiu: card sem cloze fica suspenso, histórico preservado
                vivos = clozes(ch["Text"])
                orf = [c["cardId"] for c in ci if c["ord"] + 1 not in vivos]
                if orf:
                    A("suspend", cards=orf); A("addTags", notes=[nid], tags="NEBLI::retirado::cloze-removido-2026-11-16")
            if e.get("retirar"):
                A("suspend", cards=cards); A("addTags", notes=[nid], tags=f"NEBLI::retirado::{e['retirar']}")
            for c in ci:
                if c["flags"] == 1:  # bandeira vermelha devolvida pela cor da aula
                    cor = next((t.rsplit("::", 1)[1] for t in n["tags"] if t.startswith("NEBLI::cor::")), "rosa")
                    A("setSpecificValueOfCard", card=c["cardId"], keys=["flags"], newValues=[FLAG.get(cor, 5)], warning_check=True)
            A("addTags", notes=[nid], tags="NEBLI::comentarios-2026-11-15")
            log.append({"nid": nid, "campos": list(ch)})
        for e in plano.NEW:
            irm = A("notesInfo", notes=[e["irmao"]])[0]
            c0 = A("cardsInfo", cards=A("findCards", query=f"nid:{e['irmao']}"))[0]
            deck = re.sub(r" \(\d+\|\d+\|\d+\)", "", c0["deckName"])
            aula = [t for t in irm["tags"] if re.match(r"NEBLI::\d{4}-uc", t) or t.startswith("NEBLI::ordem::")]
            licao = [t.split("::")[1] for t in aula if not t.startswith("NEBLI::ordem::")]
            tags = aula + [f"NEBLI::cor::{l}::{e['cor']}" for l in licao] + ["NEBLI::origem::Autoral", "NEBLI::comentarios-2026-11-15",
                   f"NEBLI::author::coment-1511-{e['key']}"]
            nid = A("addNote", note={"deckName": deck, "modelName": "NEBLI AnKing independente - v3",
                    "fields": {"Text": e["text"], "Extra": e["extra"] + "<br><br>"}, "tags": tags, "options": {"allowDuplicate": True}})
            cs = A("findCards", query=f"nid:{nid}")
            for c in cs: A("setSpecificValueOfCard", card=c, keys=["flags"], newValues=[FLAG[e["cor"]]], warning_check=True)
            if c0["queue"] == -1: A("suspend", cards=cs)
            log.append({"novo": e["key"], "nid": nid, "deck": deck})
    (R / "aplicacao.json").write_text(json.dumps(log, ensure_ascii=False, indent=1))
    print(len(log), "operações")


main()
