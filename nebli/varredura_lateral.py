"""Varredura lateral persistente dos erros apontados em comentários (Davi, 20/11).

Fala: "que ela sempre verifique cards próximos que podem ter o mesmo erro (verificação de uma ampla gama de cards. um
card pode passar até 3 vezes por uma verificação dessa, depois pode dá-lo como pronto. pode rodar para todos os cards
não prontos a cada vez que rodar a skill e quiser ver os erros laterais. caso sejam muitos, prioriza os mais próximos e
deixa organizado para as próximas sessões conseguirem ir passando por todos de uma vez)".

Regras (o registro é por NOTA: cobre todos os cards dela, e é onde os comentários vivem):
- Cada rodada de comentários escreve, em cada item do RODADA.json, `criterio_lateral` = {"texto": defeito observável,
  "dimensao": lacuna|negrito_sublinhado|verso|imagem|io|organizador|profundidade|...}. Itens da mesma família podem repetir.
- Os critérios se acumulam em VARREDURA-LATERAL.json. Uma verificação = conferir a nota contra TODOS os critérios ativos
  e decidir bom / defeito / incerto. A nota fica PRONTA na 3ª verificação e sai das varreduras seguintes.
- A fila é ordenada por proximidade com os cards comentados: mesma aula (deck folha) → mesma matéria → mesma prova →
  mesma UC → resto do NEBLI; dentro da faixa, quem tem menos verificações primeiro, em rodízio entre as aulas. A fila
  restante fica gravada para a próxima sessão continuar (`fila --continuar`).
- Trava da rodada: as LOTE_MINIMO (300) notas mais próximas foram verificadas; todo defeito virou correção (nid em
  similares.corrigidos de algum item) ou pendência com motivo. Mais que isso, se der: `--lote N`.

    python3 -m nebli.varredura_lateral fila <pasta> [--lote N]   # monta a fila desta rodada → <pasta>/varredura-fila.json
    python3 -m nebli.varredura_lateral fila --continuar [--lote N] [--pasta P]  # retoma a fila guardada (sem comentários novos)
    python3 -m nebli.varredura_lateral registrar <pasta>        # grava <pasta>/varredura-decisoes.json no registro
    python3 -m nebli.varredura_lateral status
"""
import json
import os
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
REGISTRO = Path(os.environ.get('NEBLI_VARREDURA', RAIZ / 'flashcards' / 'projeto' / 'VARREDURA-LATERAL.json'))
COLECAO = Path(os.environ.get('NEBLI_COLECAO', Path.home() / 'Library/Application Support/Anki2/User 1/collection.anki2'))
MAX_VERIFICACOES = 3
LOTE_MINIMO = 300  # notas por rodada; a mesma aula de um deck grande (UC07: ~460 IOs) não cabe numa sessão
DECISOES = ('bom', 'defeito', 'incerto')
FAIXAS = ('mesma aula', 'mesma matéria', 'mesma prova', 'mesma UC', 'resto do NEBLI')


def _agora():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def carregar():
    if REGISTRO.exists():
        return json.loads(REGISTRO.read_text(encoding='utf-8'))
    return {'regra': __doc__.split('\n\n')[1].strip(), 'criterios': [], 'notas': {}, 'fila': {}}


def salvar(reg):
    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    REGISTRO.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding='utf-8')


def pronto(reg, nid):
    return reg['notas'].get(str(nid), {}).get('passadas', 0) >= MAX_VERIFICACOES


# ---------------------------------------------------------------- proximidade

def _limpo(nome):
    return [re.sub(r'\s*\([0-9|]+\)$', '', p).strip() for p in nome.split('\x1f')]


def notas_nebli(colecao=COLECAO):
    """{nid: caminho do deck (lista de nomes)} — só leitura; nota com cards em vários decks fica no 1º deck."""
    db = sqlite3.connect(f'file:{colecao}?mode=ro', uri=True)
    try:
        decks = {i: _limpo(n) for i, n in db.execute('select id, name from decks')}
        out = {}
        for nid, did in db.execute('select nid, coalesce(nullif(odid, 0), did) from cards order by nid, ord'):
            path = decks.get(did)
            if path and path[0] == 'NEBLI' and nid not in out:
                out[nid] = path
        return out
    finally:
        db.close()


def _niveis(path):
    """Índices no caminho: aula (folha), matéria, prova, UC. Ex.: NEBLI::…::UC03::P3::Imunologia::49 Ativação."""
    uc = next((i for i, p in enumerate(path) if re.match(r'UC\d', p)), None)
    if uc is None:
        return {'aula': path, 'materia': path[:-1], 'prova': path[:-2], 'uc': path[:2]}
    return {'aula': path, 'materia': path[:uc + 3], 'prova': path[:uc + 2], 'uc': path[:uc + 1]}


