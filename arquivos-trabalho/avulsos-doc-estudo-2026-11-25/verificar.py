import re, sys, collections
sys.path.insert(0, '/Users/davisousa/NEBLI/arquivos-trabalho/avulsos-doc-estudo-2026-11-25')
from plano import AUTORAIS

def limpo(s):
    s = re.sub(r'\{\{c\d+::(.*?)(::.*?)?\}\}', r'\1', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

mau = 0
for chave, destino, cor, frente, verso in AUTORAIS:
    n = len(limpo(frente).split()) + len(limpo(verso).split())
    idx = collections.Counter(re.findall(r'\{\{c(\d+)::', frente))
    lac = re.findall(r'\{\{c\d+::(.*?)(?:::.*?)?\}\}', frente)
    probs = []
    if n > 45: probs.append(f'{n} palavras')
    for i, q in idx.items():
        if q > 3: probs.append(f'c{i} com {q} lacunas')
    for l in lac:
        p = len(re.sub(r'<[^>]+>', '', l).split())
        if p > 3: probs.append(f'lacuna de {p} palavras: {l}')
    if re.search(r'(^|<br>)\s*-', verso): probs.append('hífen no início da linha do verso')
    if len(limpo(verso).split()) > 51: probs.append('verso longo')
    if '{{' in verso: probs.append('cloze no verso')
    if not re.search(r'<b>|<u>', frente): probs.append('sem negrito nem sublinhado')
    print(f"{'✗' if probs else '✓'} {chave:28} {destino:9} {n:3}p  {'; '.join(probs)}")
    mau += bool(probs)
print(f'\n{len(AUTORAIS)} autorais, {mau} com problema')
