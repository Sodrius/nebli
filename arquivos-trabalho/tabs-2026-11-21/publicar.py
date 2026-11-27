"""Consolida os rascunhos e publica os IDs conferidos, guardando recibo."""
from collections import Counter
from contextlib import closing
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import os
import re
import sqlite3
import sys

from nebli import explicacoes as exp
from nebli.decks import Anki, em_tela, escrita

folder = Path(__file__).resolve().parent
ready_path = folder / "conferidos.sqlite"
sources = ["rascunhos.sqlite", "adicional.sqlite", "retentativas.sqlite", "terceira.sqlite", "quarta.sqlite", "final-retentativa.sqlite", "ultimos.sqlite", "reserva.sqlite"]
queue = json.loads((folder / "fila-publicacao.json").read_text())
ordered = list(dict.fromkeys(queue["antigos"] + queue["faltantes"] + queue["antigos_reserva"][:25]))
version = exp.style_version(exp.STYLE.read_text())
highlight = re.compile(r"\*\*[^*\n]+\*\*")
boilerplate = re.compile(r"(?i)^(?:Um detalhe lateral(?:[^.\n]{0,50})?|O aspecto lateral(?:[^.\n]{0,30})?)\s*[:.]\s*")
risky = re.compile(
    r"(?is)\b(para (?:aumentar|otimizar|maximizar|ampliar) (?:a |o )?(?:virulência|tropismo|"
    r"transmissão|patogenicidade|replicação viral)|evasão (?:da|de) triagem|"
    r"contorn\w+ (?:a |o )?triagem|[ACGT]{24,}|protocolo (?:de cultivo|de resgate viral))\b"
)
meta = re.compile(r"(?i)\b(?:(?:são|é) o alvo(?=[,.!:])|(?:o|no|neste|nesse) (?:enunciado|cloze|card)\b|"
                  r"faltam são|o que a lacuna)\b")

def read(path):
    return json.loads(path.read_text()) if path.exists() else {}