def faixa(path, alvos):
    """0 = mesma aula de algum comentado … 4 = resto do NEBLI."""
    best = 4
    for alvo in alvos:
        n = _niveis(alvo)
        for k, nivel in enumerate(('aula', 'materia', 'prova', 'uc')):
            pref = n[nivel]
            if len(path) >= len(pref) and path[:len(pref)] == pref and len(pref) > 1:
                best = min(best, k)
                break
    return best


def ordenar(reg, caminhos, alvos, excluir=()):
    excl = {int(x) for x in excluir}
    fila = []
    for nid, path in caminhos.items():
        if nid in excl or pronto(reg, nid):
            continue
        fila.append((faixa(path, alvos), reg['notas'].get(str(nid), {}).get('passadas', 0), nid))
    fila.sort()
    # Dentro da mesma faixa e do mesmo número de verificações, rodízio entre decks: toda aula comentada recebe
    # cobertura no lote mínimo, em vez de o lote inteiro cair na primeira aula por ordem de nid.
    grupos = {}
    for f, p, nid in fila:
        grupos.setdefault((f, p), {}).setdefault(tuple(caminhos[nid]), []).append(nid)
    ordem = []
    for (f, p) in sorted(grupos):
        listas = list(grupos[(f, p)].values())
        for i in range(max(len(x) for x in listas)):
            ordem += [(f, p, x[i]) for x in listas if i < len(x)]
    return [{'nid': nid, 'faixa': f, 'passadas': p, 'deck': '::'.join(caminhos[nid][2:])} for f, p, nid in ordem]


# ---------------------------------------------------------------- comandos

def _rodada(pasta):
    return json.loads((Path(pasta) / 'RODADA.json').read_text(encoding='utf-8'))


def registrar_criterios(reg, pasta, rodada):
    nome = Path(pasta).name
    vistos = {c['texto'] for c in reg['criterios']}
    novos = []
    for it in rodada.get('itens', []):
        c = it.get('criterio_lateral') or {}
        texto = str(c.get('texto', '')).strip()
        if len(texto) < 30 or texto in vistos:
            continue
        vistos.add(texto)
        crit = {'id': f'{nome}-{len(novos) + 1:02d}', 'rodada': nome, 'texto': texto,
                'dimensao': c.get('dimensao', ''), 'origem_nids': [it['nid']]}
        novos.append(crit)
    reg['criterios'] += novos
    return novos


def montar_fila(pasta=None, lote=None, continuar=False, colecao=COLECAO):
    reg = carregar()
    caminhos = notas_nebli(colecao)
    if continuar:
        alvos = [caminhos[n] for n in reg.get('fila', {}).get('alvos', []) if n in caminhos]
        comentados = reg.get('fila', {}).get('alvos', [])
        novos = []
    else:
        rodada = _rodada(pasta)
        comentados = [int(i['nid']) for i in rodada.get('itens', [])]
        alvos = [caminhos[n] for n in comentados if n in caminhos]
        novos = registrar_criterios(reg, pasta, rodada)
    fila = ordenar(reg, caminhos, alvos, excluir=comentados)
    # obrigatório nesta rodada: as LOTE_MINIMO mais próximas (rodízio entre as aulas comentadas); o resto fica guardado
    obrig = [f['nid'] for f in fila[:LOTE_MINIMO]]
    n_lote = max(len(obrig), lote or 0)
    reg['fila'] = {'gerada_em': _agora(), 'rodada': Path(pasta).name if pasta else reg.get('fila', {}).get('rodada', ''),
                   'alvos': comentados, 'ordem': [f['nid'] for f in fila]}
    salvar(reg)
    saida = {'criterios': reg['criterios'], 'criterios_novos': [c['id'] for c in novos],
             'obrigatorios': obrig, 'lote': fila[:n_lote], 'restante': len(fila) - n_lote,
             'por_faixa': {FAIXAS[k]: sum(1 for f in fila if f['faixa'] == k) for k in range(5)},
             'prontas': sum(1 for n in reg['notas'].values() if n.get('passadas', 0) >= MAX_VERIFICACOES)}
    if pasta:
        (Path(pasta) / 'varredura-fila.json').write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding='utf-8')
    return saida


