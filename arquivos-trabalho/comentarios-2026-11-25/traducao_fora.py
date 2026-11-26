"""Rodada 25/11: tira o bloco <b>Em português</b> dos cards que não são de anatomia nem de ensino de nomenclatura.

Davi (25/11): “TIRA TRADUÇÃO DE TODOS QUE NÃO ANATO E NOMENCLATURAS” (1794420140579); “tira as traduções dos cards
que não são de anatomia ou ensino de nomenclatura” (1794491894709); “tira a tradução de todos os cards que não são de
anatomia ou sobre nomenclatura” (1795223742940).

    python3 traducao_fora.py        # gera similares-TR.json (nada escreve no Anki)

Fora da remoção: anatomia (tag de aula com “anatomia”), nomenclatura (nomenclatura-G2.json), UC21 (reservada ao
Codex no ESTADO-ATUAL), Etimologia (não usa esse bloco) e os nids que algum grupo já propôs (a proposta do grupo vale).
"""
import glob
import json
import re
import sys
from pathlib import Path

P = Path(__file__).resolve().parent
sys.path.insert(0, str(P.parents[1]))
from nebli.decks import Anki  # noqa: E402

BLOCO = re.compile(r'(?:<br>\s*)*<b>Em português</b>(?::[^<]*|(?:<br>(?!<br>)[^<]+)+)(?:<br>\s*)*')
CRITERIO = ('Verso com bloco “Em português” (termo = tradução) num card que não é de anatomia nem de ensino de '
            'nomenclatura: Davi pediu tirar a tradução (25/11)')


def limpar(extra):
    novo = BLOCO.sub('<br><br>', extra, count=1)
    novo = re.sub(r'^(?:<br>\s*)+', '', novo)
    novo = re.sub(r'(?:<br>\s*){3,}', '<br><br>', novo)
    if novo and not novo.endswith('<br><br>') and not novo.rstrip().endswith('>'):
        novo += '<br><br>'
    return novo


def aula(tags):
    return next((t.split('::')[1] for t in tags if re.match(r'NEBLI::2026-', t)), '')


def main():
    A = Anki()
    nids = A('findNotes', query='"deck:NEBLI*" "Extra:*<b>Em português</b>*"')
    nomencl = {int(x['nid']) for x in json.loads((P / 'nomenclatura-G2.json').read_text())} \
        if (P / 'nomenclatura-G2.json').exists() else set()
    propostos = set()
    for f in glob.glob(str(P / 'propostas-G*.json')) + glob.glob(str(P / 'similares-G*.json')):
        propostos |= {int(x['nid']) for x in json.loads(Path(f).read_text())}
    saida, fora = [], {}
    for n in A('notesInfo', notes=nids):
        nid, tags = n['noteId'], n['tags']
        a = aula(tags)
        motivo = ('anatomia' if 'anatomia' in a or any('Kenhub' in t for t in tags) else
                  'nomenclatura' if nid in nomencl else
                  'UC21 reservada ao Codex' if 'uc21' in a else
                  'proposta de grupo' if nid in propostos else '')
        if motivo:
            fora[str(nid)] = motivo
            continue
        extra = n['fields']['Extra']['value']
        novo = limpar(extra)
        if novo == extra or 'Em português' in novo:
            fora[str(nid)] = 'bloco em formato não reconhecido'
            continue
        saida.append({'nid': nid, 'campos': {'Extra': novo}, 'motivo': 'tradução fora (' + a + ')',
                      'criterio': CRITERIO})
    (P / 'similares-TR.json').write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding='utf-8')
    (P / 'traducao-fora-excecoes.json').write_text(json.dumps(fora, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(saida), 'notas sem tradução;', len(fora), 'mantidas:',
          {m: list(fora.values()).count(m) for m in set(fora.values())})


if __name__ == '__main__':
    main()