def write(name, value):
    dest = folder / name
    temp = dest.with_suffix(dest.suffix + f".{os.getpid()}.tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=1))
    temp.replace(dest)

def editorial(body):
    body = re.sub(r"(?im)\s*(são|é) o alvo:", ":", body)
    body = re.sub(r"(?im)^Os (?:três|dois) mediadores que faltam são", "Os mediadores são", body)
    blocks = re.split(r"\n\s*\n", body.strip())
    blocks[-1] = boilerplate.sub("", blocks[-1])
    if blocks[-1]:
        blocks[-1] = blocks[-1][0].upper() + blocks[-1][1:]
    return "\n\n".join(blocks)

def stage():
    direct = read(folder / "edicoes-diretas.json")
    overrides = read(folder / "edicoes.json") | direct
    rejected = read(folder / "recusados-editorial.json")
    bold = read(folder / "destaques.json")
    urls = read(folder / "links.json")
    fixed_urls = read(folder / "links-corrigidos.json")
    confirmed_urls = set(read(folder / "links-confirmados.json"))
    statuses, ready, rows, retried = {}, {}, {}, set()
    for file in sources:
        path = folder / file
        if not path.exists():
            continue
        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as source:
            for row in source.execute("select * from explicacoes"):
                cid, _, _, status, body, reason, style, _, _ = row
                statuses[cid] = reason or status
                if style == version and cid not in rows and str(cid) in direct and status != "ok":
                    rows[cid] = ((*row[:3], "ok", "", None, *row[6:]), [])
                if status == "ok" and style == version:
                    rows[cid] = (row, exp.ler_fontes(source, cid, body))
                    if file in ("retentativas.sqlite", "terceira.sqlite", "quarta.sqlite", "final-retentativa.sqlite", "ultimos.sqlite"):
                        retried.add(cid)
    with closing(exp.open_store(ready_path)) as review, review:
        for cid in ordered:
            if not (record := rows.get(cid)):
                continue
            row, footnotes = record
            body = row[4]
            edition = overrides.get(str(cid), {})
            if edition.get("texto"):
                body = edition["texto"]
            if edition.get("fontes"):
                footnotes = exp.fontes_validas(edition["fontes"])
            footnotes = list(dict.fromkeys((title, fixed_urls.get(url, url)) for title, url in footnotes))
            good_notes = [(title, url) for title, url in footnotes
                          if url in confirmed_urls or urls.get(url, {}).get("http") not in (404, 410)]
            invalid_source = bool(footnotes and not good_notes)
            footnotes = good_notes
            body = editorial(body)
            blocks = re.split(r"\n\s*\n", body)
            emphasis = bold.get(str(cid), {})
            if emphasis.get("hash") == sha256(body.encode()).hexdigest():
                for key, index in (("inicio", 0), ("fim", -1)):
                    if (token := emphasis.get(key)) and token in blocks[index]:
                        blocks[index] = blocks[index].replace(token, "**" + token + "**", 1)
                body = "\n\n".join(blocks)
            fault = (exp.problema_estilo(body)
                     or (rejected.get(str(cid)) if str(cid) not in direct and cid not in retried else None)
                     or ("referência inválida" if invalid_source else "fonte ausente" if not footnotes else None)
                     or ("abertura ou fechamento sem negrito" if not highlight.search(blocks[0])
                         or not highlight.search(blocks[-1]) else None)
                     or ("fechamento em tópicos" if exp.TOPICO.match(blocks[-1]) else None)
                     or ("frase metatextual" if meta.search(body) else None)
                     or ("detalhe operacional a conferir" if risky.search(body) else None))
            if fault:
                statuses[cid] = fault
                continue
            review.execute("insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)",
                           (*row[:4], body, *row[5:]))
            exp.gravar_fontes(review, cid, body, footnotes)
            ready[cid] = body
    result = {"aptos": [cid for cid in ordered if cid in ready],
              "pendencias": {cid: statuses.get(cid, "ainda sem rascunho") for cid in ordered if cid not in ready}}
    write("triagem.json", result)
    print(f"{len(ready)}/{len(ordered)} aptos", Counter(reason if len(reason) < 120 else "parecer pediu correção" for reason in result["pendencias"].values()).most_common(8), flush=True)
    return result

def publish():
    if not (folder / "revisor-mestre-parecer.json").exists():
        raise SystemExit("Aguardando parecer da amostra editorial.")
    ank = Anki()
    result = stage()
    journal = read(folder / "publicados.json")
    published = {cid for entry in journal for cid in entry["publicados"]} if journal else set()
    ready = set(result["aptos"]) - published
    prior_replaced = len(published.intersection(queue["antigos"] + queue["antigos_reserva"]))
    old = [cid for cid in queue["antigos"] + queue["antigos_reserva"] if cid in ready][:max(0, 1000 - prior_replaced)]
    missing = [cid for cid in queue["faltantes"] if cid in ready]
    if not old and not missing:
        return
    # AnkiConnect confere os campos atuais e protege a nota em exibição e seus irmãos.
    with escrita(ank, "Tabs 21/11", sync=False):
        report = exp.publicar_base(ank, ready_path, old + missing, substituir=True)
        fresh = set(report["publicados"])
        report["imagens"] = []
        report["pendencias_imagem"] = {}
        with closing(exp.open_store()) as live:
            for figure in read(folder / "figuras-aprovadas.json"):
                cid = figure["cid"]
                if cid not in fresh:
                    continue
                try:
                    if live.execute("select note_id from explicacoes where card_id=?", (cid,)).fetchone()[0] in em_tela(ank):
                        continue
                    exp.anexar_imagem(ank, cid, figure["arquivo"], figure["alternativo"], db=live)
                    report["imagens"].append(cid)
                except (ValueError, RuntimeError, sqlite3.Error) as error:
                    report["pendencias_imagem"][cid] = str(error)
    report["quando"] = datetime.now().isoformat(timespec="seconds")
    write("publicados.json", (journal or []) + [report])
    with closing(exp.open_store()) as live, closing(exp.open_store(ready_path)) as reviewed:
        check = [cid for cid in report["publicados"] if live.execute(
            "select hash,texto,estilo from explicacoes where card_id=?", (cid,)).fetchone() != reviewed.execute(
            "select hash,texto,estilo from explicacoes where card_id=?", (cid,)).fetchone()]
        figures = (live.execute("select count(distinct card_id) from explicacao_imagens where card_id in (" +
                                ",".join("?" for _ in report["publicados"]) + ")", report["publicados"]).fetchone()[0]
                   if report["publicados"] else 0)
    write("readback.json", {"conferidos": len(report["publicados"]), "divergencias": check, "com_imagem": figures})
    print(len(report["publicados"]), "publicados;", Counter(report["pendentes"].values()), flush=True)

if __name__ == "__main__":
    publish() if sys.argv[1:] == ["publicar"] else stage()
