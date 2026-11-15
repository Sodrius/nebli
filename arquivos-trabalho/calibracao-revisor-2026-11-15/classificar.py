# -*- coding: utf-8 -*-
"""Classifica os comentários de Davi em padrões de defeito. Reproduzível: regex + corpus versionado."""
import json, re, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
ROOT = Path('/Users/davisousa/NEBLI')
CORRIGIDO = re.compile(r"corrigido\s*,?\s*\d{1,2}\s*[,/]\s*\d{1,2}\s*[,/]\s*\d{2,4}\s*\.?", re.I)
def norm(t):
    t = unicodedata.normalize('NFKD', (t or '').lower())
    t = ''.join(c for c in t if not unicodedata.combining(c))
    t = CORRIGIDO.sub(' ', t)
    return re.sub(r'\s+', ' ', t).strip()

PADROES = [
 ("imagem",              r"(^| )imagem($| )|imagens|figura|seta |oclusao|io |cloze de imagem|histology guide|atlas"),
 ("negrito-destaque",    r"negrito|sublinhad|italic|destaque"),
 ("organizador",         r"organizador|em topicos|ficar em pe|tabela|classificacao|lista (tem|assim)|comparar|vir(em)? juntos|agrupa"),
 ("lacuna-ruim",         r"cloze (zuado|ruim|num|em|mt|muito|com|poderia|deveria|de \d)|clozes? com (mt|muita|muitas|\d)|lacuna|cloze mais curto|palavras por cloze|mais atomico|excesso de clozes|mais clozes"),
 ("nao-ensina",          r"nao ensina|so decoro|so decorar|card (bobo|ruim|inutil|incoerente)|nao aprendo|sequer quer dizer|nao agrega|em que agrega|so para ficar bonito|storytelling|nao compreendi|nao situa"),
 ("verso-ruim",          r"comentario|cade o porque|falta.{0,12}porque|sem explicacao|falta comentario"),
 ("escrita",             r"escrita|mal escrit|frase|palavras mt abstratas|linguagem|ponto e virgula|estranh|pouco claro|incompreensivel|confus"),
 ("resposta-visivel",    r"resposta (ta na|na|tava)|acert\w* (pelo|por) (contexto|oposicao)|entrega a resposta|da a resposta|ja (ta|esta) (dito|escrito)|obvio"),
 ("duas-respostas",      r"outra resposta|varias respostas|duas respostas|x ou y|unicidade|uma palavra so|duas infos|um card so"),
 ("repeticao",           r"repetid|outro card igual|mt parecido|desnecessari|mesma coisa|ja (tem|existe|ha) (um )?card|cobra a mesma"),
 ("contexto-sigla",      r"contexto|lido do nada|do nada|sentido sozinho|sigla|nao sei o que e|significa|traducao|explicar o que e"),
 ("fora-da-aula",        r"aula errada|deck errado|nao veio da aula|excesso de clinica|step 2|nao era a aula|mais de |nao desse deck|lateral|away"),
 ("precisao",            r"errad|incorret|nao e bem|impressao de que|nao seria|na verdade|trofia e|confunde"),
 ("tamanho-card",        r"(card|comentario)\w* (mt|muito) (longo|grande)|mt grande o card|dividir|gigantesco|nem leio|mt info"),
 ("tecnico-ankidroid",   r"ankidroid|celular|cell|nao aparece"),
 ("idioma",              r"ingles|traduzid|portugues"),
]
ELOGIO = r"gostei|otimo|bom card|boa imagem|top!|ficou top|lindo|exemplar|perfeito|belo uso|melhorei muito|ficou bom|bom exemplo|agora .{0,12}(bom|top|otimo)"
EDICAO = r"melhorei|ajeitei|ajustei|deixei bom|corrigi |mudei|fiz isso|refiz|troquei|anota|aprende"

def carregar():
    L = [json.loads(l) for l in open(ROOT/'flashcards/projeto/comentarios-cards.jsonl')]
    vis, U = set(), []
    for x in L:
        c = norm(x['comentario'])
        if not c: continue
        k = (x['nid'], c[:90])
        if k in vis: continue
        vis.add(k); x['_norm'] = c; U.append(x)
    return U

def classificar(x):
    return [nome for nome, rx in PADROES if re.search(rx, x['_norm'])]

if __name__ == '__main__':
    U = carregar()
    cont, cards, ex = Counter(), defaultdict(set), defaultdict(list)
    elog = [x for x in U if re.search(ELOGIO, x['_norm'])]
    sem = []
    for x in U:
        ps = classificar(x)
        if re.search(ELOGIO, x['_norm']): continue
        if not ps: sem.append(x); continue
        for p in ps:
            cont[p] += 1; cards[p].add(x['nid'])
            if len(ex[p]) < 4 and x.get('card'): ex[p].append({'nid': x['nid'], 'comentario': x['comentario'][:150], 'card': x['card'][:160]})
    print(f"comentários únicos: {len(U)} | elogios: {len(elog)} | críticas classificadas: {len(U)-len(elog)-len(sem)} | sem padrão: {len(sem)}\n")
    print(f"{'padrão':20s} {'coment':>7s} {'cards':>6s}")
    for p, n in cont.most_common(): print(f"{p:20s} {n:7d} {len(cards[p]):6d}")
    json.dump({'contagem': dict(cont), 'cards_por_padrao': {k: sorted(v) for k, v in cards.items()},
               'exemplos': dict(ex), 'elogiados': sorted({x['nid'] for x in elog}),
               'sem_padrao': [x['comentario'][:120] for x in sem[:60]]},
              open(ROOT/'arquivos-trabalho/calibracao-revisor-2026-11-15/padroes.json','w'), ensure_ascii=False, indent=1)
