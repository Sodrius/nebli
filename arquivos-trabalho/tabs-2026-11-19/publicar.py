"""Publica somente Tabs válidos para a versão viva do card."""
import json
from pathlib import Path
import re
import sqlite3

from nebli import explicacoes as exp
from nebli.decks import Anki, em_tela

pasta = Path(__file__).resolve().parent
stage = pasta / 'explicacoes.sqlite'
live = exp.store_path()
colecao = exp.anki_base() / 'User 1' / 'collection.anki2'
versao = exp.style_version(exp.STYLE.read_text())
target = {item['cid'] for item in json.loads((pasta/'alvos.json').read_text())}
review = pasta/'revisao-sensivel.json'
liberados = set(json.loads(review.read_text())) if review.exists() else set()
sensivel = set(json.loads((pasta/'sensivel.json').read_text()))
with sqlite3.connect(colecao.as_uri()+'?mode=ro', uri=True) as col:
    digests = {cid: (nid, exp.card_hash(fields.split('\x1f'), ord_)) for cid, nid, ord_, fields in col.execute(
        'select cards.id, cards.nid, cards.ord, notes.flds from cards join notes on notes.id=cards.nid') if cid in target}
with sqlite3.connect(stage.as_uri()+'?mode=ro', uri=True) as db:
    rows = {r[0]:r for r in db.execute('select * from explicacoes') if r[0] in target}
original_rows = rows.copy()
fontes = {}
link = re.compile(r'\[([^\]\n]+)\]\((https?://[^\s)]+)\)')
bloco_de_links = re.compile(r'[ \t]*' + link.pattern
                            + r'(?:[ \t]*[,;.]?[ \t]*(?:e[ \t]+)?' + link.pattern
                            + r')*[ \t]*\.?')


def sem_links(paragrafo):
    def limpar(match):
        prefixo = paragrafo[:match.start()].rstrip()
        return '.' if match[0].endswith('.') and prefixo and prefixo[-1] not in '.!?' else ''
    return bloco_de_links.sub(limpar, paragrafo).strip()


gerados = {cid for nome in ('novos.json', 'refazer.json', 'gerar-associados.json')
           for cid in json.loads((pasta/nome).read_text())}
for cid in gerados:
    row = rows.get(cid)
    if not row or not row[4] or row[8] < '2026-11-19 16:16':
        continue
    parags = row[4].split('\n\n')
    sources = [dict(titulo=title, url=url) for p in parags for title, url in link.findall(p)]
    if sources:
        fontes[cid] = sources
        rows[cid] = (*row[:4], '\n\n'.join(map(sem_links, parags)), *row[5:])
(pasta/'fontes-geradas.json').write_text(json.dumps(fontes, ensure_ascii=False, indent=1))
accepted, already, pending = [], [], {}
with sqlite3.connect(live, timeout=15) as db:
    active = em_tela(Anki())
    db.execute('begin immediate')
    current = {r[0]:r for r in db.execute('select * from explicacoes') if r[0] in target}
    for cid in sorted(target):
        row = rows.get(cid)
        if not row or (row[1],row[2]) != digests.get(cid):
            pending[cid] = 'sem_tab_para_versao_atual'
            continue
        _, nid, digest, status, texto, motivo, estilo, modelo, gerado = row
        if status != 'ok' or not (texto or '').strip() or (estilo == versao and exp.problema_estilo(texto)):
            pending[cid] = motivo or 'tab_invalido'
            continue
        if current.get(cid) == row:
            already.append(cid)
            continue
        if cid in sensivel and cid not in liberados:
            pending[cid] = 'triagem_de_conteudo_pendente'
            continue
        if nid in active:
            pending[cid] = 'nota_em_tela'
            continue
        other = current.get(cid)
        if other and other != original_rows[cid] and other[2] == digest and other[3]=='ok' and (other[4] or '').strip() and (
                other[6] != versao or not exp.problema_estilo(other[4])):
            already.append(cid)
            continue
        db.execute('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)', row)
        accepted.append(cid)
    expected = {cid: rows[cid] for cid in accepted}
    check = {r[0]:r for r in db.execute('select * from explicacoes') if r[0] in expected}
    if expected != check:
        raise RuntimeError('As linhas conferidas diferem dos Tabs a publicar.')
result = {'publicados': accepted, 'ja_validos': already, 'pendentes': pending}
(pasta/'publicacao.json').write_text(json.dumps(result, ensure_ascii=False, indent=1))
print(f'{len(accepted)} publicados, {len(already)} já válidos, {len(pending)} pendentes')
