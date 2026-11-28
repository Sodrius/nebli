"""Rodada de comentários 27/11 (Claude) — aplicação numa janela de escrita.

Junta: negrito.json (comando r, deck inteiro), versos.json (varredura: verso vazio), texto.json (escrita/comentário/destaques/
AN14 em português), propostas-imagens.json (agente de figuras), ~/NEBLI-privado/kenhub/azul-2711/plano*.json (agente Kenhub),
novas.json (organizadores pedidos). Sem --aplicar só monta e mostra o plano (plano.json). Com --aplicar: backup, uma janela de
`escrita()`, confere cada nota contra a leitura, readback, fecha comandos/comentários, reancora o Tab das notas em que só o negrito
mudou, atualiza RODADA.json pelo vivo."""
import hashlib, json, re, sqlite3, sys
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(RAIZ))
from nebli.decks import Anki, em_tela, escrita, SYNC_PENDENTE
from nebli.rodada_comentarios import fala_pendente, pendencias
from nebli.explicacoes import card_hash, store_path

MIDIA = Path.home() / "Library/Application Support/Anki2/User 1/collection.media"
KH = Path.home() / "NEBLI-privado/kenhub/azul-2711"
IMG = '<img src="{}" style="width:100%;max-width:850px;height:auto">'
HOJE = f"{datetime.now():%d, %m, %y}"
A = Anki()
ler = lambda p: json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else {}

rodada = ler(AQUI / "RODADA.json")
itens = {int(i["nid"]): i for i in rodada["itens"]}
fam = ler(AQUI / "familias.json")
texto, negrito, versos = ler(AQUI / "texto.json"), ler(AQUI / "negrito.json"), ler(AQUI / "versos.json")
imagens = ler(AQUI / "propostas-imagens.json")
kh_plano, kh_recorte = ler(KH / "plano.json"), ler(KH / "plano-recorte.json")
parecer = ler(AQUI / "revisao-parecer.json")
novas = ler(AQUI / "novas.json") or []

edits, origem, midia, fechar = {}, {}, {}, {}   # origem: nid -> set de motivos (negrito, verso, texto, imagem, kenhub)


def put(nid, campo, valor, por):
    edits.setdefault(int(nid), {})[campo] = valor
    origem.setdefault(int(nid), set()).add(por)


def fecha(nid, cmds, marca=None):
    f = fechar.setdefault(int(nid), {"cmds": set(), "marca": None})
    f["cmds"] |= set(cmds)
    f["marca"] = marca or f["marca"]


# 1. negrito do deck inteiro (comando r) — só onde a nota não foi reescrita à mão
for nid, e in negrito.items():
    if nid not in texto:
        put(nid, "Text", e["depois"], "negrito")
# 2. versos vazios da varredura (só se o vivo continua vazio: conferido abaixo)
for nid, v in versos.items():
    put(nid, "Extra", v, "verso")
# 3. textos à mão (prevalecem)
for nid, e in texto.items():
    for k, v in e["fields"].items():
        put(nid, k, v, "texto")
    fecha(nid, e["cmds"], e.get("marca"))
# 4. figuras do agente
for nid, p in imagens.items():
    if p.get("acao") in (None, "sem_figura") or not p.get("img_nova"):
        continue
    if p.get("caminho"):
        midia[p["img_nova"]] = Path(p["caminho"])
    elif not (MIDIA / p["img_nova"]).is_file():
        print("mídia ausente", nid, p["img_nova"]); continue
    edits.setdefault(int(nid), {})["__img__"] = p
    origem.setdefault(int(nid), set()).add("imagem")
    fecha(nid, ["imagem"])
# 5. Kenhub: casos de Davi e recorte em massa (o caso de Davi prevalece)
for plano, por in ((kh_recorte, "recorte"), (kh_plano, "kenhub")):
    for nid, p in plano.items():
        for k, v in (p.get("campos") or {}).items():
            if k in (texto.get(str(nid)) or {}).get("fields", {}):
                continue                     # o texto escrito à mão prevalece sobre o lote
            put(nid, k, v, por)
        for nome, cam in (p.get("midia") or {}).items():
            midia[nome] = Path(cam)
for nid, p in kh_plano.items():
    fecha(nid, ["imagem", "escrita", "comentario", "destaques"], "corrigido")
# 6. corte horizontal: as três notas antigas estão retiradas; o card vivo 1794421452184 junta as sete camadas
for nid in (1794790687989, 1794790688039, 1795655512361):
    fecha(nid, ["imagem", "comentario", "escrita"])
# 7. elogio
fecha(1795688945810, [], "visto")
# 8. pedidos de card novo feitos em notas que ficam como estão (o pedido se cumpre pela nota nova)
for nid in (1792447803187, 1792588686967):
    fecha(nid, ["comentario"], "corrigido")

ids = sorted(edits)
vivos = {}
for i in range(0, len(ids), 200):
    for n in A("notesInfo", notes=ids[i:i + 200]):
        if n:
            vivos[n["noteId"]] = n


