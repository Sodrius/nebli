"""Verifica os cartões que já existiam antes da rodada pelo identificador."""
import sqlite3

from restaurar_io import A, PASTA, PERFIL, audit, dump, ler

recibo = ler('aplicacao-comentarios.json')
afetados = set(map(int,recibo['aplicados'])) | set(map(int,ler('io-plano.json')['notas']))
afetados |= {n for lista in recibo['associados'].values() for n in lista}

def read(path):
    with sqlite3.connect(path.as_uri()+'?mode=ro',uri=True) as conn:
        rows = conn.execute('select id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses,left,odue,odid,flags from cards')
        return {r[0]:r[1:] for r in rows if r[1] in afetados}

antes = read(PASTA/'backup-colecao-antes.anki2')
depois = read(PERFIL/'collection.anki2')
delta = {cid:{'antes':estado, 'depois':depois.get(cid)} for cid,estado in antes.items() if depois.get(cid)!=estado}
modelos, faltantes, campos_sem_mask = audit()
resultado = dict(cids_preexistentes=len(antes),alteracoes_em_cards=delta,cids_desaparecidos=sorted(set(antes)-set(depois)),
    novos_cids_em_notas_preexistentes=sorted(set(depois)-set(antes)),
    io_modelos=modelos,io_referencias_faltantes=faltantes,io_campos_intencionalmente_sem_mascara=campos_sem_mask)
dump('conferencia-preservacao.json',resultado)
print('Cards preexistentes',len(antes),'diferenças de estado',len(delta),'referências IO ausentes',len(faltantes))
