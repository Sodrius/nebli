"""Gera as explicações do recorte em uma cópia da base local de Tabs."""
import json
import os
from pathlib import Path
import sqlite3
import sys

from nebli import explicacoes as exp
from nebli.decks import Anki

pasta = Path(__file__).resolve().parent
live = exp.store_path()
stage = pasta / 'explicacoes.sqlite'
if not stage.exists():
    with sqlite3.connect(live.as_uri() + '?mode=ro', uri=True) as origem:
        with sqlite3.connect(stage) as destino:
            origem.backup(destino)

limites = """
Para temas biológicos, use contexto curricular conceitual: biologia básica, anatomia,
fisiologia, imunologia, patologia e interpretação de exames. Descreva engenharia genética
e diagnóstico de patógenos apenas em nível conceitual e não operacional. Nunca inclua
protocolos, condições experimentais, sequências, parâmetros, otimização, manuseio ou
cultivo de patógenos, nem detalhes que permitam modificar, produzir, resgatar ou disseminar
um agente, elevar seu risco ou contornar triagem de síntese. Use exemplos seguros e
previsões conceituais nesses temas. Se o alvo depender de detalhe operacional desse tipo,
retorne revisar com um motivo curto.
"""
def seguro(produtor):
    def explicar(system, payload):
        return produtor(system + limites, payload)
    return explicar

exp.claude = seguro(exp.claude)
exp.codex_cli = seguro(exp.codex_cli)
ids = json.loads(Path(sys.argv[1]).read_text())
with exp.open_store(stage) as db:
    exp.generate(Anki(), 'cid:'+','.join(map(str,ids)), db=db,
                 backend=sys.argv[2], workers=int(sys.argv[3]), batch_size=int(sys.argv[4]), pending_only=True)
