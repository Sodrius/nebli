"""G2 da rodada 20/11b: monta propostas-G2.json e similares-G2.json e confere com revisao_feedback (sem escrever no Anki)."""
import json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P.parents[1]))
from nebli.revisao_feedback import conferir, hash_campos, texto, comandos_cumpridos

R = json.loads((P / 'RODADA.json').read_text())
IT = {i['nid']: i for i in R['itens']}
ST = 'display:block;width:100%;max-width:850px;height:auto;margin:12px auto'
def IMG(f): return f'<img src="{f}" style="{ST}">'
TD = 'font-size:18px!important;line-height:1.3;padding:4px 6px;border-bottom:1px solid #999;text-align:left'
TH = 'font-size:18px!important;line-height:1.3;padding:4px 6px;border-bottom:2px solid #666;text-align:left'
def tabela(grupos):
    h = f'<table style="margin:auto;width:100%;border-collapse:collapse;font-size:18px;line-height:1.35"><thead><tr><th style="{TH}">Tissue</th><th style="{TH}">Benign</th><th style="{TH}">Malignant</th></tr></thead><tbody>'
    for g, linhas in grupos:
        h += f'<tr><th colspan="3" style="{TH}">{g}</th></tr>'
        for a, b, c in linhas:
            h += f'<tr><td style="{TD}">{a}</td><td style="{TD}">{b}</td><td style="{TD}">{c}</td></tr>'
    return h + '</tbody></table>'
TABELA = tabela([('Epithelium: carcinoma', [('Squamous', 'Squamous papilloma', 'Squamous cell carcinoma'), ('Glandular', 'Adenoma', 'Adenocarcinoma')]),
                 ('Mesenchyme: sarcoma', [('Fat', 'Lipoma', 'Liposarcoma'), ('Cartilage', 'Chondroma', 'Chondrosarcoma'), ('Bone', 'Osteoma', 'Osteosarcoma'), ('Smooth muscle', 'Leiomyoma', 'Leiomyosarcoma')])])

BUSCA = 'Inventário do deck vivo por tag (notesInfo em lote): 69 (107 notas), 70 (91), 75 (177); imagens de Text/Extra listadas por nota; autorais do 70 contados por negrito fora da lacuna'
CL = {
 'negrito': {'texto': 'Autoral cujo único negrito é a resposta dentro da lacuna, ou só o tema do deck: falta 1 a 2 negritos fora da lacuna no agente, condição ou efeito, como fazem os AnKing do mesmo deck', 'dimensao': 'negrito_sublinhado'},
 'imagem': {'texto': 'Figura que não mostra o alvo do card, repete a figura de outro card do deck, foi ampliada de origem pequena (borrada) ou perde rótulos legíveis a 390 px', 'dimensao': 'imagem'},
 'verso': {'texto': 'Verso que repete ou descreve a frente sem responder por que o fato cobrado acontece (o porquê do nome ou do número na lacuna)', 'dimensao': 'verso'},
 'descritivo': {'texto': 'Frente que só afirma que algo acontece (verbo morrer por, causar, ocorrer) sem o como ou o porquê que torna a lacuna única', 'dimensao': 'profundidade'},
 'organizador': {'texto': 'Organizador com título de substantivos empilhados ou pista que não corresponde ao que a letra/etapa mede (N = regional), que soa estranho ao ler em voz alta', 'dimensao': 'organizador'},
 'anking': {'texto': 'Cópia AnKing reescrita pelo NEBLI cujo verso perdeu a linha original da fonte ou ficou sem o porquê pedido', 'dimensao': 'verso'},
 'tabela': {'texto': 'Card de regra de nomenclatura sem o quadro dos nomes tecido a tecido que a regra gera, legível a 390 px', 'dimensao': 'completude'},
}
PREV = {
 'negrito': {'gate': 'excesso_negrito', 'nao_mecanizavel': '', 'indicacao': 'Em cada autoral, contar os negritos fora da lacuna: se zero, ou se o único é o tema do deck, pôr 1 a 2 no agente, condição ou efeito que discrimina, como os AnKing vizinhos', 'exemplo': 'During compensated shock ... {{c1::<b>sympathetic</b>}} → During <b>compensated shock</b>, ... vessels <b>keep their flow</b> ... {{c1::<b>sympathetic</b>}}'},
 'imagem': {'gate': '', 'nao_mecanizavel': 'Pertinência e nitidez só se verificam abrindo a figura junto com a frente; o gate mede largura e repetição de arquivo, não se o alvo aparece nem se a origem foi ampliada', 'indicacao': 'Antes de recortar lâmina da aula, procurar a mesma figura no Robbins em PDF (vetorial, em português) e renderizar a 600 dpi; nunca ampliar imagem de origem menor que 700 px', 'exemplo': 'coment2011-siegel2019-mulheres.png (500 px ampliado 3×) → coment2011-mulheres-incidencia-obitos-7-21.png (Robbins 7-21 a 600 dpi)'},
 'verso': {'gate': '', 'nao_mecanizavel': 'Saber se o verso responde por que exige ler frente e verso juntos; o gate mede tamanho e hífen, não causalidade', 'indicacao': 'Verso de comando de comentário: primeira linha diz por que a resposta da lacuna acontece (mecanismo), segunda dá a consequência ou o vizinho; até 45 palavras com a frente', 'exemplo': 'Cell injury is so extensive that fixing pressure ... → Long ischemia kills tubular cells, which slough and plug the tubules, so urine stops'},
 'descritivo': {'gate': '', 'nao_mecanizavel': 'Descritivo × explicativo é julgamento: perguntar por que/como à frente sem a lacuna', 'indicacao': 'Se a frente só diz que X morre por/causa/leva a Y, acrescentar o elo que diferencia Y do vizinho (apoptose × necrose: sem inflamação) e mover a lacuna para o nome que esse elo induz', 'exemplo': 'many lymphocytes die by {{c1::apoptosis}}, leaving the patient immunosuppressed → many lymphocytes die by {{c1::apoptosis}}, and macrophages that engulf them without inflammation release IL-10'},
 'organizador': {'gate': 'forma_das_lacunas', 'nao_mecanizavel': '', 'indicacao': 'Ler o título e cada linha em voz alta: título é uma frase com verbo, e a pista de cada linha é o que aquela letra ou etapa mede na fonte', 'exemplo': 'Main DNA check of each cell cycle checkpoint → What each cell cycle checkpoint looks for in the DNA; N: lymph nodes (regional) → N: lymph nodes (involvement)'},
 'anking': {'gate': '', 'nao_mecanizavel': 'Comparar o verso da cópia com o Extra do AnKing original pela tag source', 'indicacao': 'Ao reescrever cópia AnKing, conferir o Extra do original e manter suas linhas; a linha NEBLI entra sem hífen e acima da figura', 'exemplo': 'Matrix proteolysis can expose new binding sites → linha AnKing de colagenase restaurada + porquê'},
 'tabela': {'gate': '', 'nao_mecanizavel': 'Tamanho de fonte computado só se confere no render', 'indicacao': 'Tabela de verso: 3 colunas curtas, td com font-size:18px!important, largura 100%', 'exemplo': 'sem tabela → Tissue | Benign | Malignant (Robbins Tabela 7-1)'},
}

