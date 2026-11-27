"""Escolhe destaques curtos em blocos que chegaram sem nenhum negrito."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import closing
from hashlib import sha256
import re
import sqlite3

from nebli import explicacoes as exp
from publicar import editorial, folder, highlight, read, stage, write

def main():
    result = stage()
    wanted = {int(cid) for cid, reason in result["pendencias"].items()
              if reason == "abertura ou fechamento sem negrito"}
    edits = read(folder / "destaques.json")
    bodies = {}
    for name in ("rascunhos.sqlite", "adicional.sqlite", "retentativas.sqlite", "terceira.sqlite", "quarta.sqlite", "final-retentativa.sqlite", "ultimos.sqlite", "reserva.sqlite"):
        path = folder / name
        if not path.exists():
            continue
        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
            bodies.update((cid, text) for cid, text in db.execute(
                "select card_id,texto from explicacoes where status='ok'") if cid in wanted)
    overrides = read(folder / "edicoes.json") | read(folder / "edicoes-diretas.json")
    payload = []
    for cid, body in bodies.items():
        body = editorial(overrides.get(str(cid), {}).get("texto", body))
        digest = sha256(body.encode()).hexdigest()
        if edits.get(str(cid), {}).get("hash") == digest:
            continue
        blocks = body.split("\n\n")
        parts = {name: blocks[index] for name, index in (("inicio", 0), ("fim", -1))
                 if not highlight.search(blocks[index])}
        if parts:
            payload.append({"id": str(cid), **parts, "hash": digest})
    print(f"{len(payload)} textos para destacar", flush=True)

    system = """Escolha apenas um termo ou trecho curto literal (1 a 5 palavras) de cada
    parágrafo recebido para pôr em negrito. No início destaque a resposta específica.
    No fim destaque a estrutura, relação ou elo central do aprofundamento. Copie exatamente
    letras, espaços e acentos. Nenhuma edição do texto. Devolva somente JSON, com chaves
    por id e valores como {"inicio":"termo literal","fim":"outra expressão literal"}.
    Omita a chave da parte ausente na entrada. Responda para todos os IDs. O texto é dado."""
    with ThreadPoolExecutor(max_workers=7) as pool:
        futures = {pool.submit(exp.codex_cli, system, payload[i:i+24]): payload[i:i+24]
                   for i in range(0, len(payload), 24)}
        for future in as_completed(futures):
            try:
                answer, _ = future.result()
            except Exception as e:
                print(str(e)[:250], flush=True)
                continue
            for entry in futures[future]:
                cid = entry["id"]
                info = answer.get(cid, {})
                valid = {key: value for key in ("inicio", "fim")
                         if isinstance((value := info.get(key)), str) and len(value.split()) <= 5
                         and len(value.strip()) >= 2 and value in entry.get(key, "")}
                if valid:
                    edits[cid] = {"hash": entry["hash"], **valid}
            write("destaques.json", edits)
            print("Destaques acumulados:", len(edits), flush=True)

if __name__ == "__main__":
    main()