def registrar(pasta):
    """<pasta>/varredura-decisoes.json: {nid: {"decisao": bom|defeito|incerto, "evidencia": "...",
    "criterios": [ids que o defeito fere]}}. Cada nota conta UMA verificação por rodada."""
    pasta = Path(pasta)
    dec = json.loads((pasta / 'varredura-decisoes.json').read_text(encoding='utf-8'))
    reg = carregar()
    ids = {c['id'] for c in reg['criterios']}
    nome, erros, feitos = pasta.name, [], 0
    for nid, d in dec.items():
        decisao = d.get('decisao')
        if decisao not in DECISOES:
            erros.append(f'{nid}: decisão {decisao!r}')
            continue
        if decisao == 'defeito' and (not set(d.get('criterios') or []) & ids or len(str(d.get('evidencia', ''))) < 20):
            erros.append(f'{nid}: defeito sem critério registrado ou sem evidência')
            continue
        nota = reg['notas'].setdefault(str(nid), {'passadas': 0, 'historico': []})
        if any(h['rodada'] == nome for h in nota['historico']):
            nota['historico'] = [h for h in nota['historico'] if h['rodada'] != nome]
            nota['passadas'] -= 1
        nota['historico'].append({'rodada': nome, 'data': _agora()[:10], 'decisao': decisao,
                                  'criterios': d.get('criterios') or [], 'evidencia': str(d.get('evidencia', ''))[:300],
                                  'criterios_ativos': len(reg['criterios'])})
        nota['passadas'] += 1
        nota['pronto'] = nota['passadas'] >= MAX_VERIFICACOES
        feitos += 1
    fila = reg.get('fila', {})
    fila['ordem'] = [n for n in fila.get('ordem', []) if str(n) not in dec and not pronto(reg, n)]
    salvar(reg)
    resumo = {'rodada': nome, 'verificadas': feitos, 'erros': erros,
              'defeitos': [int(n) for n, d in dec.items() if d.get('decisao') == 'defeito'],
              'incertos': [int(n) for n, d in dec.items() if d.get('decisao') == 'incerto'],
              'prontas_agora': [int(n) for n in dec if reg['notas'].get(str(n), {}).get('pronto')],
              'fila_restante': len(fila['ordem'])}
    (pasta / 'varredura-registro.json').write_text(json.dumps(resumo, ensure_ascii=False, indent=1), encoding='utf-8')
    return resumo


def problemas(pasta, rodada):
    """Trava usada por nebli.rodada_comentarios.verificar (rodadas abertas com "varredura_lateral": 1)."""
    pasta = Path(pasta)
    itens = rodada.get('itens', [])
    if not itens:
        return []
    out = []
    sem = [i['nid'] for i in itens if len(str((i.get('criterio_lateral') or {}).get('texto', '')).strip()) < 30]
    if sem:
        out.append(f'itens sem criterio_lateral (≥ 30 caracteres): {sem[:6]}')
    try:
        fila = json.loads((pasta / 'varredura-fila.json').read_text(encoding='utf-8'))
        reg_r = json.loads((pasta / 'varredura-registro.json').read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return out + ['varredura não feita: rodar `nebli.varredura_lateral fila` e `registrar`']
    if reg_r.get('erros'):
        out.append(f"decisões inválidas: {reg_r['erros'][:4]}")
    reg = carregar()
    feitas = {int(n) for n, d in reg['notas'].items() if any(h['rodada'] == pasta.name for h in d['historico'])}
    falta = [n for n in fila.get('obrigatorios', []) if n not in feitas and not pronto(reg, n)]
    if falta:
        out.append(f'{len(falta)} nota(s) do lote obrigatório (as {LOTE_MINIMO} mais próximas) sem verificação: {falta[:6]}')
    corrigidos = {int(n) for i in itens for n in (i.get('similares') or {}).get('corrigidos', [])}
    pend = {int(n) for n in (rodada.get('varredura_pendentes') or {})}
    soltos = [n for n in reg_r.get('defeitos', []) if n not in corrigidos and n not in pend]
    if soltos:
        out.append(f'defeitos laterais sem correção nem pendência: {soltos[:6]}')
    return out


def status():
    reg = carregar()
    notas = reg['notas']
    por = {k: sum(1 for n in notas.values() if n.get('passadas') == k) for k in range(1, MAX_VERIFICACOES + 1)}
    print(f"critérios ativos: {len(reg['criterios'])}; notas verificadas: {len(notas)} "
          f"(1×: {por[1]}, 2×: {por[2]}, prontas: {por[MAX_VERIFICACOES]}); fila guardada: {len(reg.get('fila', {}).get('ordem', []))} "
          f"(rodada {reg.get('fila', {}).get('rodada', '-')})")


def main(argv=None):
    a = list(argv if argv is not None else sys.argv[1:])
    if not a or a[0] not in ('fila', 'registrar', 'status'):
        print(__doc__); return 2
    if a[0] == 'status':
        status(); return 0
    lote = int(a[a.index('--lote') + 1]) if '--lote' in a else None
    if a[0] == 'fila':
        cont = '--continuar' in a
        pasta = a[a.index('--pasta') + 1] if '--pasta' in a else (None if cont else a[1])
        s = montar_fila(pasta, lote=lote, continuar=cont)
        print(f"critérios: {len(s['criterios'])} ({len(s['criterios_novos'])} novos); obrigatórias (mesma aula): "
              f"{len(s['obrigatorios'])}; lote: {len(s['lote'])}; restante guardado: {s['restante']}; por faixa: {s['por_faixa']}; "
              f"prontas: {s['prontas']}")
        return 0
    r = registrar(a[1])
    print(json.dumps({k: (v if not isinstance(v, list) or len(v) < 8 else f'{len(v)} itens') for k, v in r.items()},
                     ensure_ascii=False))
    return 1 if r['erros'] else 0


if __name__ == '__main__':
    sys.exit(main())
