"""Inventaria mídias dos campos de imagem e máscara nos tipos IO da coleção."""
from collections import Counter, defaultdict
from hashlib import sha256
from html import unescape
import json
import os
from pathlib import Path
import re
import sqlite3
from urllib.parse import unquote

PASTA = Path(__file__).resolve().parent
PERFIL = Path.home() / 'Library/Application Support/Anki2/User 1'
MIDIA = PERFIL / 'collection.media'
PESQUISA = [PASTA.parent, Path.home() / 'NEBLI-privado']
SRC = re.compile(r'''<img\b[^>]*?\bsrc\s*=\s*(?:"([^"]+)"|'([^']+)'|([^\s>]+))''', re.I)
FIELDS = {
    'Imagem', 'MascaraP', 'MascaraR', 'Imagem Frente', 'Imagem Verso',
    'Image', 'Question Mask', 'Answer Mask', 'Original Mask',
    'ImagemPergunta', 'ImagemResposta', 'Question', 'Answer', 'Occlusion',
    'Front', 'Back',
}

def dump(name, data):
    (PASTA / name).write_text(json.dumps(data, indent=1, ensure_ascii=False) + '\n')

def audit():
    conn = sqlite3.connect((PERFIL/'collection.anki2').as_uri() + '?mode=ro', uri=True)
    conn.create_collation('unicase', lambda a,b: (a.casefold()>b.casefold())-(a.casefold()<b.casefold()))
    models = {}
    counts = Counter()
    missing = defaultdict(list)
    blanks = []
    for mid, name in conn.execute('select id,name from notetypes'):
        if re.search(r'occlusion|oclusão|^NEBLI Kenhub|^IO[- ]', name, re.I):
            models[mid] = (name, [f for (f,) in conn.execute('select name from fields where ntid=? order by ord',(mid,))])
    live_media = set(os.listdir(MIDIA))
    sql = 'select n.id,n.mid,n.flds,c.id,c.ord,d.name from notes n join cards c on c.nid=n.id join decks d on d.id=c.did where n.mid in (%s)' % ','.join('?' for _ in models)
    for nid, mid, raw, cid, ordinal, deck in conn.execute(sql, list(models)):
        model, names = models[mid]
        counts[model] += 1
        for name, value in zip(names, raw.split('\x1f')):
            if name not in FIELDS:
                continue
            srcs = [unescape(next(v for v in m.groups() if v is not None)) for m in SRC.finditer(value)]
            srcs = [unquote(v) if v not in live_media else v for v in srcs]
            if not srcs and name in ('Imagem','MascaraP','MascaraR','Imagem Frente','Imagem Verso','Image','Question Mask','Answer Mask','ImagemPergunta','ImagemResposta'):
                blanks.append([nid,cid,model,deck,name])
            for src in srcs:
                if src not in live_media and not src.startswith(('data:','http:','https:')):
                    missing[src].append([nid,cid,model,deck,name])
    return counts, missing, blanks

if __name__ == '__main__':
    counts, missing, blanks = audit()
    candidates = defaultdict(dict)
    for root in PESQUISA:
        for parent, _, files in os.walk(root):
            for name in set(files) & missing.keys():
                path = Path(parent, name)
                if path.is_file() and path.stat().st_size:
                    candidates[name].setdefault(sha256(path.read_bytes()).hexdigest(), []).append(str(path))
    dump('io-inventario.json', dict(modelos=counts, faltantes=missing, campos_sem_img=blanks, candidatos=candidates))
    print('cards',sum(counts.values()), 'arquivos ausentes',len(missing),'cards afetados',len({r[1] for ll in missing.values() for r in ll}), 'campos sem img',len(blanks))
    print('fonte única por hash',sum(len(v)==1 for v in candidates.values()), 'ambíguos',sum(len(v)>1 for v in candidates.values()))
    print('ausentes por modelo', Counter(r[2] for ll in missing.values() for r in ll))
    print('sem cópia local', [n for n in missing if n not in candidates][:150])
    print('brancos',Counter((r[2],r[4]) for r in blanks))
