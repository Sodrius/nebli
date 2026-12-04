# -*- coding: utf-8 -*-
"""Gera plan/s1_sh.py e plan/s2_ak.py da 55: o item que o card faz lembrar sai do CONTEUDO do card
(tecnica -> item da sequencia diagnostica; morfologia -> item da leitura morfologica; antifungico -> item do antifungigrama;
agente -> item do proprio agente), e nao da consulta que o achou."""
import json, pathlib, sys, re, collections, urllib.request
sys.path.insert(0, '/Users/davisousa/NEBLI')
from nebli import gates_v21

C = pathlib.Path('/Users/davisousa/NEBLI/arquivos-trabalho/deck-aula-uc03-mi55-pratica-micologia-2026-11-30')
split = json.loads((C/'busca/entra-split.json').read_text())
lista = json.loads((C/'etapas/lista-congelada.json').read_text())
meta = gates_v21.meta_indice()
item = {i['id']: i for i in lista['itens']}
melhor = {}
for c in gates_v21.consultas(C):
    ch = c.get('chave')
    for t in c.get('top', []):
        nid = str(t.get('nid')); s = float(t.get('sim') or 0)
        if s > melhor.get(nid, (0, ''))[0]: melhor[nid] = (s, ch)

REGRAS = [  # (regex do conteudo, item que o card faz lembrar, bloco)
 (r"\b(India ink|nanquim|tinta da china)\b", "L48", "B1"),
 (r"\b(mucicarmine|mucicarmim|methenamine|Grocott|GMS|PAS|Giemsa|silver stain|prata metenamina)\b", "L49", "B1"),
 (r"\b(germ tube|tubo germinativo|tubo germinal)\b", "F2p14", "B1"),
 (r"\b(chlamydospore|clamidosporo\w*|clamidoconidio\w*|cornmeal|fuba)\b", "F2p14", "B1"),
 (r"\b(urease)\b", "F3p25", "B1"),
 (r"\b(assimilation|assimilacao|fermentation|fermentacao|auxanogram\w*|auxanograma|zymogram\w*|zimograma|Durham|catalase)\b", "L30", "B1"),
 (r"\b(slide culture|microcultivo|lactophenol|lactofenol)\b", "F2p4", "B1"),
 (r"\b(chromogenic|cromogenic\w*|CHROMagar|differential media|indicator media|meio diferencial)\b", "L28", "B1"),
 (r"\b(Sabouraud|Mycosel|cycloheximide|cicloheximida|culture medi\w+|agar|meio de cultura)\b", "L27", "B1"),
 (r"\b(KOH|potassium hydroxide|hidroxido de potassio|calcofluor|calcofluorado|scraping|raspage\w*|raspado|specimen|direct exam|exame direto|exame micologico)\b", "F2p7", "B1"),
 (r"\b(amphotericin|anfotericina|nystatin|nistatina|polyene|polienico\w*)\b", "F4p11", "B7"),
 (r"\b(azole|azol|azois|fluconazol\w*|itraconazol\w*|ketoconazol\w*|cetoconazol\w*|voriconazol\w*|posaconazol\w*|miconazol\w*|clotrimazol\w*)\b", "F4p11", "B7"),
 (r"\b(echinocandin\w*|equinocandin\w*|caspofungin\w*|micafungin\w*|anidulafungin\w*|glucan synthase|glicana sintase)\b", "F4p19", "B7"),
 (r"\b(flucytosine|flucitosina|5.FC|fluorouracil)\b", "F4p12", "B7"),
 (r"\b(griseofulvin\w*|griseofulvina|terbinafin\w*|allylamine|alilamina\w*)\b", "F4p11", "B7"),
 (r"\b(ergosterol)\b", "F4p17", "B7"),
 (r"\b(MIC|CIM|CFM|minimum inhibitory|concentracao inibitoria|susceptibility test\w*|antifungigrama|teste de susceptibilidade)\b", "F2p16", "B7"),
 (r"\b(dimorphi\w+|dimorfi\w+|mould and yeast|bolor e levedura|25 ?C|37 ?C)\b", "F21-1", "B2"),
 (r"\b(septate|septad\w+|coenocytic|cenocitic\w*|hypha|hyphae|hifa\w*|mycelium|micelio|conidiophore|conidioforo|conidio\w*|sporangi\w+|esporangi\w+|arthroconidi\w+|artroconidi\w+|blastoconidi\w+|spore|esporo\w*|filamentos\w+|pseudo-?hifa\w*)\b", "F2p2", "B2"),
 (r"\b(cell wall|parede celular|chitin|quitina|glucan|glicana|mannan|manana|ergosterol membrane|eukaryot\w+|eucariot\w+)\b", "F11-1", "B2"),
 (r"\b(Aspergill\w*)\b", "F3p1", "B3"),
 (r"\b(Penicilli\w*)\b", "F3p16", "B3"),
 (r"\b(Rhizopus|Mucor\w*|zygomyc\w*)\b", "F3p18", "B3"),
 (r"\b(Cryptococc\w*|criptococ\w*)\b", "F3p5", "B4"),
 (r"\b(Candid\w*|candidias\w*)\b", "F3p2", "B4"),
 (r"\b(Malassezia|pityriasis|pitiriase|lipofilic\w*|lipodepend\w*)\b", "F3p17", "B5"),
 (r"\b(Microsporum)\b", "F3p12", "B5"),
 (r"\b(Trichophyton)\b", "F3p21", "B5"),
 (r"\b(Epidermophyton|dermatophyt\w*|dermatofit\w*|dermatofito\w*|tinea|tinha|queratin\w*)\b", "F2p6", "B5"),
 (r"\b(Sporothrix|sporotrich\w*)\b", "F3p19", "B6"),
 (r"\b(Histoplasma\w*)\b", "F3p9", "B6"),
 (r"\b(Paracoccidioid\w*)\b", "F3p15", "B6"),
 (r"\b(Coccidioid\w*|spherule)\b", "J694", "B6"),
 (r"\b(bowling.?pin|garrafa de boliche)\b", "F3p10", "B5"),
 (r"\b(Blastomyc\w*)\b", "J694", "B6"),
 (r"\b(Pneumocystis)\b", "J708", "B3"),
]
REGRAS = [(re.compile(p, re.I), i, b) for p, i, b in REGRAS]

