"""Compara o vivo, grava as propostas aprovadas e conserva as marcações em aberto."""
from datetime import datetime
from pathlib import Path
from hashlib import sha256

from restaurar_io import A, MIDIA, PASTA, SRC, campos, dump, em_tela, escrita, ler, notas, source
from nebli.decks import SYNC_PENDENTE, now
from nebli.revisao_feedback import comandos_cumpridos, conferir

PROPOSTAS = {int(n):p for n,p in ler('propostas-comentarios.json').items()}
NOVOS = ler('novos-comentarios.json')
REVISOR = ler('revisor-mestre-parecer.json')
IO = ler('io-plano.json')['notas']
R = ler('RODADA.json')
ITENS = {i['nid']: i for i in R['itens']}
MARCA = datetime.now().strftime('%d, %m, %y.')
RESERVADOS = ('uc03-imunologia-72-regulacao-', 'uc07-anatomia-06-meninges-')
PARCIAIS_AUTORIZADOS = {1792659602979, 1794499369934, 1790972068062, 1792588686967, 1794323273817, 1794491888167, 1794491894709}

def reservado(n, it):
    return any(s in it.get('aula','') or any(s in t for t in n['tags']) for s in RESERVADOS)

def conferir_aulas():
    estado = (PASTA.parents[1]/'ESTADO-ATUAL.md').read_text()
    assert 'Codex: comentários e restauração' in estado, 'Reivindicação da rodada ausente'
    return estado

def decisoes():
    e = ler('revisor-mestre-entrada.json')
    assert REVISOR['hash_revisado'] == e['hash_revisado'], 'Parecer não cobre esta versão'
    assert REVISOR['estado'] in ('concluido','parcial')
    decisions = ler('decisoes-editoriais.json')
    for name, key in [('propostas-comentarios.json','propostas_sha256'),('novos-comentarios.json','novos_sha256')]:
        assert sha256((PASTA/name).read_bytes()).hexdigest()==decisions[key], name
    renders = ler('comentarios-render-metricas.json')
    conferidos = [r for r in renders if str(r['id']).rsplit('-',1)[0] not in decisions['bloqueados']]
    assert conferidos and not any(r['largura']>r['width']+1 or r['mascara'] is False
        or any(not im['carregada'] for im in r['imagens']) for r in conferidos), 'Render reprovado'
    return decisions

def recursos(propostas, novos):
    fields = [v for p in propostas for v in p['campos'].values()] + [n['Extra'] for n in novos]
    return {source(m) for value in fields for m in SRC.finditer(value)}

