import re,unicodedata,glob
from pathlib import Path
B=Path('/Users/davisousa/NEBLI/arquivos-trabalho')
def fold(s):
    s=unicodedata.normalize('NFKD',s.lower())
    s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+',' ',s)
PROVAS=[B/'uc07-resumos-2026-11-11/prova-17Z1uKYaYXFKsRF6nerZkj-nUFZ7XrzlO.txt',
        B/'uc07-resumos-2026-11-11/prova-1QjOBRN6k23VL13rYQP0Bi7dmcTFuE11Z.txt',
        B/'uc07-resumos-2026-11-11/prova-1giqN7l2X_J-nYxgUYddkmQ3i2g1udgCV-01.txt']+sorted(B.glob('uc07-resumos-2026-11-11/prova-1K28*-0*.txt'))
RESUMOS=[B/'uc07-fontes-veteranos-2026-10-19/apostila-guia-neuroanatomia-paginas.txt',
         B/'uc07-fontes-veteranos-2026-10-19/apostila-neuroanato-veteranos-ocr.txt',
         B/'deck-aula-uc07-an03-medula-tronco-nervos-cerebelo-2026-11-08/fontes/gaka-resumo-geral.txt',
         B/'deck-aula-uc07-an03-medula-tronco-nervos-cerebelo-2026-11-08/fontes/monitoria-medula.txt',
         B/'deck-aula-uc07-an03-medula-tronco-nervos-cerebelo-2026-11-08/fontes/monitoria2.txt']
def load(fs): return {f.name:f.read_text(errors='ignore') for f in fs}
P=load(PROVAS); R=load(RESUMOS)
PF=' '.join(fold(t) for t in P.values()); RF=' '.join(fold(t) for t in R.values())