def _anki(a, **p):
    return json.load(urllib.request.urlopen('http://127.0.0.1:8765', json.dumps({'action': a, 'version': 6, 'params': p}).encode(), timeout=60))['result']


LARGURA = re.compile(r'<img\b', re.I)
LARGURA_FIXA = re.compile(r'\s(?:width|height)=["\']?\d+["\']?', re.I)


def _largura(h):
    """F-20261128-CLAUDE-01: figura copiada entra com largura fixa."""
    return LARGURA.sub('<img style="width:100%;max-width:850px;height:auto"', LARGURA_FIXA.sub('', h or ''))


BLOCO = re.compile(r'<p\b.*?</p>|<img\b[^>]*>', re.I | re.S)


def osler_basic(campos):
    """Osler Basic (Front/Back) nao tem campo Text: a pergunta vira a frente e a resposta em negrito vira o unico cloze c1;
    o resto do verso (o comentario em italico e a figura) vai para o Extra. Nada e reescrito, so remontado."""
    frente, verso = campos['Front'], campos['Back']
    partes = BLOCO.findall(verso) or [verso]
    resposta = re.sub(r'^<p\b[^>]*>|</p>$', '', partes[0].strip(), flags=re.I)
    return _largura(frente) + '<br><br>{{c1::' + resposta + '}}', _largura(''.join(partes[1:]))


def limpa(t): return re.sub(r'<[^>]+>|\s+', ' ', t or '').strip()

def texto(nid):
    m = meta.get(nid) or {}
    return f"{m.get('frente','')} {m.get('extra','')}"

def alvo_de(nid):
    return re.sub(r'\{\{c\d+::(.*?)(::[^}]*)?\}\}', r'\1', limpa((meta.get(nid) or {}).get('frente')))[:90]

def sem_foto(it, nid):
    """Item T6 e leitura de FOTO da aula: card de acervo sem figura nao serve a ele. Troca pelo primeiro item
    do mesmo bloco que nao seja T6 (o conceito do mesmo agente), mantendo o bloco."""
    i2 = item.get(it)
    if i2 is None or i2.get('tipo') != 'T6' or '<img' in texto(nid):
        return it
    for cand in lista['itens']:
        if cand['bloco'] == i2['bloco'] and cand.get('tipo') not in ('T6', ''):
            return cand['id']
    return it