def aplicar():
    conferir_aulas()
    decisoes_lote = decisoes()
    bloqueados = set(map(str,decisoes_lote['bloqueados']))
    run = PASTA/'aplicacao-comentarios.json'
    recibo = ler(run.name) if run.exists() else dict(aplicados={}, pendentes={}, novos={}, associados={})
    base = notas(set(PROPOSTAS)|{n for p in PROPOSTAS.values() for n in p['cobertura']})
    dump('comentarios-notas-antes.json',list(base.values()))
    assets = recursos((p for n,p in PROPOSTAS.items() if str(n) not in bloqueados),[n for n in NOVOS if n['key'] not in bloqueados])
    for nome in assets:
        if not (MIDIA/nome).is_file() and not (PASTA/'img'/nome).is_file():
            raise ValueError(f'Mídia da proposta ausente: {nome}')
    propostos = [n for n in PROPOSTAS if str(n) not in bloqueados and str(n) not in recibo['aplicados']]
    preparados = [n for n in NOVOS if n['key'] not in bloqueados]

    with escrita(A, 'Comentários Anki de 19/11', sync=False):
        for nome in sorted(assets):
            caminho = PASTA/'img'/nome
            if not caminho.is_file():
                continue
            destino = MIDIA/nome
            if not destino.is_file():
                oficial = A('storeMediaFile', filename=nome, path=str(caminho), deleteExisting=False)
                if oficial != nome:
                    raise ValueError((nome,oficial))
            assert sha256(destino.read_bytes()).digest()==sha256(caminho.read_bytes()).digest(), nome
        deck_cache = {}
        for novo in preparados:
            key, parent = novo['key'], novo['parent']
            if key in recibo['novos']:
                continue
            if parent in em_tela(A) or reservado(base[parent],ITENS[parent]):
                continue
            tag = 'NEBLI::author::feedback-1911-'+key
            found = A('findNotes',query='tag:'+tag)
            if found:
                recibo['novos'][key] = found[0]
                continue
            if parent not in deck_cache:
                deck_cache[parent] = A('cardsInfo',cards=base[parent]['cards'])
            cards_pai = deck_cache[parent]
            tags = [t for t in base[parent]['tags'] if t.startswith('NEBLI::2026-')]
            tags += [tag,'NEBLI::origem::Autoral','NEBLI::escopo::aula','NEBLI::run::comentarios-20261119']
            nid = A('addNote',note={'deckName':cards_pai[0]['deckName'],'modelName':'NEBLI AnKing independente - v3',
                         'fields':{k:novo[k] for k in ('Text','Extra')},'tags':tags,'options':{'allowDuplicate':False}})
            n = A('notesInfo',notes=[nid])[0]
            assert all(campos(n)[k]==novo[k] for k in ('Text','Extra')), key
            if all(c['queue']==-1 for c in cards_pai):
                A('suspend',cards=n['cards'])
            recibo['novos'][key] = nid
            dump(run.name,recibo)
        for nid in propostos:
            p, it, original = PROPOSTAS[nid], ITENS[nid], base[nid]
            if p['estado']=='parcial' and nid not in PARCIAIS_AUTORIZADOS:
                recibo['pendentes'][str(nid)] = 'Só parte do pedido foi preparada e a edição não foi aplicada.'
                continue
            if nid in em_tela(A) or reservado(original,it):
                recibo['pendentes'][str(nid)] = 'Nota em tela ou aula reservada no ESTADO-ATUAL.'
                continue
            live = A('notesInfo',notes=[nid])[0]
            antes = p['antes'] | IO.get(str(nid),{}).get('depois',{})
            f = campos(live)
            if f!=antes or set(live['tags']) != set(original['tags']):
                recibo['pendentes'][str(nid)] = 'Campos ou tags mudaram após o snapshot; preservar edição.'
                continue
            if p['estado']=='depende_novos':
                filhos = [n for n in NOVOS if n['parent']==nid]
                if not filhos or any(n['key'] not in recibo['novos'] for n in filhos):
                    recibo['pendentes'][str(nid)] = 'Nota nova bloqueada no parecer ou ainda sem conferência.'
                    continue
            if p['estado']=='depende_associar':
                lesson = 'NEBLI::'+it['aula']
                alvo = [n for n in p['cobertura'] if lesson not in base[n]['tags']]
                if set(alvo)&em_tela(A):
                    recibo['pendentes'][str(nid)] = 'Nota que receberia associação está em tela.'
                    continue
                if alvo:
                    A('addTags',notes=alvo,tags=lesson)
                if not all(lesson in v['tags'] for v in notas(p['cobertura']).values()):
                    recibo['pendentes'][str(nid)] = 'Associação não confirmada.'
                    continue
                recibo['associados'][str(nid)] = alvo
            if p['campos']:
                A('updateNoteFields',note={'id':nid,'fields':p['campos']})
            read = campos(A('notesInfo',notes=[nid])[0])
            assert read == f | p['campos'], nid
            if p['reescrito']:
                erros = conferir({k:read[k] for k in ('Text','Extra') if k in read},p['revisao_feedback'])
                assert not erros, (nid,erros)
            tags = [t for t in live['tags'] if t.startswith('NEBLI::comando::')]
            nomes = {t.split('::')[-1] for t in tags}
            feitos = nomes & set(p['comandos'])
            assert not comandos_cumpridos(it['antes_campos'],read,feitos,p['comandos']), nid
            if nid in em_tela(A):
                recibo['pendentes'][str(nid)] = 'Nota entrou em tela durante a conferência. Marcação conservada.'
            else:
                if nomes==feitos and p['estado']!='parcial' and it['fala']:
                    tag = 'VISTO' if p['estado']=='visto' else 'CORRIGIDO'
                    campo = read['NEBLI_Comentario']+f'<br><br>{tag}, {MARCA}'
                    A('updateNoteFields',note={'id':nid,'fields':{'NEBLI_Comentario':campo}})
                remover = [t for t in tags if t.split('::')[-1] in feitos]
                if remover:
                    A('removeTags',notes=[nid],tags=' '.join(remover))
            final = A('notesInfo',notes=[nid])[0]
            recibo['aplicados'][str(nid)] = dict(comandos=sorted(feitos-set(t.split('::')[-1] for t in final['tags'] if t.startswith('NEBLI::comando::'))),
                depois=campos(final),tags=final['tags'],nota=final['noteId'],cards=final['cards'])
            dump(run.name,recibo)
    SYNC_PENDENTE.write_text(now(),encoding='utf-8')
    print(f'{len(recibo["aplicados"])} notas revisadas, {len(recibo["novos"])} novas, {sum(map(len,recibo["associados"].values()))} associações')

if __name__ == '__main__':
    aplicar()
