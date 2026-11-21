"""O que Davi mantém e o que ele suspende, por origem, cor e matéria (15/11: “considerar a taxa de cards que suspendo”).

Só leitura, direto no arquivo da coleção (não usa o AnkiConnect: não pesa no Anki de Davi).

    python3 -m nebli.suspensoes                 # retrato geral dos decks abertos
    python3 -m nebli.suspensoes "Microbiologia"  # só decks cujo nome contém o texto
    python3 -m nebli.suspensoes "Microbiologia" --lista 40   # mais a frente de 40 cards suspensos, para ler o padrão

Regras de leitura (as mesmas da projeção nas Estatísticas):
- suspensão de Davi = card suspenso sem `NEBLI::retirado::*` (retirada é do pipeline);
- deck ABERTO = Davi já respondeu ≥ 30% dos cards; abaixo disso o deck está suspenso por fase e não entra na conta;
- mantido = respondido e ativo; suspenso depois = respondido e suspenso; suspenso ao ver = suspenso sem nunca responder.
"""
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from html import unescape
from pathlib import Path

COLECAO = Path(os.environ.get('NEBLI_COLECAO', Path.home() / 'Library/Application Support/Anki2/User 1/collection.anki2'))
COR = {1: 'vermelha', 2: 'laranja', 3: 'verde', 4: 'azul', 5: 'rosa'}
ABERTO = 0.3


def estado(respondido, suspenso):
    return ('mantido' if not suspenso else 'suspenso depois') if respondido else ('suspenso ao ver' if suspenso else 'na fila')


def taxas(cards):
    """cards: dicts com deck, respondido, suspenso e as chaves de recorte. Devolve {(recorte, valor): Counter(estado)}
    contando só decks abertos."""
    por_deck = defaultdict(list)
    for c in cards:
        por_deck[c['deck']].append(c)
    out = defaultdict(Counter)
    for deck, cs in por_deck.items():
        if sum(c['respondido'] for c in cs) < ABERTO * len(cs):
            continue
        for c in cs:
            e = estado(c['respondido'], c['suspenso'])
            for recorte in ('origem', 'cor', 'materia'):
                out[(recorte, c[recorte])][e] += 1
            out[('total', '')][e] += 1
            out[('deck', deck)][e] += 1
    return out


def mantido(contagem):
    vistos = contagem['mantido'] + contagem['suspenso depois'] + contagem['suspenso ao ver']
    return contagem['mantido'] / vistos if vistos else None


def ler(filtro=''):
    db = sqlite3.connect(f'file:{COLECAO}?mode=ro', uri=True)
    db.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    decks = dict(db.execute('select id,name from decks'))
    respondidos = {r[0] for r in db.execute('select distinct cid from revlog where ease>0 and type in (0,1,2,3)')}
    cards = []
    for cid, queue, did, odid, flags, tags, flds in db.execute(
            'select c.id,c.queue,c.did,c.odid,c.flags,n.tags,n.flds from cards c join notes n on n.id=c.nid'):
        nome = decks.get(odid or did, '')
        if not nome.startswith('NEBLI') or 'NEBLI::retirado' in tags:
            continue
        partes = [re.sub(r'\s*\([\d|]+\)$', '', p) for p in nome.split('\x1f')]
        legivel = ' › '.join(partes)
        if filtro.lower() not in legivel.lower():
            continue
        origem = re.search(r'NEBLI::origem::([^:\s]+)', tags)
        uc = next((i for i, p in enumerate(partes) if re.match(r'UC\d+', p)), None)
        materia = ' '.join(partes[uc:uc + 3:2]) if uc is not None and len(partes) > uc + 2 else partes[1] if len(partes) > 1 else '?'
        cards.append(dict(id=cid, deck=legivel, respondido=cid in respondidos, suspenso=queue == -1,
                          origem=origem.group(1) if origem else '?', cor=COR.get(flags & 7, 'sem cor'), materia=materia,
                          frente=re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', flds.split('\x1f')[0])))[:150]))
    return cards


def main(argv):
    lista = int(argv[argv.index('--lista') + 1]) if '--lista' in argv else 0
    filtro = next((a for a in argv if not a.startswith('--') and not a.isdigit()), '')
    cards = ler(filtro)
    t = taxas(cards)
    print(f'{"recorte":<58}{"mantido":>8}{"susp. depois":>14}{"susp. ao ver":>14}{"% mantido":>11}{"fila":>6}')
    for (recorte, valor), c in sorted(t.items(), key=lambda kv: (('total', 'origem', 'cor', 'materia', 'deck').index(kv[0][0]), mantido(kv[1]) or 9)):
        m = mantido(c)
        if m is None or (recorte != 'total' and c['mantido'] + c['suspenso depois'] + c['suspenso ao ver'] < 30):
            continue
        print(f'{(recorte + ": " + valor)[-57:]:<58}{c["mantido"]:>8}{c["suspenso depois"]:>14}{c["suspenso ao ver"]:>14}{m:>10.0%}{c["na fila"]:>6}')
    if lista:
        abertos = {k[1] for k in t if k[0] == 'deck'}
        print(f'\nFrentes de cards suspensos por Davi (até {lista}):')
        for c in [c for c in cards if c['suspenso'] and c['deck'] in abertos][:lista]:
            print(f'- [{c["origem"]}, {c["cor"]}, {estado(c["respondido"], True)}] {c["frente"]}')


if __name__ == '__main__':
    main(sys.argv[1:])