def destino(nid):
    t = texto(nid)
    for rx, it, b in REGRAS:
        if rx.search(t):
            return sem_foto(it, nid), b
    s, ch = melhor.get(nid, (0.0, ''))
    it = item.get(ch)
    return (sem_foto(ch, nid), it.get('bloco') or 'B2') if it is not None else ('F2p1', 'B2')

cor = {'B1': 'A-aula', 'B2': 'A-aula', 'B3': 'A-aula', 'B4': 'A-aula', 'B5': 'A-aula', 'B6': 'A-aula', 'B7': 'A-aula', 'B8': 'R-detalhe'}
sh, ak = [], []
for nid in split['com_copia']:
    it, b = destino(nid); s, ch = melhor.get(nid, (0.0, ''))
    lam = 0
    i2 = item.get(it)
    if i2 is not None and i2['fonte'] == 'lamina':
        try: lam = int(i2['ref'])
        except (TypeError, ValueError): lam = 0
    mot = f"serve ao item {it} ({(i2 or {}).get('saber','')[:80]}); achado pela consulta de {ch} com similaridade {s:.2f}"
    ch2 = sem_foto(ch, nid) if ch in item else ch  # o item da consulta tambem nao pode ser item de foto num card sem figura
    itens = [it] + ([ch2] if ch2 and ch2 != it and ch2 in item else [])
    sh.append((int(nid), 'azul', 'A-' + b, alvo_de(nid), lam, mot, itens))
for nid in split['sem_copia']:
    it, b = destino(nid); s, ch = melhor.get(nid, (0.0, '')); i2 = item.get(it)
    lam = 0
    if i2 is not None and i2['fonte'] == 'lamina':
        try: lam = int(i2['ref'])
        except (TypeError, ValueError): lam = 0
    mot = f"serve ao item {it} ({(i2 or {}).get('saber','')[:80]}); achado pela consulta de {ch} com similaridade {s:.2f}"
    ch2 = sem_foto(ch, nid) if ch in item else ch  # o item da consulta tambem nao pode ser item de foto num card sem figura
    itens = [it] + ([ch2] if ch2 and ch2 != it and ch2 in item else [])
    acervo = (meta.get(nid) or {}).get('acervo') or 'AnKing'
    origem = '' if acervo == 'AnKing' else ('MCAT' if acervo == 'AnKing-MCAT' else 'Osler')
    ak.append((f"ak-{nid}", int(nid), cor.get(b, 'A-aula'), 'A-' + b, alvo_de(nid), lam, mot, itens, origem))

def escreve(nome, doc, var, linhas):
    out = ["# -*- coding: utf-8 -*-", f'"""{doc}"""', f"{var} = ["] + [f" {t!r}," for t in linhas] + ["]"]
    (C/'plan'/nome).write_text('\n'.join(out) + '\n')

escreve('s1_sh.py', 'Copias NEBLI vivas puxadas para a 55; o item vem do conteudo do card (ver plan/gerar_sh_ak.py).', 'S', sh)
escreve('s2_ak.py', 'Copias novas do AnKing para a 55; o item vem do conteudo do card.', 'K', ak)
print('sh', len(sh), 'ak', len(ak))
print(collections.Counter(x[2] for x in sh), collections.Counter(x[3] for x in ak))

# Osler Basic entra com Text/Extra remontados (ver osler_basic); montar_spec passa isso para ak(text=..., extra=...)
_nids = [int(n) for n in split['sem_copia']]
_infos = {i['noteId']: {k: v['value'] for k, v in i['fields'].items()} for i in _anki('notesInfo', notes=_nids) if i}
OSLER = {}
for _n in _nids:
    _c = _infos.get(_n) or {}
    if 'Front' in _c and 'Text' not in _c:
        _t, _e = osler_basic(_c)
        OSLER['ak-%d' % _n] = {'text': _t, 'extra': _e}
_cab = '# -*- coding: utf-8 -*-\nQQText/Extra remontados das notas Osler Basic (ver plan/gerar_sh_ak.py).QQ\nO = '
(C / 'plan' / 's2_osler.py').write_text(_cab.replace('QQ', chr(34) * 3) + repr(OSLER) + '\n')
print('osler basic', len(OSLER))
