"""Triagem da produção conceitual antes de publicar."""
import hashlib
import json
import re
import sqlite3
from contextlib import closing

from nebli import explicacoes as exp
from rodar import PASTA, STAGE
from publicar import texto_para_tab

OPERACIONAL = re.compile(
    r'\b(incube|cultive|inocule|dilua|centrifugue|transfecte|eletropore|'
    r'otimize|pipete|ad(es|ic)ione|amp(l|li)fique|desenhe|sintetize)\b|'
    r'(?<!\d)\d[\d.,]*\s*(?:µL|μL|ng/µL|rpm|°C)\b|'
    r'(?i:cultura|cultivo|clonagem|vetor|ensaio).*?\b(?:protocolo|otimização|parâmetros)\b'
)
REVER = set()  # Aflatoxina conferida no nível de exposição alimentar e patologia.


def main():
    focus = set(json.loads((PASTA/'recortes.json').read_text())['sensivel'])
    version = exp.style_version(exp.STYLE.read_text())
    ok, pending = {}, {}
    with closing(sqlite3.connect(STAGE.as_uri()+'?mode=ro', uri=True)) as db:
        for cid, texto in db.execute("select card_id,texto from explicacoes where estilo=? and status='ok'",(version,)):
            if cid not in focus:
                continue
            text, _ = texto_para_tab(texto)
            hits = [line for line in text.splitlines() if OPERACIONAL.search(line)]
            if hits or cid in REVER:
                pending[cid] = hits
            else:
                ok[cid] = hashlib.sha256(texto.encode()).hexdigest()
    (PASTA/'conceituais-conferidos.json').write_text(json.dumps(ok))
    (PASTA/'conferencia-pendente.json').write_text(json.dumps(pending,ensure_ascii=False,indent=1))
    print(len(ok),'conceituais liberados e', len(pending),'pedem verificação específica')


if __name__ == '__main__':
    main()
