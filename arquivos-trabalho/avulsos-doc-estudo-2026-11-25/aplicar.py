"""Instala o lote do Docs 25/11. `--aplicar` escreve; sem ele, só simula e grava o plano."""
import json
import sys
from pathlib import Path

sys.path.insert(0, "/Users/davisousa/NEBLI")
sys.path.insert(0, str(Path(__file__).parent))

from nebli.decks import Anki, em_tela, escrita
from nebli.rotulos import canonical
from plano import (ANCORAS, ASSOCIACOES, AUTORAIS, COPIAS, COPIAS_TEXTO, FIGURA_AUTORAL,
                   FIGURA_VIVO, IMAGENS, IMG_HTML)

root = Path(__file__).parent
anki = Anki()
run = "NEBLI::run::avulsos-doc-estudo-20261125"
model = "NEBLI AnKing independente - v3"
BANDEIRA = {"verde": 3, "azul": 4, "rosa": 5}


def info(ids):
    return {x["noteId"]: x for x in anki("notesInfo", notes=sorted(set(ids)))}


def campos(nota):
    return {k: v["value"] for k, v in nota["fields"].items()}


fontes = ([n for _, nids in COPIAS.values() for n in nids]
          + [n for nids in COPIAS_TEXTO.values() for n in nids])
ids = [nid for nid, _ in ANCORAS.values()] + fontes + [n for n, _ in ASSOCIACOES]
notas = info(ids)
cartoes = {c["cardId"]: c for c in anki("cardsInfo",
                                        cards=[c for n in notas.values() for c in n["cards"]])}

destinos = {}
for chave, (nid, tag) in ANCORAS.items():
    assert tag in notas[nid]["tags"], (chave, tag)
    deck, = {canonical(cartoes[c]["deckName"]) for c in notas[nid]["cards"]}
    destinos[chave] = dict(tag=tag, deck=deck)


def etiquetas(chave, cor, origem):
    tag = destinos[chave]["tag"]
    return [tag, f"NEBLI::cor::{tag.removeprefix('NEBLI::')}::{cor}",
            f"NEBLI::origem::{origem}", "NEBLI::escopo::aula", run]


plano = []
for chave, destino, cor, frente, verso in AUTORAIS:
    assert frente.count("{{") == frente.count("}}") and "{{c1::" in frente
    assert len(verso.split()) <= 51, chave
    tag = f"NEBLI::author::avulsos-20261125-{chave}"
    extra = verso + "<br><br>"
    if chave in FIGURA_AUTORAL:
        extra += IMG_HTML.format(FIGURA_AUTORAL[chave])
    plano.append((destino, tag, model, cor, dict(Text=frente, Extra=extra),
                  etiquetas(destino, cor, "Autoral") + [tag, "NEBLI_comentario::pendente"]))

for destino, (origem, nids) in COPIAS.items():
    for nid in nids:
        n = notas[nid]
        assert not any("Only_Step_2" in t for t in n["tags"]), nid
        tag = f"NEBLI::source::nid-{nid}"
        f = campos(n)
        if origem == "Kenhub":
            f["ID (hidden)"] = f.get("ID (hidden)", "") + ":nebli-avulsos-20261125"
            modelo_destino, cor, extras = n["modelName"], "rosa", []
        else:
            f["NEBLI_Comentario"] = f["NEBLI_Resposta"] = ""
            modelo_destino, cor, extras = model, "azul", ["NEBLI_comentario::pendente"]
        plano.append((destino, tag, modelo_destino, cor, f,
                      etiquetas(destino, cor, origem) + n["tags"] + [tag] + extras))

for destino, nids in COPIAS_TEXTO.items():
    for nid in nids:
        n = notas[nid]
        f = campos(n)
        tag = f"NEBLI::source::nid-{nid}"
        plano.append((destino, tag, model, "azul",
                      dict(Text=f["Text"], Extra=f["Extra"]),
                      etiquetas(destino, "azul", "NEBLI") + [tag, "NEBLI_comentario::pendente"]))

(root / "plano-instalacao.json").write_text(
    json.dumps(dict(destinos=destinos, novas=plano, associacoes=ASSOCIACOES),
               ensure_ascii=False, indent=1), encoding="utf-8")

if "--aplicar" not in sys.argv:
    for chave, d in destinos.items():
        print(f"{chave:9} {d['deck'].replace('NEBLI::Primeiro ano::', '')[:60]:62} {d['tag']}")
    print(f"\n{len(plano)} notas novas ({len(AUTORAIS)} autorais), "
          f"{len(ASSOCIACOES)} associações")
    raise SystemExit(0)


def diario(**registro):
    with (root / "instalacao.jsonl").open("a", encoding="utf-8") as j:
        j.write(json.dumps(registro, ensure_ascii=False) + "\n")


vivos = {canonical(d): d for d in anki("deckNames")}
suspensos = set()
for chave, d in destinos.items():
    consulta = f'deck:"{vivos[d["deck"]]}"'
    todos = anki("findCards", query=consulta)
    parados = anki("findCards", query=consulta + " is:suspended")
    if todos and set(todos) == set(parados):
        suspensos.add(chave)

for nome, caminho in IMAGENS.items():
    anki("storeMediaFile", filename=nome, path=str(root / caminho))

with escrita(anki, "avulsos-doc-estudo-20261125"):
    protegidas = em_tela(anki)
    atuais = info(ids)
    assert all(atuais[n]["fields"] == notas[n]["fields"] for n in ids), "fonte mudou"
    nomes = set(anki("deckNames"))
    assert all(d["deck"] in nomes for d in destinos.values())
    for destino, tag, modelo_destino, cor, f, tags in plano:
        if anki("findNotes", query=f"tag:{tag}"):
            diario(acao="ja-existia", destino=destino, tag=tag)
            continue
        nid = anki("addNote", note=dict(deckName=destinos[destino]["deck"],
                                        modelName=modelo_destino, fields=f,
                                        tags=sorted(set(tags)),
                                        options={"allowDuplicate": modelo_destino != model}))
        diario(acao="nova", destino=destino, nid=nid, tag=tag, cor=cor)
        nova = info([nid])[nid]
        for cid in nova["cards"]:
            anki("setSpecificValueOfCard", card=cid, keys=["flags"],
                 newValues=[BANDEIRA[cor]], warning_check=True)
        if destino in suspensos:
            anki("suspend", cards=nova["cards"])
            diario(acao="suspensa", nid=nid)
        assert all(campos(nova)[k] == v for k, v in f.items()), nid
    for nid, destino in ASSOCIACOES:
        if nid in protegidas or nid in em_tela(anki):
            diario(acao="protegida", nid=nid, destino=destino)
            continue
        tag = destinos[destino]["tag"]
        if tag not in info([nid])[nid]["tags"]:
            anki("addTags", notes=[nid], tags=tag)
            diario(acao="associada", nid=nid, destino=destino)
        assert tag in info([nid])[nid]["tags"]
    for nid, figura in FIGURA_VIVO:
        nota = info([nid])[nid]
        if nid in protegidas or nid in em_tela(anki):
            diario(acao="protegida", nid=nid, figura=figura)
            continue
        extra = campos(nota)["Extra"]
        if figura in extra:
            continue
        novo = extra.rstrip() + "<br><br>" + IMG_HTML.format(figura)
        anki("updateNoteFields", note=dict(id=nid, fields=dict(Extra=novo)))
        diario(acao="figura", nid=nid, figura=figura, antes=extra)
        assert figura in campos(info([nid])[nid])["Extra"]
print("instalado")