def campo_img(f):
    for k in ("Extra", "Back Extra", "Imagem Verso", "Remarks"):
        if k in f:
            return k


plano = {}
for nid in ids:
    n = vivos.get(nid)
    if not n:
        print("nota ausente", nid); continue
    vivo = {k: v["value"] for k, v in n["fields"].items()}
    novo = {k: v for k, v in edits[nid].items() if k != "__img__"}
    if "verso" in origem[nid] and "texto" not in origem[nid] and re.sub(r"<[^>]+>|&nbsp;|\s", "", vivo.get("Extra", "")):
        novo.pop("Extra", None)      # verso já tinha conteúdo
    p = edits[nid].get("__img__")
    if p:
        k = campo_img(vivo)
        atual = novo.get(k, vivo.get(k, ""))
        tag = IMG.format(p["img_nova"])
        if p["acao"] in ("trocar", "ampliar") and p.get("img_atual") and p["img_atual"] in atual:
            atual = re.sub(r'<img[^>]*src="%s"[^>]*>' % re.escape(p["img_atual"]), tag, atual, count=1)
        elif p["img_nova"] not in atual:
            atual = atual.rstrip() + ("<br><br>" if atual.strip() and not atual.rstrip().endswith("<br><br>") else "") + tag
        extra = p.get("img_nova_extra")
        for x in (extra if isinstance(extra, list) else [extra] if extra else []):
            if x not in atual:
                atual = atual.rstrip() + "<br><br>" + IMG.format(x)
        novo[k] = atual
    mud = {k: v for k, v in novo.items() if k in vivo and vivo[k] != v}
    if mud:
        plano[nid] = mud

MODELO_CSS = {"referencia": "NEBLI Kenhub Referência v1", "io": "NEBLI Kenhub IO v1",
              "ioe": "NEBLI Image Occlusion Enhanced+ independente - v2"}   # AnKing v3 fica de fora: não foi pedido
css = {MODELO_CSS[k]: (KH / f"css-proposto-{k}.css").read_text(encoding="utf-8")
       for k in MODELO_CSS if (KH / f"css-proposto-{k}.css").exists()}
RETIRAR = {1794688539811: "IO da peça trocada pelo card do Kenhub (comando de escrita em IO = trocar pro Kenhub)",
           1795688935008: "IO do cadáver ilegível; o card do Kenhub 1792447795512 cobre o esplâncnico menor"}

(AQUI / "plano.json").write_text(json.dumps({str(k): v for k, v in plano.items()}, ensure_ascii=False, indent=1))
por = {}
for nid in plano:
    for o in origem[nid]:
        por[o] = por.get(o, 0) + 1
print(f"{len(plano)} notas a editar {por}; {len(novas)} novas; {len(fechar)} itens a fechar; {len(midia)} mídias; css: {list(css)}")
if "--aplicar" not in sys.argv:
    raise SystemExit(0)

# ---------- aplicação ----------
import shutil
for nome, cam in midia.items():          # só nomes novos; nada em collection.media é sobrescrito
    if not (MIDIA / nome).is_file():
        shutil.copy2(Path(cam).resolve(), MIDIA / nome)
(AQUI / "antes.json").write_text(json.dumps({str(n): vivos[n] for n in plano}, ensure_ascii=False))
hash_antes = {}
so_neg = [nid for nid in plano if origem[nid] == {"negrito"}]
cids = [c for nid in so_neg for c in vivos[nid]["cards"]]
for i in range(0, len(cids), 300):   # 27/11: uma chamada por nota levou 70 min para ~900 notas; em lote
    for c in A("cardsInfo", cards=cids[i:i + 300]):
        hash_antes.setdefault(c["note"], {})[c["cardId"]] = card_hash(
            [f["value"] for f in sorted(c["fields"].values(), key=lambda f: f["order"])], c["ord"])
