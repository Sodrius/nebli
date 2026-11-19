"""Inventário de irmãos, decks e sinais verificáveis da rodada de comentários."""
import json
from collections import Counter, defaultdict
import re
import sqlite3

from auditar_io import MIDIA, PERFIL, PASTA, SRC, dump
from restaurar_io import ler, source
from nebli.revisao_feedback import texto

RODADA = ler('RODADA.json')
ITENS = {i['nid']: i for i in RODADA['itens']}
PROPOSTAS = ler('lote-1/propostas-comentarios.json') | ler('propostas-comentarios.json')
REPARO = ler('io-plano.json')
nids_io = {int(k) for k in REPARO['notas']}
pasta = (PERFIL/'collection.anki2').as_uri()+'?mode=ro'
midia = set(p.name for p in MIDIA.iterdir())

def varrer():
    conn = sqlite3.connect(pasta, uri=True)
    conn.create_collation('unicase',lambda a,b:(a.casefold()>b.casefold())-(a.casefold()<b.casefold()))
    nomes_campos = defaultdict(list)
    for mid,name in conn.execute('select ntid,name from fields order by ntid,ord'):
        nomes_campos[mid].append(name)
    rows = conn.execute(
        'select c.id,c.nid,c.ord,c.queue,c.did,n.mid,n.flds,n.tags,d.name '
        'from cards c join notes n on n.id=c.nid join decks d on d.id=c.did order by c.id'
    ).fetchall()
    decks = {row[4] for row in rows if row[1] in ITENS}
    aulas = {i['aula'] for i in ITENS.values() if i['aula']}
    universo, cids_por_deck, cids_por_tag, cids_por_nid = {}, defaultdict(list), defaultdict(list), defaultdict(list)
    for cid,nid,ord_,queue,did,mid,raw,tags,name in rows:
        deck_tags = {tag[7:] for tag in tags.split() if tag.startswith('NEBLI::2026-')} & aulas
        if did not in decks and not deck_tags and nid not in ITENS:
            continue
        f = dict(zip(nomes_campos[mid],raw.split('\x1f')))
        campo = f.get('Text', f.get('Front',''))
        oculto = re.sub(r'{{c\d+::.*?}}','',campo, flags=re.S)
        imgs = {
            source(m) for k,v in f.items() if k in ('Text','Extra','Front','Back','Imagem','Imagem Frente','Imagem Verso',
                'Image','Question Mask','Answer Mask','MascaraP','MascaraR') for m in SRC.finditer(v)
        }
        sinais = []
        if campo and not re.search(r'<(?:b|strong|u|i)\b',oculto,re.I):
            sinais.append('sem destaque visível fora das lacunas')
        if faltantes := sorted(im for im in imgs if im not in midia and not im.startswith(('http:','https:','data:'))):
            sinais.append({'mídia sem nome exato':faltantes})
        if re.search(r'^\s*[-–]\s+',texto(f.get('Extra',''))):
            sinais.append('Extra começa com hífen')
        if nid in nids_io:
            sinais.append('referência IO reparada nesta rodada')
        if re.search(r'\{\{c'+str(ord_+1)+r'::',campo) is None and '{{c' in campo:
            sinais.append('índice de cloze sem ocorrência')
        universo[cid] = dict(nid=nid, deck=name.replace('\x1f','::'), suspenso=queue==-1,
             avaliacoes=1, sinais=sinais,
             decisao='reapurar candidato' if any(s!='referência IO reparada nesta rodada' for s in sinais) else 'sem ocorrência dos critérios mecânicos')
        cids_por_deck[did].append(cid)
        cids_por_nid[nid].append(cid)
        for tag in deck_tags:
            cids_por_tag[tag].append(cid)
    deck_origem = defaultdict(set)
    for row in rows:
        if row[1] in ITENS:
            deck_origem[row[1]].add(row[4])
    escopos = {}
    for nid,it in ITENS.items():
        cids = set(cids_por_nid[nid]) | set(cids_por_tag[it['aula']])
        for did in deck_origem[nid]:
            cids.update(cids_por_deck[did])
        escopos[nid] = sorted(cids)
    dump('varredura-similares.json', {'cards':universo, 'escopos':escopos,
        'criterio':'Campos, irmãos e imagens conferidos pelos sinais listados. Candidato de negrito ou embrião cloze exige julgamento humano.',
        'leituras':Counter(r['decisao'] for r in universo.values())})
    print('Verificados por CID',len(universo),'escopos por nota',len(escopos))

if __name__=='__main__':
    varrer()