props, sims = [], []
def ptblock(extra, pares):
    bloco = '<b>Em português</b><br>' + '<br>'.join(f'{a} = {b}' for a, b in pares) + '<br><br>'
    i = extra.find('<img')
    if i < 0:
        return extra.rstrip() if extra.endswith('<br><br>') else extra, bloco
    return extra[:i], bloco + extra[i:]

def add(nid, novos, fam, estado='corrigido', pt=None, comandos=(), ev=None, reescrito=True, modelo=None, lac=None, des=None, clareza='', causa='', como='', midia=(), pend='', simil=None, memo_ev=None):
    it = IT[nid]
    antes = it['antes_campos']
    novos = dict(novos)
    if pt:
        ex = novos.get('Extra', antes['Extra'])
        a_, b_ = ptblock(ex, pt)
        if '<img' in ex:
            novos['Extra'] = a_ + b_
        else:
            base = ex if ex.endswith('<br><br>') else ex + '<br><br>'
            novos['Extra'] = base + b_
    if reescrito and des is not None:
        for campo in ('Text', 'Extra'):
            fin = novos.get(campo, antes[campo])
            mapa = {x['trecho']: x['funcao'] for x in des.get(campo, [])}
            mapa.setdefault('Em português', 'rótulo do bloco de tradução das respostas em inglês (F5)')
            des[campo] = [{'trecho': texto(b), 'funcao': mapa[texto(b)]} for b in re.findall(r'<b>(.*?)</b>', fin, re.S)]
    final = {k: novos.get(k, antes[k]) for k in ('Text', 'Extra')}
    o = {'nid': nid, 'grupo': 'G2', 'campos': novos, 'estado': estado, 'pendente_motivo': pend,
         'comandos': list(comandos), 'comandos_evidencias': ev or {}, 'reescrito': reescrito,
         'modelo': modelo or {'tipo': '', 'nid': ''}, 'familia': fam,
         'similares': simil or {'busca': BUSCA, 'nids': [], 'corrigidos': []},
         'causa': causa, 'prevencao': PREV[fam], 'criterio_lateral': CL[fam],
         'memoria': {'como_melhorou': como, 'evidencia': memo_ev or {}, 'validacao_davi': 'sem_validacao: ' + (it['fala'] or 'comando sem fala')},
         'midia': list(midia)}
    if reescrito:
        rf = {'lacunas': lac or [], 'destaques': des or {'Text': [], 'Extra': []}, 'clareza': clareza}
        rf['sha256'] = hash_campos(final)
        erros = conferir(final, rf)
        assert not erros, (nid, erros, [texto(x) for x in re.findall(r'<b>(.*?)</b>', final['Text'] + '§' + final['Extra'])])
        rf.pop('sha256')
        o['revisao_feedback'] = rf
    cmd_it = [c for t in it['tipos'] if t.startswith('comando:') for c in t[8:].split(',')]
    prob = comandos_cumpridos(antes, {**antes, **novos}, [c for c in comandos if c in cmd_it], ev or {})
    if prob: print('AVISO comando', nid, prob)
    props.append(o)

def L(resposta, pista, alt, pq): return {'resposta': resposta, 'pista': pista, 'alternativa': alt, 'porque_nao': pq}
def D(*pares): return [{'trecho': t, 'funcao': f} for t, f in pares]

exec((P / 'g2src' / 'itens_g2.py').read_text())

(P / 'propostas-G2.json').write_text(json.dumps(props, ensure_ascii=False, indent=1))
(P / 'similares-G2.json').write_text(json.dumps(sims, ensure_ascii=False, indent=1))
print(len(props), 'propostas;', len(sims), 'similares')