diario = []
with escrita(A, "Comentários 27/11 — Claude", sync=True):
    tela = set(em_tela(A))
    for nome, texto_css in css.items():
        if nome in A("modelNames"):
            A("updateModelStyling", model={"name": nome, "css": texto_css})
            diario.append(dict(modelo=nome, acao="css"))
    lista = list(plano.items())
    for i in range(0, len(lista), 100):   # lote: conferir, gravar (multi) e reler, 100 notas por vez
        lote = lista[i:i + 100]
        atuais = {n["noteId"]: n for n in A("notesInfo", notes=[nid for nid, _ in lote])}
        grava = []
        for nid, mud in lote:
            if nid in tela:
                diario.append(dict(nid=nid, acao="em tela")); continue
            if any(atuais[nid]["fields"][k]["value"] != vivos[nid]["fields"][k]["value"] for k in mud):
                diario.append(dict(nid=nid, acao="mudou desde a leitura")); continue
            grava.append((nid, mud))
        if grava:
            A("multi", actions=[{"action": "updateNoteFields", "params": {"note": {"id": nid, "fields": mud}}} for nid, mud in grava])
            lidos = {n["noteId"]: n for n in A("notesInfo", notes=[nid for nid, _ in grava])}
            for nid, mud in grava:
                ok = all(lidos[nid]["fields"][k]["value"] == v for k, v in mud.items())
                diario.append(dict(nid=nid, acao="editada" if ok else "readback divergiu", por=sorted(origem[nid])))
        print(f"{i + len(lote)}/{len(lista)}", flush=True)
    criadas = {}
    for e in novas:
        tag = f"NEBLI::author::c2711-{e['chave']}"
        ja = A("findNotes", query=f'"tag:{tag}"')
        if ja:
            criadas[e["chave"]] = ja[0]; diario.append(dict(chave=e["chave"], acao="já existia")); continue
        ref = A("notesInfo", notes=[e["deck_de"]])[0]
        deck = re.sub(r" \(\d+\|\d+\|\d+\)", "", A("cardsInfo", cards=ref["cards"][:1])[0]["deckName"])
        nid = A("addNote", note=dict(deckName=deck, modelName="NEBLI AnKing independente - v3",
                                     fields={"Text": e["Text"], "Extra": e["Extra"]}, tags=e["tags"],
                                     options={"allowDuplicate": True}))
        criadas[e["chave"]] = nid
        diario.append(dict(nid=nid, chave=e["chave"], deck=deck, acao="nova"))
    for nid, p in kh_plano.items():
        nn = p.get("nova_nota")
        if nn and not A("findNotes", query=f'"Nome PT:{nn["campos"]["Nome PT"]}" "note:{nn["modelo"]}" tag:NEBLI::comentarios-2026-11-27'):
            ref = A("notesInfo", notes=[int(nid)])[0]
            tags = [t for t in ref["tags"] if t.startswith(("NEBLI::2026-", "NEBLI::cor::", "NEBLI::escopo::"))] + ["NEBLI::comentarios-2026-11-27", "NEBLI::fonte::kenhub"]
            novo = A("addNote", note=dict(deckName=re.sub(r" \(\d+\|\d+\|\d+\)", "", nn["deck"]), modelName=nn["modelo"],
                                          fields=nn["campos"], tags=tags, options={"allowDuplicate": True}))
            criadas["kh-" + nid] = novo
            diario.append(dict(nid=novo, acao="nova", chave="kh-" + nid))
    for nid, motivo in RETIRAR.items():
        if nid in tela:
            continue
        n = A("notesInfo", notes=[nid])[0]
        A("suspend", cards=n["cards"])
        A("addTags", notes=[nid], tags="NEBLI::retirado::comentario-20261127")
        diario.append(dict(nid=nid, acao="retirada", motivo=motivo))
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

# Tab: nota em que só o negrito mudou continua com o mesmo texto; o Tab é reancorado ao hash novo (figura do Tab continua valendo)
reanc = 0
# notas de negrito gravadas na 1ª tentativa (interrompida): hash antigo vem do backup parcial antes-1.json
antes1 = ler(AQUI / "antes-1.json")
ja = [int(k) for k in antes1 if k in negrito and k not in texto and int(k) not in plano]
cids1 = [c for k in ja for c in antes1[str(k)]["cards"]]
for i in range(0, len(cids1), 300):
    for c in A("cardsInfo", cards=cids1[i:i + 300]):
        velhos = [f["value"] for f in sorted(antes1[str(c["note"])]["fields"].values(), key=lambda f: f["order"])]
        hash_antes.setdefault(c["note"], {})[c["cardId"]] = card_hash(velhos, c["ord"])
if hash_antes:
    db = sqlite3.connect(store_path())
    tem_img = db.execute("select 1 from sqlite_master where type='table' and name='explicacao_imagens'").fetchone()
    for nid, hs in hash_antes.items():
        for c in A("cardsInfo", cards=list(hs)):
            novo = card_hash([f["value"] for f in sorted(c["fields"].values(), key=lambda f: f["order"])], c["ord"])
            velho = hs[c["cardId"]]
            if novo == velho:
                continue
            cur = db.execute("update explicacoes set hash=? where card_id=? and hash=?", (novo, c["cardId"], velho))
            reanc += cur.rowcount
            if tem_img:
                db.execute("update explicacao_imagens set hash=? where card_id=? and hash=?", (novo, c["cardId"], velho))
    db.commit(); db.close()

(AQUI / "diario.json").write_text(json.dumps(diario, ensure_ascii=False, indent=1))
(AQUI / "novas-criadas.json").write_text(json.dumps(criadas, ensure_ascii=False, indent=1))
rodada["sync"] = not SYNC_PENDENTE.exists()
(AQUI / "RODADA.json").write_text(json.dumps(rodada, ensure_ascii=False, indent=1), encoding="utf-8")
print(sum(1 for d in diario if d.get("acao") == "editada"), "editadas;", len(criadas), "novas;",
      sum(1 for d in diario if d.get("acao") == "fechado"), "fechados;", reanc, "Tabs reancorados; sync", rodada["sync"],
      "| problemas:", [d for d in diario if d.get("acao") in ("em tela", "mudou desde a leitura", "readback divergiu")][:5])
