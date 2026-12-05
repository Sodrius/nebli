import html
import json
import re
from pathlib import Path

from nebli.lint_cards import CLOZE, check_v21_destaques

p = Path(__file__).parent
inv = json.loads((p / 'inventario.json').read_text())
round_items = json.loads((p.parent / 'RODADA.json').read_text())['itens']
marked = {i['nid'] for i in round_items if 'comando:destaques' in i['tipos']}
pistas = {
    1784308065055: ('rin/o', 'nas/o'),
    1791023270891: ('Unlike skeletal muscle, smooth muscle',),
    1792329764218: ('raiz dorsal',),
    1792344606620: ('teto do quarto ventrículo', 'duas lâminas finas de substância branca'),
    1792350076210: ('A1', 'direito e esquerdo'),
    1792350080085: ('face superior do corpo caloso',),
    1792350084510: ('face lateral', 'núcleos da base'),
    1792350086885: ('carótida interna à cerebral posterior',),
    1792350092885: ('conecta sua circulação à vertebrobasilar',),
    1792350098885: ('artéria do labirinto',),
    1792351067555: ('seios transversos',),
    1792351101732: ('veia cerebral magna', 'seio sagital inferior'),
    1792351102084: ('veias cerebrais profundas', 'veia cerebral magna'),
    1792439182903: ('via sensitiva', 'faz relé'),
    1792588687092: ('carótida interna', 'termina'),
    1792697327853: ('glossofaríngeo (IX)', 'inerva o músculo'),
    1793199677332: ('intracellular virions', 'extracellular virions'),
    1793199677681: ('Degenerative changes of cultured cells',),
    1793199678680: ('hemagglutination inhibition', 'block viral bridging',),
    1793199678931: ('neutralizing antibody',),
    1793199687232: ('previously negative patient', 'specific antibody bands'),
    1793786654079: ('antibody against the glomerular and alveolar basement membrane',),
    1794245993191: ('cerebelo', 'tronco e da musculatura proximal'),
    1794421452247: ('núcleo lentiforme', 'núcleo caudado'),
    1794421452474: ('paralisia e perda sensitiva',),
    1794421452604: ('paralisia e perda sensitiva',),
    1794421452605: ('lateral', 'medial', 'Occipital'),
    1794491894709: ('macrophages that clear them', 'IL-10'),
    1794500222959: ('H+ leaves to the blood', 'sodium gradient'),
    1794790689014: ('órbita pelo canal óptico',),
    1794790689063: ('Sulco lateral', 'Fissura longitudinal', 'Conexão vertebrobasilar'),
    1794828454272: ('activates many postganglionic neurons', 'little neuronal divergence'),
    1794828458427: ('leaves the sphincter unopposed',),
    1794828458677: ('ptosis, miosis and anhidrosis',),
    1794844464646: ('LMP-1', 'mimics a permanently active'),
    1794958771922: ('vasos', 'apêndice vermiforme'),
    1795087764570: ('Amplify DNA', 'enzyme signal', 'red-cell bridging'),
    1795088284842: ('bridge red cells',),
    1795088285236: ('direct immunofluorescence', 'fluorescent label'),
    1795119151604: ('before the initiator', 'only expand cells that are already mutated'),
    1795223739795: ('cytokines',),
    1795688932882: ('manter a barreira intestinal',),
    1795688934258: ('atravessam o tronco simpático sem sinapse',),
    1795688937759: ('esôfago abdominal',),
    1795688941510: ('parassimpático', 'passa do vago'),
    1795688943883: ('Abaixo da linha de dor pélvica',),
    1795859800080: ('atravessam o plexo celíaco sem sinapse',),
    1795859801605: ('não faz parte do anel',),
}

def visible(s):
    return html.unescape(re.sub(r'<[^>]*>', '', s))

def bold_answers(s):
    def add(m):
        answer = m.group(2)
        if re.search(r'</?(?:b|strong)\b', answer, re.I):
            return m.group()
        start = m.start(2) - m.start()
        end = m.end(2) - m.start()
        return m.group()[:start] + '<b>' + answer + '</b>' + m.group()[end:]
    return CLOZE.sub(add, s)

proposals = {}
for note in inv['notes']:
    nid = note['noteId']
    before = note['fields'].get('Text', {}).get('value', '')
    if not CLOZE.search(before):
        continue
    after = before
    clues = []
    if nid in marked:
        # Existing media and per-sibling wrapper remain byte-for-byte.
        after = re.sub(r'</?(?:b|u|strong)>', '', after, flags=re.I)
        chunks = re.split(r'(\{\{c\d+::[^{}]*\}\}|<[^>]+>)', after)
        for clue in pistas.get(nid, ()):
            for at in range(0, len(chunks), 2):
                if clue in chunks[at]:
                    chunks[at] = chunks[at].replace(clue, '<u>' + clue + '</u>', 1)
                    clues.append(clue)
                    break
        if not clues:
            continue
        after = bold_answers(''.join(chunks))
    elif check_v21_destaques(before):
        if re.search(r'<(?:b|strong)\b[^>]*>[^<]*\{\{c\d', before, re.I):
            continue
        after = bold_answers(before)
    if after == before or check_v21_destaques(after):
        continue
    assert visible(after) == visible(before), nid
    proposals[str(nid)] = {
        'fields': {'Text': after},
        'evidencia': 'Destaque reposicionado na pista visível: ' + ' e '.join(clues) if clues else 'Negrito da resposta acrescentado; texto e destaque externo preservados.',
        'direto': nid in marked,
    }

(p / 'propostas.json').write_text(json.dumps(proposals, ensure_ascii=False, indent=2) + '\n')
print(sum(e['direto'] for e in proposals.values()), 'diretas;', len(proposals), 'propostas')
