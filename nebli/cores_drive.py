"""Reconciliar as cores das pastas de aula do primeiro ano com o Anki vivo.

    python3 -m nebli.cores_drive             # simulação, sem credencial do Drive
    python3 -m nebli.cores_drive --aplicar   # atualização e conferência pela API
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from nebli import fontes, rotulos
from nebli.decks import Anki, ROOT
from nebli.preflight import chunks, deck_query

PASTA = fontes.PESSOAL / "Material de estudo" / "A - Primeiro ano (2026)"
ID_RAIZ = "1toq3zaiNhNfMWPUCyR0XzV2bwsEmXPOJ"
CONTA = "dpbdes@gmail.com"
ALIASES = ROOT / "config" / "cores-drive-aulas.json"
CACHE = ROOT / ".cache" / "cores-drive"
AULA = re.compile(r"^(\d{2})\b")
INICIO_ANO = datetime(2026, 1, 1, tzinfo=timezone.utc)
CORES = {"vermelho": "#ff0000", "azul": "#0000ff", "branco": "#ffffff"}
API = "https://www.googleapis.com/drive/v3/"
OAUTH = "https://oauth2.googleapis.com/token"


def ler_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def gravar_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as arquivo:
        tmp = Path(arquivo.name)
        try:
            json.dump(data, arquivo, ensure_ascii=False, indent=2)
            arquivo.write("\n")
            arquivo.close()
            tmp.replace(path)
        finally:
            tmp.unlink(missing_ok=True)


def id_drive(path):
    return subprocess.run(
        ["xattr", "-p", "com.google.drivefs.item-id#S", str(path)],
        capture_output=True, text=True, check=True,
    ).stdout.strip()


def pastas_aulas(root):
    if id_drive(root) != ID_RAIZ:
        raise RuntimeError("A pasta local não corresponde ao Drive pessoal do primeiro ano")
    for uc in sorted(root.iterdir()):
        if not re.fullmatch(r"UC\d{2}", uc.name) or not uc.is_dir():
            continue
        for pasta in sorted(uc.iterdir()):
            if not pasta.is_dir() or pasta.is_symlink():
                continue
            if AULA.match(pasta.name):
                yield pasta
            else:
                yield from sorted(
                    sub for sub in pasta.iterdir()
                    if AULA.match(sub.name) and sub.is_dir() and not sub.is_symlink()
                )


def chave_deck(nome):
    partes = rotulos.arvore(nome).split("::")
    uc = rotulos.uc_de(nome)
    if not uc:
        return None
    caminho = partes[partes.index(uc) + 1:]
    if caminho and re.fullmatch(r"P\d+", caminho[0]):
        caminho = caminho[1:]
    if len(caminho) < 2:
        return None
    componente, aula = caminho[:2]
    return uc, fontes._norm(componente).removesuffix(" ok"), fontes._norm(aula)


def vincular(pastas, decks, root, aliases, fontes_locais):
    indice = defaultdict(list)
    for k in decks:
        indice[k[0]].append(k)
    for pasta in pastas:
        partes = pasta.relative_to(root).parts
        uc, nome = partes[0], fontes._norm(partes[-1])
        componente = fontes._norm(partes[-2]) if len(partes) == 3 else ""
        numero, _, titulo = nome.partition(" ")
        chave = "/".join(filter(None, [uc, componente, numero]))
        if chave in aliases:
            alvos = {tuple(entrada.split("/", 1)) for entrada in aliases[chave]}
            candidatos = [k for k in indice[uc] if k[1:] in alvos]
        else:
            candidatos = []
            for k in indice[uc]:
                num_deck, _, titulo_deck = k[2].partition(" ")
                if not num_deck.isdecimal():
                    titulo_deck = k[2]
                mesmo_numero = uc in {"UC03", "UC19"} and num_deck == numero
                mesmo_titulo = titulo and titulo == titulo_deck and (not componente or componente == k[1])
                if mesmo_numero or mesmo_titulo:
                    candidatos.append(k)
            if len(candidatos) > 1:
                yield pasta, None
                continue
        if not candidatos:
            candidatos = [k for k in fontes_locais.get(pasta, []) if k in decks]
            if len(candidatos) > 1:
                yield pasta, None
                continue
        yield pasta, candidatos


def decks_vivos(call):
    por_aula = defaultdict(list)
    nomes = call("deckNamesAndIds")
    canonicos = {rotulos.arvore(nome) for nome in nomes}
    for nome, deck_id in nomes.items():
        chave = chave_deck(nome)
        if not chave:
            continue
        pai = rotulos.arvore(nome).rsplit("::", 1)[0]
        if pai in canonicos and chave_deck(pai) == chave:
            continue
        por_aula[chave].append((nome, deck_id))
    return por_aula


def datas_vivas(call, decks, chaves, agora):
    consultas = [(chave, nome, did) for chave in sorted(chaves) for nome, did in decks[chave]]
    datas = {}
    for lote in chunks(consultas, size=16):
        respostas = call("multi", actions=[
            {"action": "findCards", "params": {"query": deck_query(nome) + " -tag:NEBLI::retirado::*"}}
            for _, nome, _ in lote
        ])
        if len(respostas) != len(lote):
            raise RuntimeError("Resposta incompleta do Anki ao consultar os decks")
        for (chave, _, did), resposta in zip(lote, respostas):
            if isinstance(resposta, dict):
                if resposta.get("error"):
                    raise RuntimeError("O Anki não conseguiu conferir todos os decks")
                resposta = resposta.get("result")
            if not isinstance(resposta, list) or not all(isinstance(card, int) for card in resposta):
                raise RuntimeError("O Anki não conseguiu conferir todos os decks")
            if resposta:
                # Mover cards de uma aula anterior preserva o ID antigo do card.
                # O ID do deck local é o timestamp de criação, preservado em revisões.
                criacao = datetime.fromtimestamp(did / 1000, timezone.utc)
                data = criacao if INICIO_ANO <= criacao <= agora else datetime.fromtimestamp(min(resposta) / 1000, timezone.utc)
                datas[chave] = min(datas.get(chave, data), data)
    return datas


def registros():
    datas = {}
    pastas = defaultdict(set)
    corridas = {}
    for path in (ROOT / "arquivos-trabalho").glob("deck-aula-*/receipt*.json"):
        try:
            recibo = ler_json(path)
            chave = chave_deck(recibo["deck"])
            if (not chave or not recibo.get("notes", recibo.get("notas"))
                    or any(recibo.get(key) for key in ("problems", "falhas_pos", "falhas_render"))):
                continue
            data = datetime.fromisoformat(recibo["at"])
            if data.tzinfo is not None:
                datas[chave] = min(datas.get(chave, data), data)
                corridas.setdefault(path.parent, set()).add(chave)
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
    for corrida, chaves in corridas.items():
        try:
            buscas = ler_json(corrida / "fontes.json").get("buscas", [])
            for busca in buscas:
                if busca.get("onde") == "drive pessoal: pasta da aula" and busca.get("existe"):
                    pastas[Path(busca["caminho"])].update(chaves)
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
    return datas, pastas


def cor(data, agora):
    if data is None:
        return "vermelho"
    return "branco" if agora - data >= timedelta(days=7) else "azul"


def planejar(call, root, agora):
    decks = decks_vivos(call)
    if not decks:
        raise RuntimeError("A coleção ativa do Anki não contém decks do primeiro ano")
    recibos, fontes_locais = registros()
    vinculos = list(vincular(pastas_aulas(root), decks, root, ler_json(ALIASES), fontes_locais))
    if not vinculos:
        raise RuntimeError("Nenhuma pasta de aula foi encontrada no Drive do primeiro ano")
    qtd = Counter(k for _, chaves in vinculos for k in chaves or [])
    datas = datas_vivas(call, decks, qtd, agora)
    primeira = {k: min(data, recibos.get(k, data)) for k, data in datas.items()}
    aulas = []
    for pasta, chaves in vinculos:
        item = {"pasta": pasta.relative_to(root).as_posix(), "id": id_drive(pasta)}
        if chaves is None or any(qtd[k] > 1 for k in chaves):
            aulas.append(dict(item, estado="vínculo ambíguo"))
            continue
        datas_aula = [primeira[k] for k in chaves if k in primeira]
        data = max(datas_aula, default=None)
        aulas.append(dict(item, cor=cor(data, agora), primeira_instalacao=data.isoformat() if data else None,
                          decks=[decks[k][0][0] for k in chaves if k in primeira]))
    return aulas


def acesso():
    token = os.environ.get("NEBLI_DRIVE_ACCESS_TOKEN")
    if token:
        return token
    padrao = Path.home() / ".config" / "gcloud" / "application_default_credentials.json"
    caminho = Path(os.environ.get("GOOGLE_APPLICATION_CREDENTIALS", str(padrao))).expanduser()
    try:
        cred = ler_json(caminho)
    except FileNotFoundError:
        raise RuntimeError("falta autorizar a API do Google Drive com a conta pessoal") from None
    campos = ("client_id", "client_secret", "refresh_token")
    if cred.get("type") != "authorized_user" or not all(cred.get(k) for k in campos):
        raise RuntimeError("a credencial do Drive precisa ser OAuth de usuário com renovação")
    dados = {k: cred[k] for k in campos}
    dados["grant_type"] = "refresh_token"
    with urlopen(Request(OAUTH, data=urlencode(dados).encode()), timeout=10) as resposta:
        return json.load(resposta)["access_token"]


def drive(token, path, campos, *, dados=None):
    req = Request(API + path + "?" + urlencode(campos), headers={
        "Authorization": f"Bearer {token}", "Content-Type": "application/json",
    }, method="GET" if dados is None else "PATCH",
        data=json.dumps(dados).encode() if dados is not None else None)
    with urlopen(req, timeout=10) as response:
        return json.load(response)


def rgb(hexadecimal):
    return [int(hexadecimal[i:i + 2], 16) for i in (1, 3, 5)]


def aplicar(aulas, token):
    conta = drive(token, "about", {"fields": "user(emailAddress),folderColorPalette"})
    if conta["user"]["emailAddress"].casefold() != CONTA:
        raise RuntimeError("a credencial de cores pertence a outra conta Google")
    paleta = conta["folderColorPalette"]
    cores = {cor: min(paleta, key=lambda amostra: sum((a - b) ** 2 for a, b in zip(rgb(alvo), rgb(amostra))))
             for cor, alvo in CORES.items()}

    def atualizar(aula):
        if "cor" not in aula:
            return dict(aula, resultado="pendente")
        path = "files/" + aula["id"]
        parametros = {"fields": "id,mimeType,trashed,folderColorRgb", "supportsAllDrives": "true"}
        try:
            anterior = drive(token, path, parametros)
            if anterior["mimeType"] != "application/vnd.google-apps.folder" or anterior.get("trashed"):
                return dict(aula, resultado="pendente", erro="pasta ausente no Drive")
            desejada = cores[aula["cor"]]
            if anterior.get("folderColorRgb", "").lower() == desejada.lower():
                return dict(aula, resultado="conferida", rgb=desejada)
            nova = drive(token, path, parametros, dados={"folderColorRgb": desejada})
            if nova.get("folderColorRgb", "").lower() != desejada.lower():
                return dict(aula, resultado="pendente", erro="a API não confirmou a cor")
            return dict(aula, resultado="atualizada", rgb=desejada)
        except (OSError, ValueError, KeyError) as e:
            erro = f"Google Drive HTTP {e.code}" if isinstance(e, HTTPError) else type(e).__name__
            return dict(aula, resultado="pendente", erro=erro)

    with ThreadPoolExecutor(max_workers=6) as pool:
        return list(pool.map(atualizar, aulas))


def sincronizar(call=None, *, gravar=False, relatorio=None):
    relatorio = relatorio or CACHE / ("ultima.json" if gravar else "simulacao.json")
    CACHE.mkdir(parents=True, exist_ok=True)
    agora = datetime.now(timezone.utc)
    resultado = {"at": agora.isoformat(), "estado": "simulação"}
    with (CACHE / "sincronizacao.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            token = acesso() if gravar else None
            aulas = planejar(call or Anki(), PASTA, agora)
            if token:
                aulas = aplicar(aulas, token)
                resultado["estado"] = "pendente" if any(a["resultado"] == "pendente" for a in aulas) else "conferido"
            resultado.update(aulas=aulas, cores=dict(Counter(a.get("cor", "indefinida") for a in aulas)))
            if token:
                resultado["resultados"] = dict(Counter(a["resultado"] for a in aulas))
        except subprocess.CalledProcessError:
            resultado.update(estado="pendente", erro="Não foi possível ler os IDs no Google Drive para computador")
        except (OSError, RuntimeError, ValueError, KeyError) as e:
            erro = f"Google Drive HTTP {e.code}" if isinstance(e, HTTPError) else str(e)
            resultado.update(estado="pendente", erro=erro)
        gravar_json(relatorio, resultado)
    resumo = {k: v for k, v in resultado.items() if k != "aulas"}
    print("Cores das pastas no Drive", json.dumps(resumo, ensure_ascii=False), file=sys.stderr)
    return resultado


def depois_de_instalar(call, corrida, nome="cores-drive.json"):
    """Registrar o resultado do Drive depois de liberar a janela de escrita do Anki."""
    try:
        sincronizar(call, gravar=True, relatorio=corrida / nome)
    except OSError as e:
        print(f"Cores das pastas no Drive pendentes: {e}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aplicar", action="store_true")
    parser.add_argument("--relatorio", type=Path)
    args = parser.parse_args()
    resultado = sincronizar(gravar=args.aplicar, relatorio=args.relatorio)
    return int(resultado["estado"] == "pendente")


if __name__ == "__main__":
    raise SystemExit(main())
