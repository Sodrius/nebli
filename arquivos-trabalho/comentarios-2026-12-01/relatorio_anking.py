from pathlib import Path
import json
P=Path(__file__).resolve().parent
bs=json.loads((P/'backup-notas-antes.json').read_text());after={n['noteId']:n for n in json.loads((P/'readback.json').read_text())};sources={}
for fn in ('textos/propostas.json','textos/propostas-extra.json','destaques/aca-proposta.json'):
 for e in json.loads((P/fn).read_text()):sources[e['nid']]=e
out=['# Alterações em cópias AnKing — 01/12\n','Originais de referência preservados. Fonte da identificação: tag `NEBLI::origem::AnKing`; campos completos antes/depois em backup-notas-antes.json/readback.json.\n'];count=0
for n in bs:
 nid=n['noteId']
 if 'NEBLI::origem::AnKing' not in n['tags'] or nid not in after:continue
 old={k:v['value'] for k,v in n['fields'].items()};new={k:v['value'] for k,v in after[nid]['fields'].items()};ks=[k for k in old if k not in ('NEBLI_Comentario','NEBLI_Resposta') and old[k]!=new.get(k)]
 if not ks:continue
 count+=1;src=sources.get(nid,{})
 out.append(f'\n## {nid}\n\nMotivo: '+src.get('diagnostico','Destaque ou região visual ajustada conforme a marcação; conteúdo textual existente preservado quando a mudança foi só HTML.')+'\n\nFonte: '+('; '.join(src.get('fontes',[])) or 'Texto existente da cópia, exemplares citados em familias.json e parecer específico; nenhuma leitura externa adicional declarada aqui.')+'\n')
 for k in ks:out.append(f'\n**{k} — antes**\n\n```html\n{old[k]}\n```\n\n**Depois**\n\n```html\n{new[k]}\n```\n')
(P/'RELATORIO-ANKING-CORRECOES.md').write_text('\n'.join(out));print(count,'cópias AnKing documentadas')
