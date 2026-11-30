"""Campanha de regeneração dos Tabs do primeiro ano no padrão atual (Davi, 29/11: “roda todos e começa a rodar para gerar com
5 agentes todos os que faltam do primeiro ano conforme o padrão novo / deixa pronto isso na fila”).

Lê fila.json (lotes de até 12 cards por deck, em ordem de prioridade), roda 5 lotes ao mesmo tempo, cada um num processo
`nebli.explicacoes gerar` com base de trabalho própria, lotes internos de 2 cards (lotes maiores travaram em 29/11) e limite de
tempo (lote parado é morto e volta à fila). A trava de abertura do gerador recusa paráfrase do card; recusado fica `revisar` e
volta numa repescagem. Publicação serializada com `publicar-base --substituir` (protege a nota em tela e confere o hash).
Backend Claude, sempre (30/11, Davi: “não usa o codex”, que revoga o “pode usar o codex para fazer tab também” do mesmo dia):
limite de uso atingido significa devolver o lote à fila e esperar, nunca trocar de executor. 10 lotes em paralelo.
Retomável: o estado de cada lote fica em fila.json (pendente, gerando, publicado, parcial, falhou).

    python3 arquivos-trabalho/tabs-regeneracao/rodar.py [--paralelo 10] [--max-lotes N]
    python3 arquivos-trabalho/tabs-regeneracao/rodar.py --status
"""
import json, sqlite3, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
FILA = AQUI / "fila.json"
BASES = AQUI / "bases"
LOG = AQUI / "rodar.log"
LIMITE_S = 75 * 60            # até 6 chamadas de no máximo 10 min (explicacoes.claude mata o grupo no limite)
trava_fila, trava_pub = threading.Lock(), threading.Lock()


def log(msg):
    linha = f"{datetime.now():%d/%m %H:%M:%S} {msg}"
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(linha + "\n")
    print(linha, flush=True)


def ler():
    return json.loads(FILA.read_text(encoding="utf-8"))


def salvar_lote(i, **campos):
    with trava_fila:
        f = ler()
        f["lotes"][i].update(campos)
        tmp = FILA.with_suffix(".tmp")
        tmp.write_text(json.dumps(f, ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(FILA)


def rodar_lote(i, lote):
    ids = lote["cards"]
    base = BASES / f"lote-{i:05d}.sqlite"
    salvar_lote(i, situacao="gerando", inicio=datetime.now().isoformat(timespec="seconds"))
    for tentativa in (1, 2):
        alvo = ids if tentativa == 1 else faltam
        cmd = [sys.executable, "-m", "nebli.explicacoes", "gerar", "cid:" + ",".join(map(str, alvo)), "--base", str(base),
               "--backend", "claude", "--workers", "1", "--lote", "2", "--refazer"]
        try:
            subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, timeout=LIMITE_S)
        except subprocess.TimeoutExpired:
            log(f"lote {i} ({lote['deck']}): parado {LIMITE_S // 60} min, morto (tentativa {tentativa})")
        ok = set()
        if base.exists():
            with sqlite3.connect(base) as db:
                ok = {r[0] for r in db.execute("select card_id from explicacoes where status='ok' and trim(texto)!=''")}
        faltam = [c for c in ids if c not in ok]
        if not faltam:
            break
    pub = [c for c in ids if c in ok]
    gerou = base.exists() and sqlite3.connect(base).execute("select count(*) from explicacoes").fetchone()[0]
    if not pub and not gerou:
        # 29/11: com o limite de uso estourado, 313 lotes “falharam” em segundos sem gerar nada. Volta à fila e espera.
        salvar_lote(i, situacao="pendente")
        log(f"lote {i}: nada gerado (limite de uso ou CLI fora): volta à fila; pausa de 15 min neste worker")
        time.sleep(15 * 60)
        return
    if pub:
        arq = BASES / f"lote-{i:05d}-ids.json"
        arq.write_text(json.dumps(pub))
        with trava_pub:
            r = subprocess.run([sys.executable, "-m", "nebli.explicacoes", "publicar-base", str(base), str(arq), "--substituir"],
                               cwd=RAIZ, capture_output=True, text=True, timeout=600)
        if r.returncode:
            log(f"lote {i}: publicação falhou: {(r.stderr or r.stdout)[-300:]}")
            salvar_lote(i, situacao="falhou", erro=(r.stderr or r.stdout)[-300:])
            return
    situacao = "publicado" if not faltam else ("parcial" if pub else "falhou")
    salvar_lote(i, situacao=situacao, publicados=len(pub) + (ler()["lotes"][i].get("publicados", 0) if lote.get("repescagens") else 0), revisar=faltam, fim=datetime.now().isoformat(timespec="seconds"))
    log(f"lote {i} ({lote['deck']}): {situacao}, {len(pub)}/{len(ids)} publicados" + (f", revisar {faltam}" if faltam else ""))


def status():
    f = ler()
    from collections import Counter
    c = Counter(l["situacao"] for l in f["lotes"])
    pub = sum(l.get("publicados", 0) for l in f["lotes"])
    print(f"lotes {len(f['lotes'])}: {dict(c)}; Tabs publicados {pub} de {f['total']}")


def main(a):
    if "--status" in a:
        return status()
    par = int(a[a.index("--paralelo") + 1]) if "--paralelo" in a else 10
    mx = int(a[a.index("--max-lotes") + 1]) if "--max-lotes" in a else None
    BASES.mkdir(exist_ok=True)
    f = ler()
    for i, l in enumerate(f["lotes"]):          # retomada: o que estava gerando quando parou volta a pendente
        if l["situacao"] == "gerando":
            salvar_lote(i, situacao="pendente")
    while True:
        todo = [(i, l) for i, l in enumerate(ler()["lotes"]) if l["situacao"] == "pendente"]
        if not todo:   # repescagem: falhou/parcial voltam com os cards que faltam, até 2 vezes por lote
            for i, l in enumerate(ler()["lotes"]):
                if l["situacao"] in ("falhou", "parcial") and l.get("repescagens", 0) < 2:
                    salvar_lote(i, situacao="pendente", cards=l.get("revisar") or l["cards"], repescagens=l.get("repescagens", 0) + 1)
            todo = [(i, l) for i, l in enumerate(ler()["lotes"]) if l["situacao"] == "pendente"]
            if not todo:
                break
            log(f"repescagem: {len(todo)} lotes")
        if mx:
            todo = todo[:mx]
        log(f"passada: {len(todo)} lotes pendentes, {par} em paralelo")
        with ThreadPoolExecutor(par) as ex:
            for fut in [ex.submit(rodar_lote, i, l) for i, l in todo]:
                try:
                    fut.result()
                except Exception as e:
                    log(f"erro: {e!r}")
        if mx:
            break
    log("fim"); status()


if __name__ == "__main__":
    main(sys.argv[1:])
