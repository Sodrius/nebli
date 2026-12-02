"""Evidência verificável para corrigir escrita, negrito e comandos (17/11).

O gate confere vínculo com o texto efetivo; julgar se a pista é boa continua
sendo responsabilidade do revisor. Não deduz qualidade de uma contagem.
"""
import hashlib
import html
import re


def texto(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]*>', ' ', s or ''))).strip()


def hash_campos(campos):
    import json
    return hashlib.sha256(json.dumps(campos, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def destaques_html(campos):
    """Registra trechos destacados, inclusive a formatação por estilo do editor."""
    marcas = {}
    for campo, valor in campos.items():
        if campo == "NEBLI_Comentario":
            continue
        trechos = []
        for tag, attrs, conteudo in re.findall(
                r'(?=<(b|strong|u|span)\b([^>]*)>(.*?)</\1\s*>)', valor, re.I | re.S):
            tag = tag.lower()
            estilo = re.search(r"""\bstyle\s*=\s*(["'])(.*?)\1""", attrs, re.I | re.S)
            css = estilo.group(2).lower() if estilo else ''
            negrito = tag in ('b', 'strong') or bool(re.search(r'font-weight\s*:\s*(?:bold\b|[6-9]00\b)', css))
            sublinhado = tag == 'u' or bool(re.search(r'text-decoration(?:-line)?\s*:[^;]*\bunderline\b', css))
            if negrito or sublinhado:
                trechos.append((negrito, sublinhado, texto(conteudo)))
        if trechos:
            marcas[campo] = trechos
    return marcas


def conferir(campos, parecer):
    """Lista de falhas, incluindo parecer vazio ou referente a outro texto."""
    erros = []
    if not parecer or parecer.get('sha256') != hash_campos(campos):
        return ['parecer ausente ou anterior à última edição']
    frente = campos.get('Text', '')
    respostas = re.findall(r'\{\{c\d+::(.*?)(?:::.*?)?\}\}', frente, re.S)
    julgados = parecer.get('lacunas', [])
    if respostas and len(julgados) != len(respostas):
        erros.append('cada ocorrência de lacuna exige análise de unicidade')
    for resposta, j in zip(respostas, julgados):
        if texto(j.get('resposta')) != texto(resposta):
            erros.append('análise não corresponde à resposta efetiva')
        pista = j.get('pista', '')
        if not pista or pista not in texto(re.sub(r'\{\{c\d+::.*?\}\}', '', frente, flags=re.S)):
            erros.append('pista discriminante não está visível na frente')
        if not j.get('alternativa') or len(j.get('porque_nao', '')) < 30:
            erros.append('falta alternativa plausível e motivo concreto para excluí-la')
    for campo in ['Text', 'Extra']:
        if campo not in campos:
            continue
        destaques = re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>', campos[campo], re.I | re.S)
        evidencias = parecer.get('destaques', {}).get(campo, [])
        if [texto(x) for x in destaques] != [x.get('trecho') for x in evidencias]:
            erros.append(f'{campo}: negritos sem análise ou diferentes do parecer')
        if any(len(x.get('funcao', '')) < 25 for x in evidencias):
            erros.append(f'{campo}: falta explicar como o destaque guia a recuperação')
    if len(parecer.get('clareza', '')) < 50:
        erros.append('falta julgamento concreto de contexto, ação e alvo')
    return erros


def comandos_cumpridos(antes, depois, comandos, evidencias):
    """Uma marcação só sai com mudança na dimensão pedida e evidência."""
    erros = []
    for cmd in comandos:
        e = evidencias.get(cmd, {})
        if len(e.get('motivo', '')) < 30:
            erros.append(f'{cmd}: falta evidência do atendimento')
        if cmd == 'escrita' and antes.get('Text') == depois.get('Text'):
            if not e.get('io_kenhub') and not e.get('ja_atendido_conferido'):
                erros.append('escrita: frente não mudou')
        if cmd == 'comentario' and antes.get('Extra') == depois.get('Extra'):
            if not e.get('ja_atendido_conferido'):
                erros.append('comentario: verso não mudou')
        if cmd == 'destaques' and destaques_html(antes) == destaques_html(depois):
            erros.append('destaques: negrito e sublinhado iguais aos da abertura')
        if cmd == 'imagem' and e.get('retirado_por_davi'):
            continue  # Davi, 29/11: “tira os pedidos desses que vc nn achou imagem, deixa como que corrigido”
        if cmd == 'imagem':
            if str(e.get('inspecao', '')).strip().casefold().startswith('pendente:'):
                erros.append('imagem: inspeção visual explicitamente pendente')
            imgs = lambda d: re.findall(r'<img[^>]+src=[\"\x27]([^\"\x27]+)', ' '.join(d.values()), re.I)
            # 20/11b: tabela pedida por Davi (“colocar tabela de nomes”; C5 “BELO USO DA TABELA”) é recurso visual: vale
            # quando entrou ou mudou uma <table> e a inspeção do render a 390 px foi registrada.
            tabs = lambda d: re.findall(r'<table\b.*?</table>', ' '.join(d.values()), re.I | re.S)
            tabela = bool(tabs(depois)) and tabs(depois) != tabs(antes)
            if (not imgs(depois) and not tabela) or not e.get('inspecao'):
                erros.append('imagem: sem figura ou sem inspeção visual registrada')
            if imgs(antes) == imgs(depois) and not e.get('layout_alterado') and not e.get('ja_atendido_conferido'):
                erros.append('imagem: figura e layout não mudaram')
    return erros


def imagens_perdidas(antes, depois, evidencias):
    """27/11: quatro cards perderam a figura do verso numa reescrita (verso reescrito do zero, correção de revisor que trouxe
    só o texto). Figura que estava em qualquer campo e sumiu só passa com troca registrada (evidência de imagem com acao trocar)."""
    src = lambda d: set(re.findall(r'<img[^>]+src=["\']([^"\']+)', ' '.join(v for k, v in d.items() if k != 'NEBLI_Comentario'), re.I))
    sumiram = src(antes) - src(depois)
    if sumiram and not (evidencias.get('imagem') or {}).get('troca'):
        return [f"figura sumiu do card sem troca registrada: {sorted(sumiram)[:3]}"]
    return []
