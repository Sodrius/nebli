"""Aplica propostas verificadas e registra os campos e marcações relidos."""
import argparse
from hashlib import sha256
import json
import re
import sys
from datetime import datetime
from pathlib import Path

PASTA = Path(__file__).resolve().parent
sys.path.insert(0, str(PASTA.parents[1]))

from nebli.decks import Anki, em_tela, escrita
from nebli.rodada_comentarios import fala_pendente, pendencias

COMANDO = "NEBLI::comando::"
COMENTARIO = "NEBLI_Comentario"
MIDIA = Path.home() / "Library/Application Support/Anki2/User 1/collection.media"
IMAGEM = re.compile(r"""<img[^>]+src=["']([^"']+)""", re.I)
INDICE = re.compile(r"\{\{c(\d+)::", re.I)
PROPOSTAS = PASTA / "propostas-aprovadas.json"


def carregar(path):
    return json.loads(path.read_text(encoding="utf-8"))


def salvar(path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def campos(nota):
    return {name: field["value"] for name, field in nota["fields"].items()}


def preparar(item, prop, nota):
    antes = item["antes_campos"]
    vivo = campos(nota)
    edits = dict(prop.get("fields", {}))
    if COMENTARIO in edits or any(k not in antes for k in edits):
        raise ValueError("campo da proposta não autorizado")
    if any(vivo.get(k) != antes[k] for k in ("Text", "Extra", "Front", "Back", COMENTARIO) if k in antes):
        raise ValueError("campos mudaram após a abertura")
    if any(vivo.get(k) != antes[k] for k in edits):
        raise ValueError("campo editado mudou após a abertura")
    if "Text" in edits:
        indices = set(INDICE.findall(edits["Text"]))
        anteriores = set(INDICE.findall(antes["Text"]))
        novos = set(prop.get("adicionar_indices", []))
        if anteriores | novos != indices or anteriores & novos:
            raise ValueError("mudança de índices cloze exige plano para os irmãos")
    for k, v in edits.items():
        for media in set(IMAGEM.findall(v)) - set(IMAGEM.findall(antes[k])):
            if not (MIDIA / media).is_file():
                caminho = prop.get("media", {}).get(media)
                if not caminho or not (PASTA.parents[1] / caminho).is_file():
                    raise ValueError(f"mídia ausente: {media}")
    comandos = {c for t in item["tipos"] if t.startswith("comando:") for c in t[8:].split(",")}
    feitos = set(prop.get("fulfilled", [])) & comandos
    tags = {COMANDO + c for c in feitos if c != "destaques"} & set(nota["tags"])
    if prop.get("feedback") in ("visto", "corrigido") and "comentario" in item["tipos"]:
        if not fala_pendente(vivo[COMENTARIO]):
            raise ValueError("fala mudou após a abertura")
        marca = "VISTO" if prop["feedback"] == "visto" else "CORRIGIDO"
        edits[COMENTARIO] = vivo[COMENTARIO].rstrip() + f"<br><br>{marca}, {datetime.now():%d, %m, %y}."
    return edits, sorted(tags)



def aplicar_organizadores(anki, entradas, antes):
    resultado = {}
    for entry in entradas:
        key = entry["key"]
        idosos = entry["notas_antigas_suspender"]
        alvo = entry.get("usar_existente")
        nids = set(idosos) | set(entry["pais_feedback"])
        if alvo:
            nids.add(alvo)
        if nids & em_tela(anki):
            resultado[key] = {"pendente": "um dos organizadores está em revisão"}
            continue
        atuais = {n["noteId"]: n for n in anki("notesInfo", notes=sorted(nids))}
        if any(campos(atuais[n]) != campos(antes[str(n)]) for n in nids):
            resultado[key] = {"pendente": "um dos organizadores mudou após a preparação"}
            continue
        if alvo:
            tag = "NEBLI::retirado::organizador-3-lacunas-2026-11-16"
            if tag not in atuais[alvo]["tags"]:
                resultado[key] = {"pendente": "a suspensão da nota antiga tem outra origem"}
                continue
            anki("unsuspend", cards=atuais[alvo]["cards"])
            anki("removeTags", notes=[alvo], tags=tag)
        else:
            tag = f"NEBLI::correcao::{key}"
            achados = anki("findNotes", query=f"tag:{tag}")
            if len(achados) > 1:
                raise RuntimeError(f"mais de uma nota com a marca {tag}")
            alvo = achados[0] if achados else anki("addNote", note={
                "deckName": entry["deck"], "modelName": entry["modelName"],
                "fields": entry["fields"], "tags": [
                    t for t in entry["tags"] if not t.startswith(("NEBLI::author::", "NEBLI::run::"))
                ] + [f"NEBLI::author::{key}"],
            })
        install = anki("notesInfo", notes=[alvo])[0]
        text = campos(install)["Text"]
        if set(INDICE.findall(text)) != {"1"} or len(install["cards"]) != 1:
            resultado[key] = {"pendente": "organizador instalado sem índice único"}
            continue
        if nids & em_tela(anki):
            resultado[key] = {"pendente": "um dos organizadores entrou em revisão", "nid": alvo}
            continue
        suspensos = [cid for nid in idosos if nid != alvo for cid in atuais[nid]["cards"]]
        anki("suspend", cards=suspensos)
        if anki("areSuspended", cards=suspensos) != [True] * len(suspensos):
            raise RuntimeError(f"suspensão não confirmada para {key}")
        anki("addTags", notes=[nid for nid in idosos if nid != alvo],
             tags="NEBLI::retirado::organizador-indice-unico-2026-11-26")
        for parent in entry["pais_feedback"]:
            if parent in em_tela(anki):
                continue
            original = campos(atuais[parent]).get(COMENTARIO, "")
            if fala_pendente(original):
                anki("updateNoteFields", note={"id": parent, "fields": {COMENTARIO:
                    original.rstrip() + f"<br><br>CORRIGIDO, {datetime.now():%d, %m, %y}."}})
            if COMANDO + "escrita" in atuais[parent]["tags"]:
                anki("removeTags", notes=[parent], tags=COMANDO + "escrita")
        resultado[key] = {"nid": alvo, "cids": install["cards"], "suspensos": suspensos,
                          "evidencia": entry["evidence"], "pais_feedback": entry["pais_feedback"]}
    return resultado


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--aplicar", action="store_true")
    args = cli.parse_args()
    novos = carregar(PASTA / "novas-aprovadas.json") if (PASTA / "novas-aprovadas.json").exists() else []
    rodada = carregar(PASTA / "RODADA.json")
    itens = {str(i["nid"]): i for i in rodada["itens"]}
    propostas = carregar(PROPOSTAS)
    alvos = dict(itens)
    for nid, proposta in propostas.items():
        if nid not in alvos and proposta.get("antes_externo"):
            alvos[nid] = {"antes_campos": proposta["antes_externo"], "tipos": []}
    anki = Anki()
    notas = {str(n["noteId"]): n for n in anki("notesInfo", notes=list(map(int, propostas)))}
    planos, pendentes = {}, {}
    for nid, proposta in propostas.items():
        try:
            plano = preparar(alvos[nid], proposta, notas[nid])
        except (KeyError, ValueError) as err:
            pendentes[nid] = str(err)
            continue
        if any(plano):
            planos[nid] = plano
    print(f"{len(planos)} alterações prontas, {len(novos)} organizadores, {len(pendentes)} divergências de segurança", flush=True)
    if not args.aplicar or not (planos or novos):
        print(pendentes)
        return

    arquivo_backup = PASTA / "antes-aplicacao.json"
    arquivo_recibo = PASTA / "aplicacao.json"
    backup = carregar(arquivo_backup) if arquivo_backup.exists() else {}
    for nid in planos:
        backup.setdefault(nid, notas[nid])
    org_nids = sorted({int(nid) for entry in novos for nid in
                       entry["notas_antigas_suspender"] + entry["pais_feedback"]})
    org_antes = {str(n["noteId"]): n for n in anki("notesInfo", notes=org_nids)} if org_nids else {}
    for nid, nota in org_antes.items():
        backup.setdefault(nid, nota)
    salvar(arquivo_backup, backup)
    aplicados = carregar(arquivo_recibo)["aplicados"] if arquivo_recibo.exists() else {}
    with escrita(anki, "Comentários NEBLI 26/11 Codex", sync=True):
        organizadores = aplicar_organizadores(anki, novos, org_antes)
        salvar(PASTA / "organizadores-aplicados.json", organizadores)
        for nid, (fields, tags) in planos.items():
            if int(nid) in em_tela(anki):
                pendentes[nid] = "nota em revisão no momento da escrita"
                continue
            atual = anki("notesInfo", notes=[int(nid)])[0]
            try:
                fields, tags = preparar(alvos[nid], propostas[nid], atual)
            except (KeyError, ValueError) as err:
                pendentes[nid] = str(err)
                continue
            for media, caminho in propostas[nid].get("media", {}).items():
                if not any(media in IMAGEM.findall(value) for value in fields.values()):
                    continue
                src = PASTA.parents[1] / caminho
                dest = MIDIA / media
                if not dest.is_file():
                    nome = anki("storeMediaFile", filename=media, path=str(src.resolve()), deleteExisting=False)
                    if nome != media:
                        raise RuntimeError(f"mídia gravada como {nome}, esperado {media}")
                if sha256(src.read_bytes()).digest() != sha256(dest.read_bytes()).digest():
                    raise RuntimeError(f"mídia divergiu: {media}")
            if int(nid) in em_tela(anki):
                pendentes[nid] = "nota em revisão no momento da escrita"
                continue
            if fields:
                anki("updateNoteFields", note={"id": int(nid), "fields": fields})
            conferida = anki("notesInfo", notes=[int(nid)])[0]
            antigos = set(atual["cards"])
            atuais = set(conferida["cards"])
            novos = atuais - antigos
            if (any(campos(conferida).get(k) != v for k, v in fields.items())
                    or not antigos <= atuais or len(novos) != len(propostas[nid].get("adicionar_indices", []))):
                pendentes[nid] = "readback divergiu dos campos ou IDs esperados"
                continue
            if novos:
                antigos_info = anki("cardsInfo", cards=sorted(antigos))
                if antigos_info and all(card["queue"] == -1 for card in antigos_info):
                    anki("suspend", cards=sorted(novos))
            if tags and int(nid) not in em_tela(anki):
                anki("removeTags", notes=[int(nid)], tags=" ".join(tags))
                conferida = anki("notesInfo", notes=[int(nid)])[0]
            aplicados[nid] = {"campos": campos(conferida), "cards": conferida["cards"],
                              "tags": conferida["tags"], "evidencia": propostas[nid].get("evidence")}
            salvar(arquivo_recibo, {"aplicados": aplicados, "pendentes": pendentes})

        nid_idioma = "1795688939634"
        idioma = set(carregar(PASTA / "an14-english-text.json")) | set(carregar(PASTA / "an14-english-io-proposals.json"))
        if idioma <= aplicados.keys() and int(nid_idioma) not in em_tela(anki):
            recentes = {str(n["noteId"]): n for n in anki("notesInfo", notes=list(map(int, idioma)))}
            ok = all(all(campos(recentes[n]).get(k) == v for k, v in propostas[n]["fields"].items()) for n in idioma)
            original = campos(recentes[nid_idioma])[COMENTARIO]
            if ok and original == itens[nid_idioma]["antes_campos"][COMENTARIO] and fala_pendente(original):
                anki("updateNoteFields", note={"id": int(nid_idioma), "fields": {COMENTARIO:
                    original.rstrip() + f"<br><br>CORRIGIDO, {datetime.now():%d, %m, %y}."}})
                conferida = anki("notesInfo", notes=[int(nid_idioma)])[0]
                aplicados[nid_idioma]["campos"] = campos(conferida)
                salvar(arquivo_recibo, {"aplicados": aplicados, "pendentes": pendentes})

    from nebli.decks import SYNC_PENDENTE
    rodada["sync"] = not SYNC_PENDENTE.exists()
    restantes = pendencias(anki)
    for nid, item in itens.items():
        atual = aplicados.get(nid)
        organizador = next((o for o in organizadores.values() if not o.get("pendente") and item["nid"] in o["pais_feedback"]), None)
        if organizador and not atual:
            n = anki("notesInfo", notes=[item["nid"]])[0]
            atual = {"campos": campos(n)}
        prop = propostas.get(nid, {})
        ficou = restantes.get(int(nid), {})
        if atual:
            item["depois_campos"] = atual["campos"]
            item["reescrito"] = prop.get("reescrito", any(k in prop.get("fields", {}) for k in ("Text", "Extra", "Front", "Back")))
            item["modelo"] = prop.get("modelo") or item["modelo"]
            if item["reescrito"]:
                item["tab"] = "pendente: revisar na regeneração"
        if organizador:
            item["organizador_nid"] = organizador["nid"]
            item["comandos_evidencias"] = {"escrita": {"motivo": organizador["evidencia"],
                                                     "ja_atendido_conferido": True}}
        motivo = pendentes.get(nid) or (prop.get("pending") if not organizador else "") or ", ".join(ficou.get("tipos", []))
        if ficou or not atual:
            item["corrigido"] = "pendente: " + (motivo or "aguarda análise")
            estado = "pendente"
        else:
            item["corrigido"] = True
            estado = "visto" if prop.get("feedback") == "visto" else "aplicado_conferido"
        item["memoria"] = {"estado": estado, "como_melhorou": prop.get("evidence", ""),
                           "evidencia": {"proposta": prop.get("evidence", ""), "aberto": ficou.get("tipos", []),
                                         "motivo": motivo, "fonte": prop.get("source")},
                           "validacao_davi": "sem_validacao"}
    salvar(PASTA / "RODADA.json", rodada)
    salvar(PASTA / "pendencias-pos-aplicacao.json", list(restantes.values()))
    print(f"{len(aplicados)} lidas após a escrita, {len(restantes)} ainda marcadas, sync={rodada['sync']}")


if __name__ == "__main__":
    main()
