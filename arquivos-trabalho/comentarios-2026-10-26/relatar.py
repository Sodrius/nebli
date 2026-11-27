"""Publica antes/depois literal e análise dos casos desta rodada no guia."""
import html
import json
import re
from pathlib import Path

R = Path(__file__).resolve().parent
P = R.parents[1] / 'flashcards/projeto/CORRECOES-COMENTADAS-2026-10-26.md'
rows = json.loads((R / 'propostas.json').read_text())

def clean(s):
    s = re.sub(r'<img\b[^>]*src="([^"]+)"[^>]*>', r'[imagem: \1]', s or '')
    s = re.sub(r'<br\s*/?>|</div>', ' / ', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()

out = ['# Correções comentadas · 26/10/2026', '',
       'Cada registro guarda o texto anterior, o comentário literal quando existe, a versão proposta e a razão da mudança. '
       'Uma correção do executor não conta como aprovação de Davi.', '']
for c in rows:
    if not c.get('after') and not c.get('retirar_por_duplicacao'):
        continue
    b, a = c['before'], c.get('after', {})
    out += [f"## Nota {c['nid']}", '',
            f"- **Antes:** {clean(b.get('Text') or b.get('Front') or b.get('Nome PT'))[:1000]}",
            f"- **Comentário de Davi:** {clean(b.get('NEBLI_Comentario')) or '(correção de card similar, sem comentário próprio)'}",
            f"- **Depois:** {clean(a.get('Text', b.get('Text')) or a.get('Front', b.get('Front')) or a.get('Nome PT', b.get('Nome PT')))[:1000]}",
            f"- **Verso depois:** {clean(a.get('Extra', b.get('Extra')))[:1200]}",
            f"- **Análise:** {' '.join(c.get('motivos', []))}"]
    if c.get('retirar_por_duplicacao'):
        out += [f"- **Destino:** suspender por duplicação; alvo compartilhado com {c.get('coorte_atomica', [])}."]
    if c.get('aposentar_indices'):
        out += [f"- **Irmãos antigos:** índices {c['aposentar_indices']} preservados e suspensos."]
    if c.get('fontes'):
        out += [f"- **Fontes:** {'; '.join(c['fontes'])}"]
    out.append('')
P.write_text('\n'.join(out) + '\n')
print(P, len(rows), 'casos')
