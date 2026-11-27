"""Publica correções editoriais nos mesmos IDs da rodada e atualiza a conferência."""
from contextlib import closing
import sqlite3
import sys

from nebli import explicacoes as exp
from nebli.decks import Anki, em_tela, escrita
from publicar import folder, read, ready_path, write

draft = folder / "refino.sqlite"
known = {cid for record in read(folder / "publicados.json") for cid in record["publicados"]}
changes = read(folder / "textos-refino.json")
refs = read(folder / "referencias-refino.json")
refs["1795239235479"] = [{"titulo": "Tubocurarina · Antagonismo na junção neuromuscular", "url": "https://pubmed.ncbi.nlm.nih.gov/1884116/"}]
refs["1795239235735"] = [{"titulo": "Murad · GMP cíclico e relaxamento do músculo liso", "url": "https://pubmed.ncbi.nlm.nih.gov/2409383/"}]
for cid in (1795239248659, 1795239248660):
    changes[str(cid)]["fontes"].append({"titulo": "Gee et al. · Ligação de gabapentina à subunidade α₂δ",
                                      "url": "https://pubmed.ncbi.nlm.nih.gov/8621444/"})

def prepare():
    chosen = set(map(int, changes.keys() | refs.keys())) & known
    done = []
    with closing(sqlite3.connect(exp.store_path().as_uri() + "?mode=ro", uri=True)) as live, \
            closing(sqlite3.connect(ready_path.as_uri() + "?mode=ro", uri=True)) as expected, \
            closing(exp.open_store(draft)) as out, out:
        for cid in sorted(chosen):
            row = live.execute("select * from explicacoes where card_id=?", (cid,)).fetchone()
            original = expected.execute("select * from explicacoes where card_id=?", (cid,)).fetchone()
            if row != original or not row or row[3] != "ok":
                continue
            former = exp.ler_fontes(live, cid, row[4])
            change = changes.get(str(cid), {})
            body = change.get("texto", row[4])
            if change.get("fontes"):
                sources = exp.fontes_validas(change["fontes"])
            else:
                sources = [(title, url) for title, url in former if url.rstrip("/") != "https://dailymed.nlm.nih.gov/dailymed"]
                for title, url in exp.fontes_validas(refs.get(str(cid))):
                    if all(old_url != url for _, old_url in sources):
                        sources.append((title, url))
            if not sources or exp.problema_estilo(body):
                continue
            out.execute("insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)",
                        (*row[:4], body, *row[5:]))
            exp.gravar_fontes(out, cid, body, sources)
            done.append(cid)
    write("refino-ids.json", done)
    print(len(done), "Tabs refinados e preparados", flush=True)
    return done

def publish(ids):
    ank = Anki()
    with escrita(ank, "Conferência dos Tabs de 21/11", sync=False):
        report = exp.publicar_base(ank, draft, ids, substituir=True)
        if (1795228408235 in report["publicados"]
                and not set(ank("cardsToNotes", cards=[1795228408235])) & em_tela(ank)):
            exp.anexar_imagem(ank, 1795228408235, "pt82-necrose-cavitacao.png",
                "Tomografias axiais antes e depois do tratamento. No painel após a terapia, o centro da massa no pulmão direito aparece como uma cavidade escura.")
    write("refinamentos.json", report)
    with closing(sqlite3.connect(draft.as_uri() + "?mode=ro", uri=True)) as source, \
            closing(exp.open_store(ready_path)) as target, target:
        for cid in report["publicados"]:
            row = source.execute("select * from explicacoes where card_id=?", (cid,)).fetchone()
            target.execute("insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)", row)
            exp.gravar_fontes(target, cid, row[4], exp.ler_fontes(source, cid, row[4]))
    print(len(report["publicados"]), "refinamentos publicados", report["pendentes"], flush=True)

ids = prepare()
if sys.argv[1:] == ["publicar"]:
    publish(ids)
