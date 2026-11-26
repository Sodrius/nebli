"""Rodada 25/11: aplica de uma vez as propostas dos grupos G1–G13, a tradução fora e a varredura lateral (BRIEF-GRUPOS.md) numa única janela de escrita.

    python3 aplicar.py --seco    # confere tudo, não escreve
    python3 aplicar.py           # escreve (Davi pediu aplicar e sincronizar, 25/11)

Preserva IDs, revisões, comentários (só acrescenta CORRIGIDO/VISTO), marcas e suspensões. Nota em tela ou com campo
mudado depois da proposta fica pendente. Recibo em aplicacao.json; backup dos campos em antes-aplicacao.json.
"""
import glob
import json
import re
import sys
from datetime import datetime
from hashlib import sha256
from pathlib import Path

P = Path(__file__).resolve().parent
sys.path.insert(0, str(P.parents[1]))
from nebli.decks import Anki, em_tela, escrita, SYNC_PENDENTE, now  # noqa: E402
from nebli.revisao_feedback import conferir, comandos_cumpridos, hash_campos  # noqa: E402

MIDIA = Path.home() / 'Library/Application Support/Anki2/User 1/collection.media'
SRC = re.compile(r'<img[^>]+src=["\']([^"\']+)', re.I)
MARCA = datetime.now().strftime('%d, %m, %y.')
TAB = 'pendente: Tabs pausados por Davi (F-20261119-CLAUDE-01, config/tabs-pausados.json)'


def ler(nome):
    return json.loads((P / nome).read_text(encoding='utf-8'))


def dump(nome, obj):
    (P / nome).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding='utf-8')


def juntar(padrao):
    out = []
    for f in sorted(glob.glob(str(P / padrao))):
        out += json.loads(Path(f).read_text(encoding='utf-8'))
    return out


def campos(n):
    return {k: v['value'] for k, v in n['fields'].items()}


GRUPO = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--grupo=')), '*')


def preparar():
    erros_sim, erros = [], []
    R = ler('RODADA.json')
    itens = {i['nid']: i for i in R['itens']}
    props = {int(p['nid']): p for p in juntar('propostas-*.json' if GRUPO == '*' else f'propostas-G{GRUPO}.json')}
    faltam = sorted(set(itens) - set(props)) if GRUPO == '*' else []
    sims, vistos_sim = [], {}
    for arq in sorted(glob.glob(str(P / ('similares-*.json' if GRUPO == '*' else f'similares-G{GRUPO}.json'))), key=lambda f: 'TR' in f):
        for s in json.loads(Path(arq).read_text(encoding='utf-8')):
            nid = int(s['nid'])
            if nid in props or not (s.get('campos') or s.get('suspender')):
                continue
            if nid in vistos_sim:  # a tradução fora (TR) cede ao grupo; dois grupos no mesmo nid = conflito
                if 'TR' not in arq:
                    erros_sim.append(f'{nid}: similar em {vistos_sim[nid]} e {Path(arq).name}')
                continue
            vistos_sim[nid] = Path(arq).name
            sims.append(s)
    novas = juntar('novas-*.json' if GRUPO == '*' else f'novas-G{GRUPO}.json')
    erros += erros_sim
    midia = set()
    for v in [x for p in props.values() for x in (p.get('campos') or {}).values()] + \
             [x for s in sims for x in (s.get('campos') or {}).values()] + [x for n in novas for x in n['fields'].values()]:
        midia |= set(SRC.findall(v))
    ausentes = [m for m in midia if not (MIDIA / m).is_file() and not (P / 'img' / m).is_file()]
    for nid, p in props.items():
        if p.get('estado') not in ('corrigido', 'visto', 'ja_atendido_conferido', 'pendente'):
            erros.append(f'{nid}: estado inválido {p.get("estado")}')
    return R, itens, props, sims, novas, sorted(midia), ausentes, faltam, erros


