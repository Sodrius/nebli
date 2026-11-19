"""Restaura as máscaras comprovadas e corrige referências para a grafia real."""
from hashlib import sha256
from html import escape, unescape
import json
from pathlib import Path
import sqlite3
import sys
from urllib.parse import unquote

from PIL import Image
from auditar_io import MIDIA, PASTA, PERFIL, SRC, audit, dump

sys.path.insert(0, str(PASTA.parents[1]))
from nebli.decks import Anki, em_tela, escrita
from nebli.preflight import chunks

A = Anki()

def ler(nome):
    return json.loads((PASTA / nome).read_text())

def campos(nota):
    return {k: v['value'] for k, v in nota['fields'].items()}

def notas(ids):
    return {n['noteId']: n for bloco in chunks(list(ids), 150) for n in A('notesInfo', notes=bloco)}

def source(match):
    return unquote(unescape(next(v for v in match.groups() if v is not None)))

def trocar(value, names):
    def sub(match):
        i = next(i for i, v in enumerate(match.groups(), 1) if v is not None)
        name = source(match)
        if name not in names or names[name] == name:
            return match[0]
        start, end = (pos - match.start() for pos in match.span(i))
        return match[0][:start] + escape(names[name], quote=True) + match[0][end:]
    return SRC.sub(sub, value)

def preparar():
    antes = ler('io-inventario.json')
    ativos = {p.name.casefold(): p.name for p in MIDIA.iterdir()}
    lixeira = {p.name.casefold(): p for p in (PERFIL / 'media.trash').iterdir()}
    nomes, restaurar, por_nota = {}, {}, {}
    for nome, refs in antes['faltantes'].items():
        if nome.casefold() in ativos:
            destino = ativos[nome.casefold()]
            if destino == nome:
                continue
        else:
            caminho = lixeira[nome.casefold()]
            digest = sha256(caminho.read_bytes()).hexdigest()
            assert digest in antes['candidatos'][nome], (nome, digest)
            with Image.open(caminho) as img:
                assert img.getbbox(), nome
                img.load()
            destino = nome.lower()
            restaurar[nome] = {'nome': destino, 'fonte': str(caminho), 'sha256': digest, 'nids': sorted({r[0] for r in refs})}
        nomes[nome] = destino
        for nid, _, _, _, campo in refs:
            por_nota.setdefault(nid, set()).add(campo)
    snapshot = notas(por_nota)
    plano = {}
    for nid, fs in por_nota.items():
        orig = campos(snapshot[nid])
        alterados = {k: trocar(orig[k], nomes) for k in fs}
        if orig != orig | alterados:
            plano[nid] = {'antes': orig, 'depois': {k:v for k,v in alterados.items() if orig[k] != v}}
    dump('io-notas-antes.json', list(snapshot.values()))
    dump('io-plano.json', dict(restaurar=restaurar, notas=plano, nomes=nomes))
    print(len(restaurar), 'arquivos ausentes', len(plano), 'notas com referências para ajustar')

def rodar_multi(pedidos):
    resp = A('multi', actions=[{'action': act, 'version': 6, 'params': args} for act, args in pedidos])
    assert len(resp) == len(pedidos), (len(resp), len(pedidos))
    results = []
    for (act, args), result in zip(pedidos, resp):
        if isinstance(result, dict) and 'error' in result:
            if result['error']:
                print('Falhou', act, args.get('filename') or args.get('note', {}).get('id'), result['error'])
            results.append(result.get('result'))
        else:
            results.append(result)
    return results

def aplicar():
    plano = ler('io-plano.json')
    backup = PASTA / 'backup-colecao-antes.anki2'
    if not backup.exists():
        with sqlite3.connect((PERFIL / 'collection.anki2').as_uri() + '?mode=ro', uri=True) as src, sqlite3.connect(backup) as dst:
            src.backup(dst)
    reparos = plano['restaurar']
    for x in reparos.values():
        assert sha256(Path(x['fonte']).read_bytes()).hexdigest() == x['sha256']
    updates = {int(k): v for k, v in plano['notas'].items()}
    aplicados, pendentes, midias = [], {}, {}
    with escrita(A, 'IOs e comentários de 19/11 — mídia', sync=False):
        for grupo in chunks(list(reparos.items()), 32):
            tela = em_tela(A)
            pedidos, selecionados = [], []
            for nome, item in grupo:
                if tela.intersection(item['nids']):
                    continue
                destino = MIDIA / item['nome']
                if destino.is_file():
                    assert sha256(destino.read_bytes()).hexdigest() == item['sha256'], nome
                    midias[nome] = item['nome']
                    continue
                pedidos.append(('storeMediaFile', dict(filename=item['nome'], path=item['fonte'], deleteExisting=False)))
                selecionados.append((nome, item))
            for (nome, item), real in zip(selecionados, rodar_multi(pedidos) if pedidos else []):
                if real and sha256((MIDIA / real).read_bytes()).hexdigest() == item['sha256']:
                    midias[nome] = real
            dump('io-midias-aplicadas.json', midias)
        for grupo in chunks(list(updates), 120):
            atual = notas(grupo)
            tela = em_tela(A)
            pedidos, selecionados = [], []
            for nid in grupo:
                alteracao = updates[nid]
                if nid not in atual:
                    pendentes[nid] = 'nota não retornada pelo Anki'
                    continue
                live = campos(atual[nid])
                novos = alteracao['depois']
                if all(live[k] == v for k,v in novos.items()):
                    aplicados.append(nid)
                    continue
                if nid in tela:
                    pendentes[nid] = 'nota em tela'
                    continue
                if any(live[k] != alteracao['antes'][k] for k in novos):
                    pendentes[nid] = 'referência editada depois da abertura'
                    continue
                if any(not (MIDIA / source(m)).is_file() for v in novos.values() for m in SRC.finditer(v)):
                    pendentes[nid] = 'mídia ainda indisponível'
                    continue
                pedidos.append(('updateNoteFields', {'note': {'id': nid, 'fields': novos}}))
                selecionados.append(nid)
            if pedidos:
                rodar_multi(pedidos)
            verif = notas(selecionados)
            for nid in selecionados:
                if nid in verif and all(campos(verif[nid])[k] == v for k, v in updates[nid]['depois'].items()):
                    aplicados.append(nid)
                else:
                    pendentes[nid] = 'conferência do campo falhou'
            dump('io-aplicacao.json', dict(aplicados=aplicados, pendentes=pendentes))
    counts, faltantes, blanks = audit()
    dump('io-depois.json', dict(modelos=counts, faltantes=faltantes, campos_sem_img=blanks))
    print('notas conferidas',len(aplicados),'pendentes',len(pendentes),'mídias restauradas',len(midias),'referências ausentes',len(faltantes))

if __name__ == '__main__':
    {'preparar': preparar, 'aplicar': aplicar}[sys.argv[1]]()
