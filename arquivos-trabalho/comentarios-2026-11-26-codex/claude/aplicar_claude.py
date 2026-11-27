"""Fecho da rodada de comentários 26/11 (aberta pelo Codex, terminada pelo Claude).
Junta: texto.json (escrita/comentário), negrito-v21.json (destaques), an14-en-*.json (deck em inglês), novas notas,
propostas-imagens-*.json (agentes). Sem --aplicar só mostra o plano. Com --aplicar: uma janela de escrita, readback,
marca CORRIGIDO/VISTO, tira tag de comando cumprido e atualiza o RODADA.json pelo estado vivo."""
import json, re, sys
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent
sys.path.insert(0, str(PASTA.parents[1]))
from nebli.decks import Anki, em_tela, escrita, SYNC_PENDENTE
from nebli.rodada_comentarios import fala_pendente, pendencias

MIDIA = Path.home() / "Library/Application Support/Anki2/User 1/collection.media"
IMG = '<img src="{}" style="width:100%;max-width:850px;height:auto">'
HOJE = f"{datetime.now():%d, %m, %y}"
A = Anki()
carregar = lambda p: json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else {}

rodada = carregar(PASTA / "RODADA.json")
itens = {int(i["nid"]): i for i in rodada["itens"]}

edits, fechar, midia, novas = {}, {}, {}, []   # edits: nid -> {campo: valor}; fechar: nid -> {"cmds", "marca"}


def fecha(nid, cmds, marca=None):
    f = fechar.setdefault(int(nid), {"cmds": set(), "marca": None})
    f["cmds"] |= set(cmds)
    f["marca"] = marca or f["marca"]


# 1. negrito v21 (destaques): só o Text
for nid, e in carregar(AQUI / "negrito-v21.json").items():
    edits.setdefault(int(nid), {})["Text"] = e["depois"]
# 2. texto/comentário (prevalece sobre o negrito)
for nid, e in carregar(AQUI / "texto.json").items():
    edits.setdefault(int(nid), {}).update(e["fields"])
    fecha(nid, e["fulfilled"], e.get("feedback"))
# 3. AN14 em inglês: caixa azul com nome EN + Extra traduzido
for nid, e in carregar(AQUI / "an14-en-azul.json").items():
    verso_extra = re.sub(r'^<img[^>]*>', "", e["antes_verso"])
    edits.setdefault(int(nid), {}).update({"Imagem Frente": f'<img src="{e["frente"]}">',
                                          "Imagem Verso": f'<img src="{e["verso"]}">' + verso_extra})
    midia[e["frente"]] = AQUI / "img-en" / e["frente"]
    midia[e["verso"]] = AQUI / "img-en" / e["verso"]
for nid, txt in carregar(AQUI / "an14-en-texto.json").items():
    edits.setdefault(int(nid), {})["Extra"] = txt
fecha(1795688939634, ["escrita"], "corrigido")
# 4. figuras já postas pelo Codex e conferidas por Claude (prancha 26/11)
for nid in (1795185225930, 1795185228252, 1795185230325, 1795185236953, 1795185241703, 1795205204777, 1794844464398):
    fecha(nid, ["imagem", "comentario", "escrita"], "corrigido")
# 5. elogios: VISTO, comando paralelo revogado pelo elogio
for nid in (1793986751415, 1794495625017):
    fecha(nid, ["comentario"], "visto")
# 6. organizador do corte horizontal já criado (1794421452184): o pedido de juntar está cumprido
for nid in (1794790687989, 1794790688039, 1795655512361):
    fecha(nid, ["comentario", "escrita"], "corrigido")
# 7. destaques: card marcado corrigido pelo padrão v21 → tag de destaques sai
for nid, it in itens.items():
    if it.get("destaques"):
        fecha(nid, ["destaques"], None)
# 8. imagens dos agentes
for arq in ("propostas-imagens-anatomia.json", "propostas-imagens-patologia.json"):
    for nid, p in carregar(AQUI / arq).items():
        nid = int(nid)
        if p.get("acao") in (None, "sem_figura") or not p.get("img_nova"):
            continue
        if p.get("caminho"):
            midia[p["img_nova"]] = Path(p["caminho"])
        elif not (MIDIA / p["img_nova"]).is_file():
            print("mídia ausente", nid, p["img_nova"]); continue
        edits.setdefault(nid, {})["__img__"] = p
        if nid in itens:
            fecha(nid, ["imagem"], None)

# 9. notas novas
novas += carregar(AQUI / "novas-claude.json") or []
for e in carregar(PASTA / "novas-anatomia-recessos.json") or []:
    novas.append(dict(deck=e["deck"], modelName=e["modelName"], fields=e["fields"], tags=e["tags"],
                      media=e.get("media", {}), chave=e["key"]))
if novas:
    fecha(1794850943318, ["escrita"], "corrigido")

ids = sorted(edits)
notas = {n["noteId"]: n for n in A("notesInfo", notes=ids)} if ids else {}


def campo_img(nota, p):
    """Extra (modelo AnKing) ou o campo de verso do modelo."""
    f = {k: v["value"] for k, v in nota["fields"].items()}
    for k in ("Extra", "Back Extra", "Imagem Verso", "Remarks"):
        if k in f:
            return k, f[k]
    return None, None


