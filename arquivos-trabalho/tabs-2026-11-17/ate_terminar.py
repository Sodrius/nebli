"""Gera, confere e retoma os pendentes; aguarda a cota sem pedir nova intervenção."""
import fcntl
import os
import json
import re
import sqlite3
import subprocess
import sys
import time
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from nebli.decks import Anki
from nebli.explicacoes import collect, pendencia, store_path, style_version, STYLE

HERE = Path(__file__).parent
TZ = ZoneInfo("America/Sao_Paulo")
EXCLUSOES = (
    " -tag:NEBLI::2026-uc02-bioquimica-01-via-pentoses-radicais"
    " -tag:NEBLI::2026-uc02-bioquimica-02-metabolismo-lipidios"
    " -tag:NEBLI::2026-uc02-bioquimica-03-funcoes-depuracao"
    " -tag:NEBLI::2026-uc02-histologia-01-tecidos-epiteliais"
)
COMENTARIOS = (ROOT / "arquivos-trabalho/comentarios-2026-11-17/tabs-pendentes-query.txt").read_text().strip()
QUERY = f"(deck:NEBLI* OR {COMENTARIOS})" + EXCLUSOES


def registrar(**data):
    data["em"] = datetime.now(TZ).isoformat()
    target = HERE / "supervisao-atual.json"
    temporary = target.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    temporary.replace(target)
    print(json.dumps(data, ensure_ascii=False), flush=True)


def conferir():
    cards = collect(Anki(), QUERY)
    with sqlite3.connect(store_path().as_uri() + "?mode=ro", uri=True) as db:
        saved = {cid: (digest, status, texto, estilo) for cid, digest, status, texto, estilo in
                 db.execute("select card_id, hash, status, texto, estilo from explicacoes")}
    current_style = style_version(STYLE.read_text())
    reasons = Counter()
    pending = []
    vazios = []
    for card in cards:
        row = saved.get(card["cardId"])
        reason = pendencia(card, row[:3] if row else None,
                           preservar_formato_antigo=bool(row and row[3] != current_style))
        if cloze_vazio(card):
            vazios.append({"card_id": card["cardId"], "note_id": card["note"],
                           "ord": card["ord"], "motivo": "Índice cloze sem lacuna no Text; card preservado."})
            reason = reason or "card_vazio"
        if reason:
            reasons[reason] += 1
            pending.append(card["cardId"])
    result = {"total": len(cards), "validos": len(cards) - len(pending),
              "pendentes": len(pending), "motivos": dict(reasons), "ids": pending,
              "consulta": QUERY, "estilos_antigos_validos_preservados": True}
    result["cards_vazios"] = vazios
    result["pendentes_geraveis"] = len(pending) - len(vazios)
    (HERE / "saldo-atual.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
    return result


def cloze_vazio(card):
    """Reconhece só o irmão cujo índice deixou de existir, sem apagar o card."""
    raw = card.get("fields", {}).get("Text", {}).get("value", "")
    indices = {int(n) for n in re.findall(r"\{\{c(\d+)::", raw)}
    return bool(indices) and card["ord"] + 1 not in indices


def quota_messages(since):
    messages = []
    for path in (ROOT / "arquivos-trabalho/tabs-cli-logs").glob("lote-*/eventos.jsonl"):
        if path.stat().st_mtime < since:
            continue
        for line in path.read_text().splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            message = event.get("message") or (event.get("error") or {}).get("message", "")
            if "usage limit" in message:
                messages.append(message)
    return messages


def proxima_tentativa(messages, now):
    resets = []
    for message in messages:
        match = re.search(r"try again at (.+?)(?:\.$|$)", message)
        if not match:
            continue
        value = re.sub(r"(\d+)(st|nd|rd|th)\b", r"\1", match.group(1)).strip()
        for fmt in ("%b %d, %Y %I:%M %p", "%I:%M %p"):
            try:
                parsed = datetime.strptime(value, fmt).replace(tzinfo=TZ)
            except ValueError:
                continue
            if fmt == "%I:%M %p":
                parsed = parsed.replace(year=now.year, month=now.month, day=now.day)
            # Se o lote terminou depois do reset anunciado, retomar logo;
            # uma hora sem data não autoriza adiar automaticamente um dia.
            resets.append(max(parsed + timedelta(minutes=2), now + timedelta(minutes=2)))
            break
    return max(resets) if resets else now + timedelta(minutes=30)


def main():
    lock = (HERE / "supervisor.lock").open("w")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    if len(sys.argv) == 3 and sys.argv[1] == "--aguardar-pid":
        pid = int(sys.argv[2])
        registrar(estado="aguardando_gerador_existente", pid=pid)
        while True:
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                break
            time.sleep(30)
    failures = 0
    rodada = 0
    while True:
        try:
            saldo = conferir()
        except Exception as error:
            registrar(estado="aguardando_anki", motivo=str(error), nova_tentativa_segundos=300)
            time.sleep(300)
            continue
        if not saldo["pendentes"]:
            registrar(estado="concluido", **{k: v for k, v in saldo.items() if k != "ids"},
                      limite="Quatro tags reservadas a outras janelas excluídas da consulta.")
            return
        if not saldo["pendentes_geraveis"]:
            registrar(estado="concluido_com_cards_vazios",
                      **{k: v for k, v in saldo.items() if k != "ids"},
                      limite="Quatro tags reservadas excluídas; cards vazios preservados, sem explicação inventada.")
            return
        rodada += 1
        lote = 10 if saldo["pendentes_geraveis"] <= 150 else 50
        stamp = datetime.now(TZ).strftime("%Y%m%d-%H%M%S")
        log = HERE / f"ate-terminar-{stamp}.log"
        registrar(estado="gerando", rodada=rodada, pendentes=saldo["pendentes"],
                  motivos=saldo["motivos"], workers=8, lote=lote, log=str(log))
        started = time.time()
        with log.open("w") as output:
            result = subprocess.run(
                [sys.executable, "-u", "-m", "nebli.explicacoes", "gerar", QUERY,
                 "--pendentes", "--backend", "codex", "--lote", str(lote), "--workers", "8"],
                cwd=ROOT, stdout=output, stderr=subprocess.STDOUT)
        messages = quota_messages(started)
        if messages:
            reset = proxima_tentativa(messages, datetime.now(TZ))
            registrar(estado="aguardando_cota", retoma_em=reset.isoformat(),
                      motivo=messages[-1], log=str(log))
            while datetime.now(TZ) < reset:
                time.sleep(min(60, max(1, (reset - datetime.now(TZ)).total_seconds())))
            continue
        text = log.read_text()
        if result.returncode or "lote falhou" in text:
            failures += 1
        else:
            failures = 0
        if failures >= 3:
            registrar(estado="erro_persistente", log=str(log),
                      motivo="Três passagens falharam sem aviso de cota; requer diagnóstico.")
            return
        # Uma consulta agrupada entre passagens; não faz polling do Anki durante a geração.
        time.sleep(10)


if __name__ == "__main__":
    main()