def irmaos_novos(A, nid, antigos, recibo):
    """Card gerado pela edição (c2 novo) vai para o deck do irmão e herda a suspensão se todos os antigos estão suspensos."""
    atual = A('notesInfo', notes=[nid])[0]['cards']
    novos = sorted(set(atual) - set(antigos))
    if not novos:
        return
    info = A('cardsInfo', cards=list(antigos))
    # Nome canônico: o nome vivo leva contagens “(n|n|n)” e changeDeck com ele cria ramo paralelo (memória 13/11).
    deck = re.sub(r' \(\d+\|\d+\|\d+\)', '', info[0]['deckName'])
    if not deck.startswith('NEBLI::'):  # irmão num filtrado: o card novo fica no deck de origem da nota
        recibo.setdefault('cards_novos', {})[str(nid)] = {'cards': novos, 'deck': 'origem (irmão em filtrado)'}
        return
    A('changeDeck', cards=novos, deck=deck)
    susp = all(c['queue'] == -1 for c in info)
    if susp:
        A('suspend', cards=novos)
    recibo.setdefault('cards_novos', {})[str(nid)] = {'cards': novos, 'deck': deck, 'suspensos': susp}


def main(seco):
    R, itens, props, sims, novas, midia, ausentes, faltam, erros = preparar()
    print(f'{len(props)} propostas, {len(sims)} similares, {len(novas)} notas novas, {len(midia)} mídias')
    if faltam:
        print('itens da rodada sem proposta:', faltam)
    if ausentes:
        print('mídia ausente:', ausentes)
    if erros:
        print('\n'.join(erros))
    if faltam or ausentes or erros:
        raise SystemExit('preflight reprovado')
    A = Anki()
    alvo = sorted(set(props) | {int(s['nid']) for s in sims})
    vivos = {n['noteId']: n for n in A('notesInfo', notes=alvo)}
    if GRUPO != '*':  # retrato dos novos itens no mesmo arquivo de antes
        antes = ler('antes-aplicacao.json')
        for k, v in vivos.items():
            antes.setdefault(str(k), {'campos': campos(v), 'tags': v['tags'], 'cards': v['cards']})
        dump('antes-aplicacao.json', antes)
    (P / 'antes-aplicacao.json').exists() or dump('antes-aplicacao.json', {str(k): {'campos': campos(v), 'tags': v['tags'], 'cards': v['cards']} for k, v in vivos.items()})
    if seco:
        mud = [n for n, p in props.items() if p.get('campos') and any(
            campos(vivos[n]).get(k) != itens[n]['antes_campos'].get(k) for k in p['campos'])]
        print('campos mudados desde a abertura (ficarão pendentes):', mud)
        return
    ORIG = ler('antes-aplicacao-original.json') if (P / 'antes-aplicacao-original.json').exists() else ler('antes-aplicacao.json')
    recibo = {'aplicados': {}, 'pendentes': {}, 'novos': {}, 'similares': {}, 'em': now()}
    with escrita(A, 'Comentários de 25/11', sync=False):
        for m in midia:
            src = P / 'img' / m
            if not src.is_file():
                continue
            if not (MIDIA / m).is_file():
                nome = A('storeMediaFile', filename=m, path=str(src), deleteExisting=False)
                assert nome == m, (m, nome)
            assert sha256((MIDIA / m).read_bytes()).digest() == sha256(src.read_bytes()).digest(), m
        tela = em_tela(A)
        for nv in novas:
            tag = 'NEBLI::author::feedback-2511-' + nv['key']
            achou = A('findNotes', query=f'"tag:{tag}"')
            if achou:
                recibo['novos'][nv['key']] = achou[0]
                continue
            nid = A('addNote', note={'deckName': nv['deck'], 'modelName': nv['modelName'], 'fields': nv['fields'],
                                     'tags': list(nv.get('tags', [])) + [tag, 'NEBLI::run::comentarios-20261125'],
                                     'options': {'allowDuplicate': True}})
            n = A('notesInfo', notes=[nid])[0]
            assert all(campos(n)[k] == v for k, v in nv['fields'].items()), nv['key']
            if nv.get('suspender'):
                A('suspend', cards=n['cards'])
            recibo['novos'][nv['key']] = nid
        for s in sims:
            nid = int(s['nid'])
            v = vivos[nid]
            if nid in tela:
                recibo['pendentes'][str(nid)] = 'similar em tela'
                continue
            vv = campos(v)
            if s.get('suspender'):  # duplicata/redundante apontada pelo grupo: suspensa e etiquetada, nunca apagada
                A('suspend', cards=v['cards'])
                A('addTags', notes=[nid], tags='NEBLI::retirado::comentario-20261125')
                recibo.setdefault('suspensas', {})[str(nid)] = s.get('motivo', '')
                if not s.get('campos'):
                    continue
            if all(vv.get(k) == x for k, x in s['campos'].items()):
                recibo['similares'][str(nid)] = {'antes': {k: ORIG[str(nid)]['campos'].get(k) for k in s['campos']},
                                                 'depois': s['campos'], 'motivo': s.get('motivo', '')}
                continue
            if any(vv.get(k) != ORIG[str(nid)]['campos'].get(k) for k in s['campos']):
                recibo['pendentes'][str(nid)] = 'similar mudou desde a proposta'
                continue
            A('updateNoteFields', note={'id': nid, 'fields': s['campos']})
            irmaos_novos(A, nid, v['cards'], recibo)
            rb = campos(A('notesInfo', notes=[nid])[0])
            assert all(rb[k] == x for k, x in s['campos'].items()), nid
            recibo['similares'][str(nid)] = {'antes': {k: ORIG[str(nid)]['campos'].get(k) for k in s['campos']}, 'depois': s['campos'],
                                             'motivo': s.get('motivo', '')}
        for nid, p in props.items():
            it, v = itens[nid], vivos[nid]
            if p['estado'] == 'pendente':
                recibo['pendentes'][str(nid)] = p.get('pendente_motivo', '')
                continue
            if nid in tela:
                recibo['pendentes'][str(nid)] = 'nota em tela'
                continue
            f = campos(v)
            novos = p.get('campos') or {}
            if any(f.get(k) != it['antes_campos'].get(k) for k in novos) and not all(f.get(k) == v for k, v in novos.items()):
                recibo['pendentes'][str(nid)] = 'campo mudou depois da abertura; edição preservada'
                continue
            if novos and not all(f.get(k) == v for k, v in novos.items()):
                A('updateNoteFields', note={'id': nid, 'fields': novos})
                irmaos_novos(A, nid, v['cards'], recibo)
            rb = campos(A('notesInfo', notes=[nid])[0])
            assert all(rb[k] == x for k, x in novos.items()), nid
            cmds = [c for t in it['tipos'] if t.startswith('comando:') for c in t[8:].split(',')]
            feitos = set(p.get('comandos') or []) & set(cmds)
            prob = comandos_cumpridos(it['antes_campos'], rb, sorted(feitos), p.get('comandos_evidencias') or {})
            if p.get('reescrito'):
                rf = dict(p.get('revisao_feedback') or {})
                rf['sha256'] = hash_campos({k: rb[k] for k in ('Text', 'Extra') if k in rb})
                p['revisao_feedback'] = rf
                prob += conferir({k: rb[k] for k in ('Text', 'Extra') if k in rb}, rf)
            if prob:
                recibo['pendentes'][str(nid)] = 'conferência: ' + '; '.join(prob)
                continue
            if 'comentario' in it['tipos'] and set(cmds) <= feitos:
                rotulo = 'VISTO' if p['estado'] == 'visto' else 'CORRIGIDO'
                A('updateNoteFields', note={'id': nid, 'fields': {'NEBLI_Comentario': rb['NEBLI_Comentario'] + f'<br><br>{rotulo}, {MARCA}'}})
            tags = [t for t in v['tags'] if t.startswith('NEBLI::comando::') and t.split('::')[-1] in feitos]
            if tags:
                A('removeTags', notes=[nid], tags=' '.join(tags))
            if p.get('bandeira') and 'bandeira-vermelha' in it['tipos']:
                for c in v['cards']:
                    A('setSpecificValueOfCard', card=c, keys=['flags'], newValues=[int(p['bandeira'])], warning_check=True)
            na = p.get('nota_antiga') or {}
            if na.get('suspender'):  # Davi pediu “troca esse IO”: suspensa e etiquetada, nunca apagada
                A('suspend', cards=v['cards'])
                A('addTags', notes=[nid], tags='NEBLI::retirado::comentario-20261125')
                recibo.setdefault('suspensas', {})[str(nid)] = na.get('motivo', '')
            final = A('notesInfo', notes=[nid])[0]
            recibo['aplicados'][str(nid)] = {'depois': campos(final), 'tags': final['tags'], 'comandos': sorted(feitos),
                                             'restante': sorted(set(cmds) - feitos)}
    dump('aplicacao.json' if GRUPO == '*' else f'aplicacao-G{GRUPO}.json', recibo)
    # RODADA.json com memória por item
    for nid, p in props.items():
        it = itens[nid]
        ap = recibo['aplicados'].get(str(nid))
        for k in ('familia', 'causa', 'prevencao', 'comandos_evidencias', 'criterio_lateral'):
            if p.get(k):
                it[k] = p[k]
        if p.get('similares'):  # junta, não sobrescreve: a varredura lateral já ligou nids corrigidos ao item
            s0 = it.setdefault('similares', {'busca': '', 'nids': [], 'corrigidos': []})
            s0['busca'] = (s0.get('busca') or '') + (' | ' if s0.get('busca') else '') + p['similares'].get('busca', '')
            for kk in ('nids', 'corrigidos'):
                s0[kk] = list(dict.fromkeys(list(s0.get(kk) or []) + list(p['similares'].get(kk) or [])))
        it['reescrito'] = bool(p.get('reescrito'))
        it['modelo'] = p.get('modelo') or {'tipo': '', 'nid': ''}
        if p.get('reescrito'):
            it['revisao_feedback'] = p['revisao_feedback']
            it['tab'] = TAB
        mem = dict(p.get('memoria') or {})
        if ap and p.get('bandeira_pendente'):
            it['corrigido'] = 'pendente: conteúdo corrigido; ' + p['bandeira_pendente']
            it['depois_campos'] = ap['depois']
            mem['estado'] = 'pendente'
            mem.setdefault('evidencia', {})['impedimento'] = p['bandeira_pendente']
        elif ap and ap.get('restante'):
            motivo = f"comando {','.join(ap['restante'])} segue aberto: " + (p.get('pendente_motivo') or 'sem figura adequada')
            it['corrigido'] = 'pendente: ' + motivo
            it['depois_campos'] = ap['depois']
            mem['estado'] = 'pendente'
            mem.setdefault('evidencia', {})['impedimento'] = motivo
        elif ap:
            it['corrigido'] = True
            it['depois_campos'] = ap['depois']
            mem['estado'] = {'visto': 'visto', 'ja_atendido_conferido': 'ja_atendido_conferido'}.get(p['estado'], 'aplicado_conferido')
        else:
            motivo = recibo['pendentes'].get(str(nid)) or p.get('pendente_motivo') or 'não aplicado'
            it['corrigido'] = 'pendente: ' + motivo
            mem['estado'] = 'pendente'
            mem.setdefault('evidencia', {})['impedimento'] = motivo
        mem.setdefault('validacao_davi', 'sem_validacao')
        it['memoria'] = mem
    dump('RODADA.json', R)
    SYNC_PENDENTE.write_text(now(), encoding='utf-8')
    print(f"{len(recibo['aplicados'])} aplicados, {len(recibo['pendentes'])} pendentes, "
          f"{len(recibo['novos'])} novas, {len(recibo['similares'])} similares")


if __name__ == '__main__':
    main('--seco' in sys.argv)
