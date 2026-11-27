import json, re, sqlite3
from pathlib import Path
from nebli import rotulos
from nebli.decks import Anki
p = Path.home() / 'Library/Application Support/Anki2/User 1/collection.anki2'
db = sqlite3.connect(p.as_uri() + '?mode=ro', uri=True)
db.create_collation('unicase', lambda a,b: (a.casefold()>b.casefold())-(a.casefold()<b.casefold()))
terms = r'crispr|argonaute|\brisc\b|specificity|sensitivity|sensibilidade|especificidade|hemagglut|hemaglutin|immunofluorescen|imunofluorescen|\belisa\b|rt.pcr|gadol[ií]|microbubble|microbolha|intracavit|\bnhej\b|excision repair|mismatch repair|single.strand break|\bmgmt\b|receptor editing|edição do receptor|follicular dendritic|dendrítica folicular|memory [bt] cell|co.stimulation|chromatin|impress[ãaõo]|seminoma|melanoma|papilloma|\badenoma\b|\bsarcoma\b|pyrimidine dimer'
decks = r'60 Virologia|56 Contrastes|75 Biologia e crescimento|18 Recombinação|45 Ativação|49 Ativação|Fígado, pâncreas e vias|Superfícies do fígado|Mutação|DNA recombinante'
out = []
for nid, tags, fields, dn, queue, cid in db.execute('select n.id,n.tags,n.flds,d.name,c.queue,c.id from notes n join cards c on c.nid=n.id join decks d on d.id=c.did'):
    dn=rotulos.strip(dn.replace(chr(31),'::')) if hasattr(rotulos,'strip') else re.sub(r' \(\d+\|\d+\|\d+\)', '',dn.replace(chr(31),'::'))
    f=fields.split(chr(31))
    if re.search(decks,dn+' '+tags,re.I) or re.search(terms,' '.join(f[:2]),re.I):
        out.append(dict(nid=nid,tags=tags,front=f[0],extra=f[1] if len(f)>1 else '',deck=dn,queue=queue,cid=cid))
Path(__file__).with_name('candidatos.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
print(len(out))
for d in sorted({x['deck'] for x in out}):
 if d.startswith('NEBLI'): print(d)
