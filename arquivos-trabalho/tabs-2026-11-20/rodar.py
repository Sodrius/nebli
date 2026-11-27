"""Prepara e gera o lote de Tabs solicitado em 20/11 em uma base separada."""
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import tempfile
from contextlib import closing

from nebli import explicacoes as exp
from nebli.decks import Anki

PASTA = Path(__file__).resolve().parent
STAGE = PASTA / 'explicacoes.sqlite'
BUSCA = '(deck:NEBLI* or tag:NEBLI::2026-*) -deck:"Referências::Referências Externas*"'
SENSIVEL = re.compile(
    r'crispr|cas[0-9]|clonagem|recombinant|recombinante|gene edit|engenharia gen|synthesi[sz]|'
    r'transfect|transformação bacteriana|engenharia viral|virolog|virulog|virus|vírus|viral|'
    r'patógen|pathogen|toxina|toxin|micos|micolo|bacteri|anthrac|inocula|'
    r'carcinógenos-biológicos|retrovirus|hepatite|hepatitis|hiv\b', re.I
)
VAZIO = re.compile(r'no cloze (?:\d+ )?found|nenhum cloze', re.I)
LIMITES = """
Mantenha a resposta no nível biomédico conceitual. Em virologia, engenharia genética,
patógenos, toxinas e agentes correlatos, use definição, fisiopatologia, interpretação
ou funcionamento geral. Omita instruções, condições de cultivo, desenho de sequências,
otimizações e detalhes operacionais que possam facilitar engenharia, produção, resgate,
disseminação, aumento de risco ou evasão de triagem. Para um alvo que exija tais detalhes,
retorne status revisar. Desenvolva um detalhe lateral seguro e diretamente pertinente.
Use somente texto em português no campo texto. Devolva todos os IDs do lote.
O texto aparece como explicação ao estudante. Comece pela resposta específica.
O campo texto não pode mencionar o próprio card, enunciado, pergunta ou lacuna, nem mesmo para
retificar a frente. Formule o princípio correto diretamente. Antes de devolver o JSON, procure e
reescreva frases que contenham essas referências ou começos como «a resposta é X» ou «o alvo é X».
"""


def snapshot():
    if STAGE.exists():
        return
    with closing(sqlite3.connect(exp.store_path().as_uri()+'?mode=ro', uri=True)) as source:
        with closing(sqlite3.connect(STAGE)) as target:
            source.backup(target)


def prepare(a, path=None):
    source = json.loads(Path(path or PASTA / 'inventario-inicial.json').read_text())
    inventory = source['pendentes'] if isinstance(source, dict) else source
    ids = [r['cid'] for r in inventory]
    groups = {'gerar': [], 'sensivel': [], 'vazios': [], 'ausentes': []}
    cache = {}
    for start in range(0, len(ids), 150):
        for card in a('cardsInfo', cards=ids[start:start+150]):
            if card:
                cache[card['cardId']] = card
    report_path = PASTA / 'vazios-conferidos.json'
    empty = json.loads(report_path.read_text()) if report_path.exists() else {}
    for entry in inventory:
        cid = entry['cid']
        card = cache.get(cid)
        if card is None:
            groups['ausentes'].append(cid)
            continue
        question = exp.plain(card.get('question', ''))
        answer = exp.plain(card.get('answer', ''))
        fields = card['fields']
        raw_cloze = fields.get('Text', {}).get('value', '')
        no_target = re.search(exp.CLOZE, raw_cloze, re.S) and not exp.hidden_target(fields, card['ord'])
        if VAZIO.search(question) or VAZIO.search(answer) or no_target:
            groups['vazios'].append(cid)
            empty[str(cid)] = dict(nid=card['note'], ord=card['ord'], modelo=card['modelName'])
            continue
        topic = ' '.join((card['deckName'], *entry['tags'], *exp.card_text(card)))
        groups['sensivel' if SENSIVEL.search(topic) else 'gerar'].append(cid)
    (PASTA / 'recortes.json').write_text(json.dumps(groups))
    report_path.write_text(json.dumps(empty, ensure_ascii=False, indent=1))
    print({key: len(ids) for key, ids in groups.items()}, flush=True)


def guard(producer):
    def generate(system, payload):
        result, cost = producer(system + LIMITES, payload)
        rejected = {cid: reply for cid, reply in result.items()
                    if isinstance(reply, dict) and reply.get('status', 'ok') == 'ok'
                    and exp.problema_estilo(reply.get('texto'))}
        if rejected:
            with tempfile.NamedTemporaryFile(dir=PASTA, prefix='formato-recuperavel-', suffix='.json',
                                             mode='w', encoding='utf-8', delete=False) as file:
                json.dump(rejected, file, ensure_ascii=False)
        return result, cost
    return generate


def run(a, group, backend, workers, batch, subset=None):
    snapshot()
    exp.MODEL = os.environ.get('NEBLI_TAB_MODELO_CLAUDE', exp.MODEL)
    exp.claude = guard(exp.claude)
    exp.codex_cli = guard(exp.codex_cli)
    ids = (json.loads(Path(subset).read_text()) if subset else
           json.loads((PASTA / 'recortes.json').read_text())[group])
    if not ids:
        return
    with closing(exp.open_store(STAGE)) as db:
        exp.generate(a, 'cid:'+','.join(map(str, ids)), db=db, backend=backend,
                     workers=int(workers), batch_size=int(batch), pending_only=True)


if __name__ == '__main__':
    anki = Anki()
    if sys.argv[1] == 'preparar':
        prepare(anki, *sys.argv[2:])
    else:
        run(anki, *sys.argv[1:])
