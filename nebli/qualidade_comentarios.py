"""Regressões da rodada diária: forma mecânica, não julgamento didático."""
import re


def negrito_traducao(original, traduzido):
    """Detecta perda completa do destaque na tradução, sem escolher a nova pista."""
    visible = lambda s: re.sub(r'\{\{c\d+::.*?\}\}', '', s or '', flags=re.S)
    bold = lambda s: bool(re.search(r'<(?:b|strong)\b[^>]*>\s*[^<\s]', visible(s), re.I))
    return not bold(original) or bold(traduzido)


def sigla_curta(resposta):
    return bool(re.fullmatch(r'(?:[A-Z][A-Z0-9/-]{1,6}|Ig[AGEMD](?:/Ig[AGEMD])?)', resposta.strip()))


def preferencia_sem_iniciais(e):
    """Exceção local precisa citar a escolha literal; não basta um booleano."""
    return len(str(e.get('dicas_preferencia_davi', '')).strip()) >= 30


def negrito_contexto(texto):
    """Organizador: cada linha com alvo precisa ter destaque visível fora dele."""
    if 'data-nebli-organizacao' not in texto or '<table' in texto:
        return []
    ruins = []
    for i, linha in enumerate(re.split(r'<br\s*/?>|</li>', texto, flags=re.I), 1):
        if not re.search(r'\{\{c\d+::', linha):
            continue
        visivel = re.sub(r'\{\{c\d+::.*?\}\}', '', linha, flags=re.S)
        if not re.search(r'<(?:b|strong|i|em|u)\b[^>]*>\s*[^<\s]', visivel, re.I):
            ruins.append(i)
    return ruins


def excesso_negrito(texto):
    """Confere cada card: irmãos de outro índice permanecem visíveis.

    Apagar todas as lacunas simultaneamente infla artificialmente a proporção
    de negrito de comparações c1/c2 e não corresponde à tela do estudante.
    """
    indices = set(re.findall(r'\{\{c(\d+)::', texto or ''))
    if not indices:
        return _excesso_negrito_card(texto)
    for indice in indices:
        render = re.sub(r'\{\{c(\d+)::(.*?)\}\}',
                        lambda m: m.group(0) if m.group(1) == indice else m.group(2).split('::')[0],
                        texto, flags=re.S)
        if _excesso_negrito_card(render):
            return True
    return False


def _excesso_negrito_card(texto):
    """F-20261109-CODEX-01: rejeita frases inteiras usadas como destaque.

    Mede só a frente visível, sem as respostas. É um alerta mecânico para
    revisão, não um juízo sobre a qualidade da pista.
    """
    import html
    visivel = re.sub(r'\{\{c\d+::.*?\}\}', '', texto or '', flags=re.S)
    words = lambda s: re.findall(r"[\wÀ-ÿ]+", html.unescape(re.sub('<[^>]+>', ' ', s)))
    spans = re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>', visivel, re.I | re.S)
    total = len(words(visivel))
    bold = sum(len(words(s)) for s in spans)
    if total >= 10 and (any(len(words(s)) > 4 for s in spans) or bold / total > .60):
        return True
    # F-20261116-CLAUDE-01 (1792677737476, Davi: "EXCESSO DE NEGRITO, COLOCA GATE CONTRA ISSO"): linha de
    # organizador com o critério inteiro em negrito (≥ 3 palavras, ≥ 80% da linha) também é excesso.
    # Também cobre a primeira linha, listas e blocos HTML. Só linhas que
    # realmente cobram lacuna: um título curto em negrito não é um defeito.
    for original in re.split(r'<br\s*/?>|</(?:div|p|li)>|\n', texto or '', flags=re.I):
        if not re.search(r'\{\{c\d+::', original):
            continue
        linha = re.sub(r'\{\{c\d+::.*?\}\}', '', original, flags=re.S)
        tl = len(words(linha))
        bl = sum(len(words(s)) for s in re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>', linha, re.I | re.S))
        if bl >= 3 and tl and bl / tl >= .8:
            return True
    return False


def verso_com_hifen(extra):
    """F-20261116-CLAUDE-01 (1790974689756, Davi: "tirar esse - dos comentários sempre"): linha do verso
    não começa com hífen/travessão/marcador. Devolve as linhas ruins."""
    import html
    linhas = re.split(r'<br\s*/?>|</div>|</p>|\n', extra or '', flags=re.I)
    return [l for l in (html.unescape(re.sub('<[^>]+>', '', x)).strip() for x in linhas) if re.match(r'[-–—•]\s', l)]


def linha_nebli_em_anking(extra_add):
    """F-20261120-CLAUDE-12 (deck 70, 38 cópias AnKing): a linha que o NEBLI acrescenta ao Extra de uma cópia
    não começa com hífen e fica acima das figuras. Olha só o `extra_add` (o Extra original do AnKing pode ter hífen)."""
    if not extra_add:
        return []
    ruins = [f"linha com hífen: {l[:40]}" for l in verso_com_hifen(extra_add)]
    partes = re.split(r'<img\b[^>]*>', extra_add, flags=re.I)
    if len(partes) > 1 and any(re.sub(r'<[^>]+>|&nbsp;|\s', '', p) for p in partes[1:]):
        ruins.append("texto do NEBLI embaixo da figura")
    return ruins


def figura_render_legivel(m):
    """Gate de ocupação real: não certifica rótulos ou identidade da figura."""
    if not m or not m.get('loaded'):
        return False
    width, available = m.get('width', 0), m.get('available', 0)
    natural = m.get('natural_width', 0)
    if min(width, available, natural) <= 0:
        return False
    # Fotografias pequenas continuam precisando de inspeção visual; não se
    # exige que uma imagem de 200px invente resolução inexistente.
    target = min(600 if m.get('viewport', 0) > 600 else 320, available, natural)
    return width >= target * .90 and not m.get('clipped', False)


def step2_only(notas):
    """Only_Step_2 é classificação explícita; uma tag Step2 compartilhada não basta."""
    return [n['noteId'] for n in notas
            if '#AK_Other::Only_Step_2' in n.get('tags', [])]


def badge_layout_ok(metrics):
    """Não aprova no vazio nem aceita coração fora da tela ou sobre a bandeira."""
    if not metrics or not metrics.get('encontrado') or not metrics.get('coracao_visivel'):
        return False
    if metrics.get('bandeira_visivel'):
        gap = metrics.get('gap')
        return isinstance(gap, (int, float)) and gap >= 11.5
    return True
def organizador_adicional(antes, depois, novos, parent_nid):
    """Pedido de organizador nos comentários acrescenta nota, preserva a anterior."""
    return (antes.get('Text', '') == depois.get('Text', '')
            and any(n.get('parent_nid') == parent_nid for n in novos))

