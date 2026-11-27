"""Acrescenta mídia e famílias verificadas às propostas, ainda offline."""
from pathlib import Path
import json,re,hashlib
R=Path(__file__).resolve().parent
notes={n['noteId']:n for n in json.loads((R/'snapshot/notes.json').read_text())}
changes={c['nid']:c for c in json.loads((R/'correcoes-propostas.json').read_text())}
def item(nid):
 if nid not in changes:
  fields={k:v['value'] for k,v in notes[nid]['fields'].items()}
  changes[nid]={'nid':nid,'before':fields,'after':{},'before_sha256':hashlib.sha256(json.dumps(fields,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'motivos':[],'fontes':[],'comentario_resolvido':False,'revisao':'pendente','tabs':'pendente'}
 return changes[nid]
# Mesmo defeito explicitamente apontado: painéis do Langman e círculo rolante limitados a 460/620 px.
for nid,n in notes.items():
 if any(t.startswith('NEBLI::retirado::') for t in n['tags']):continue
 for field in ('Text','Extra','Remarks'):
  value=changes.get(nid,{}).get('after',{}).get(field,n['fields'].get(field,{}).get('value',''))
  def resize(m):
   tag=m[0]
   if not re.search(r'src="(?:langman-[^"]+|mb58-rolling\.png)"',tag):return tag
   tag=re.sub(r'\s+(?:width|height)="[^"]*"','',tag)
   tag=re.sub(r'\s+style="[^"]*"','',tag)
   return tag[:-1]+' style="width:100%;max-width:1100px;height:auto">'
  new=re.sub(r'<img\b[^>]*>',resize,value)
  if new!=value:
   c=item(nid);c['after'][field]=new;c['motivos'].append('Família de imagens Langman/círculo rolante: usa resolução disponível e largura responsiva. PC/celular ainda devem ser renderizados.')
   if nid in (1792659586974,1792659598525,1792695031215):c['comentario_resolvido']=True
# O desenho anterior era de miRNA; substitui em todas as notas siRNA que usavam a mesma figura.
image='<img src="nebli-bm54-sirna-via-p22-20261025.jpeg" style="width:100%;max-width:520px;height:auto">'
for nid in (1792786402034,1792786399910):
 c=item(nid);extra=c['after'].get('Extra',c['before'].get('Extra',''))
 extra=re.sub(r'<img[^>]*src="0cdfbe7e74604e36ffbdb68bbb03b1b7.jpg"[^>]*>','',extra)
 c['after']['Extra']=extra+'<br>'+image;c['motivos'].append('Figura correta da via siRNA extraída da lâmina 22, em vez da figura de microRNA.')
 c['fontes'].append('Aula BM54, slides.pdf p.22, imagem incorporada xref121, vista.');c['comentario_resolvido']=nid==1792786402034 or c['comentario_resolvido']
# Repara markup quebrado que o detector não deve normalizar silenciosamente.
nid=1791557940633;c=item(nid);c['after']['Text']='<b>Creamy, pasty colonies</b> suggest {{c1::yeasts}}, whereas <b>cottony, velvety or powdery colonies</b> suggest {{c1::molds}}.'
c['motivos'].append('Corrige dica inserida dentro de <b>, que quebrava o cloze. Recuperação discriminante fica no aspecto da colônia; revisar versão antes de aprovar.')
# O produto/processo tem recuperação própria sem repetir o alvo do MCAT já presente.
c=item(1792786402034)
c['after']['Text']='<b>Dicer-generated guides</b> from long viral or transposon double-stranded RNA are {{c1::siRNAs}}.'
c['motivos'].append('Revisão de redundância: o MCAT vivo já cobra clivagem por Argonaute; este card recupera o produto da via e sua origem, sem duplicar esse alvo.')
(R/'correcoes-com-midia.json').write_text(json.dumps(list(changes.values()),ensure_ascii=False,indent=2));print(len(changes),'notas propostas com mídia, sem instalação')