plano = {}
for nid in ids:
    n = notas.get(nid)
    if not n:
        print("nota ausente", nid); continue
    novo = {k: v for k, v in edits[nid].items() if k != "__img__"}
    p = edits[nid].get("__img__")
    if p:
        k, atual = campo_img(n, p)
        atual = novo.get(k, atual) if k else None
        if k is None:
            print("sem campo de verso", nid); continue
        tag = IMG.format(p["img_nova"])
        if p["acao"] == "trocar" and p.get("img_atual") and p["img_atual"] in atual:
            atual = re.sub(r'<img[^>]*src="%s"[^>]*>' % re.escape(p["img_atual"]), tag, atual, count=1)
        elif p["acao"] == "ampliar" and p.get("img_atual"):
            atual = re.sub(r'<img[^>]*src="%s"[^>]*>' % re.escape(p["img_atual"]), IMG.format(p["img_nova"]), atual)
        elif p["img_nova"] not in atual:
            atual = atual.rstrip() + ("" if atual.rstrip().endswith("<br><br>") or not atual.strip() else "<br><br>") + tag
        novo[k] = atual
    vivo = {k: v["value"] for k, v in n["fields"].items()}
    mud = {k: v for k, v in novo.items() if k in vivo and vivo[k] != v}
    if mud:
        plano[nid] = mud

print(f"{len(plano)} notas a editar, {len(novas)} novas, {len(fechar)} itens a fechar, {len(midia)} mídias")
(AQUI / "plano-claude.json").write_text(json.dumps({str(k): v for k, v in plano.items()}, ensure_ascii=False, indent=1))
if "--aplicar" not in sys.argv:
    raise SystemExit(0)

for nome, caminho in midia.items():
    if not (MIDIA / nome).is_file():
        A("storeMediaFile", filename=nome, path=str(Path(caminho).resolve()))
backup = {str(n): notas[n] for n in plano}
(AQUI / "antes-claude.json").write_text(json.dumps(backup, ensure_ascii=False))
diario = []
with escrita(A, "Comentários 26/11 — fecho Claude", sync=True):
    tela = set(em_tela(A))
    for nid, mud in plano.items():
        if nid in tela:
            diario.append(dict(nid=nid, acao="em tela")); continue
        atual = A("notesInfo", notes=[nid])[0]
        if any(atual["fields"][k]["value"] != notas[nid]["fields"][k]["value"] for k in mud):
            diario.append(dict(nid=nid, acao="mudou desde a leitura")); continue
        A("updateNoteFields", note={"id": nid, "fields": mud})
        lido = A("notesInfo", notes=[nid])[0]
        ok = all(lido["fields"][k]["value"] == v for k, v in mud.items())
        diario.append(dict(nid=nid, acao="editada" if ok else "readback divergiu"))
    for e in novas:
        if A("findNotes", query=f'tag:{e["tags"][0]}' if not e.get("chave") else f'"ID (hidden):{e["chave"]}"'):
            diario.append(dict(chave=e.get("chave"), acao="já existia")); continue
        for nome, caminho in (e.get("media") or {}).items():
            if not (MIDIA / nome).is_file():
                A("storeMediaFile", filename=nome, path=str(caminho))
        nid = A("addNote", note=dict(deckName=e["deck"], modelName=e["modelName"], fields=e["fields"], tags=e["tags"],
                                     options={"allowDuplicate": True}))
        nota = A("notesInfo", notes=[nid])[0]
        if e.get("bandeira"):
            for cid in nota["cards"]:
                A("setSpecificValueOfCard", card=cid, keys=["flags"], newValues=[e["bandeira"]], warning_check=True)
        diario.append(dict(nid=nid, chave=e.get("chave"), acao="nova"))
    for nid, f in fechar.items():
        if nid in tela:
            diario.append(dict(nid=nid, acao="fecho em tela")); continue
        n = A("notesInfo", notes=[nid])[0]
        tags = [t for t in n["tags"] if t.startswith("NEBLI::comando::") and t.split("::")[2] in f["cmds"]]
        if tags:
            A("removeTags", notes=[nid], tags=" ".join(tags))
        com = n["fields"].get("NEBLI_Comentario", {}).get("value", "")
        if f["marca"] and fala_pendente(com):
            A("updateNoteFields", note={"id": nid, "fields": {"NEBLI_Comentario":
                com.rstrip() + f"<br><br>{'VISTO' if f['marca'] == 'visto' else 'CORRIGIDO'}, {HOJE}."}})
        diario.append(dict(nid=nid, acao="fechado", tags=tags, marca=f["marca"]))

(AQUI / "diario-claude.json").write_text(json.dumps(diario, ensure_ascii=False, indent=1))
restantes = pendencias(A)
for nid, it in itens.items():
    if nid in restantes:
        if it.get("corrigido") is True:
            continue
        it["corrigido"] = "pendente: " + ", ".join(restantes[nid].get("tipos", [])) if isinstance(restantes[nid], dict) else it["corrigido"]
    else:
        it["corrigido"] = True
        n = A("notesInfo", notes=[nid])[0]
        it["depois_campos"] = {k: v["value"] for k, v in n["fields"].items()}
        mem = it.setdefault("memoria", {})
        mem.setdefault("estado", "visto" if (fechar.get(nid) or {}).get("marca") == "visto" else "aplicado_conferido")
rodada["sync"] = not SYNC_PENDENTE.exists()
(PASTA / "RODADA.json").write_text(json.dumps(rodada, ensure_ascii=False, indent=1), encoding="utf-8")
print(sum(1 for d in diario if d["acao"] == "editada"), "editadas;", sum(1 for d in diario if d["acao"] == "nova"), "novas;",
      len(restantes), "pendências vivas; sync", rodada["sync"])
