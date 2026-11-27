#!/usr/bin/env python3
"""Clozes longos, notas retiradas, duplicatas e imagens de referência corrigíveis."""
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parents[1]))
from nebli.decks import Anki,escrita,em_tela
A=Anki();MARK='CORRIGIDO, 24, 10, 26.'
NEW={
1792328824811:{'Nome PT':'Sulco mediano posterior','Sinonimos':'Sulco mediano posterior da medula espinal; Sulco mediano posterior da medula espinhal; Sulco mediano dorsal da medula espinal'},
1792328894044:{'Nome PT':'Ramo posterior','Sinonimos':'Ramo posterior do nervo espinal; Ramo dorsal do nervo espinal'},
1792338715108:{'Imagem':'<img src="khref-fe49a5837befe3026e3b-front.jpg">','MascaraP':'<img src="khref-fe49a5837befe3026e3b-front.jpg">','MascaraR':'<img src="khref-fe49a5837befe3026e3b-back.jpg">'},
1792588686964:{'Extra':'A raiz anterior conduz fibras eferentes para fora do SNC; a posterior traz fibras aferentes e possui o gânglio espinal.<br><img src="kh-anterior-root-of-spinal-nerve.jpg">'},
1792659591802:{'Extra':'The superior mesenteric artery runs along the axis of the loop.<br><img src="langman-15-30.png" width="680">'},
1792659597103:{'Extra':'The lesser omentum is the other major derivative of ventral mesentery.<br><img src="langman-15-10.png" width="680">'},
}
ARCHIVE={1791627549152,1791630174420,1791630176396,1791762418150,1791762424899,1792588686971,1792713388840}
SUSPEND={1792166988890,1792328896320,1792588686986,1792588687006}
def mark(x): return x if MARK in (x or '') else (x or '')+('<br>' if x else '')+MARK
if __name__=='__main__':
 ids=sorted(set(NEW)|ARCHIVE|SUSPEND); notes={n['noteId']:n for n in A('notesInfo',notes=ids)}; protected=em_tela(A);done=[];cards=[];skip=[]
 with escrita(A,'comentários 24/10 — estrutura, retiradas e duplicatas',sync=False):
  for nid in ids:
   if nid in protected:skip.append(nid);continue
   f=dict(NEW.get(nid,{}));f['NEBLI_Comentario']=mark(notes[nid]['fields'].get('NEBLI_Comentario',{}).get('value',''))
   A('updateNoteFields',note={'id':nid,'fields':f});done.append(nid)
   if nid in SUSPEND:cards.extend(A('findCards',query=f'nid:{nid}'))
  if cards:A('suspend',cards=cards)
  A('addTags',notes=done,tags='NEBLI::feedback::comentarios-20261024 NEBLI_comentario::respondido')
  A('removeTags',notes=done,tags='NEBLI_comentario::pendente')
 print({'tratadas':done,'cards_suspensos':cards,'adiadas':skip})
