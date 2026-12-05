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
    1792350092885: ['carótida interna', 'vertebrobasilar'],
    1792351102383: ['junção da foice do cérebro com a tenda do cerebelo'],
    1792588686981: ['Dorsal ao aqueduto', 'Entre aqueduto e substância negra', 'Ventral à substância negra'],
    1793986753564: ['detached', 'carried by the blood to a distant site'],
    1794422083017: ['Ischemic necrosis', 'liquefies in the brain'],
    1794475417583: ['Continuous replacement', 'stimulus-driven reentry', 'Very limited reentry'],
    1794491889492: ['tissue hypoperfusion', 'lowers pH'],
    1795087764249: ['Fluorescent signal', 'Enzyme-generated colored deposit'],
    1795115396780: ['Salivary epithelium', 'chondromyxoid stroma', 'germ-cell differentiation'],
    1795115396787: ['Creates variants for selection', 'pro-growth and pro-survival signals'],
    1795115396795: ['exit from the vessel', 'growth in the new tissue'],
    1795115396796: ['VEGF from the tumor'],
    1795115396801: ['approaches that of the destination'],
    1795115396802: ['Screening', 'HPV vaccine'],
    1795667017094: ['inside the basement membrane'],
    1795724924879: ['glucose to lactate even with oxygen'],
    1795724925127: ['abundant nutrients', 'turn glucose into biomass'],
    1795724928176: ['for lipids'],
    1795724928430: ['is phosphorylated', 'cannot continue glycolysis'],
    1795724928927: ['run', 'muscle amino acids'],
    1795724933705: ['glucose-6-P oxidation', 'malate → pyruvate', 'glutamate → α-ketoglutarate'],
    1795724935529: ['Mutant IDH1/2', 'differentiation stalls'],
    1795724937729: ['detoxify radicals', 'change how they migrate', 'survive damage'],
    1795746079525: ['heart and brain perfused', 'organs fail', 'Restoring flow can no longer prevent death'],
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
