#!/usr/bin/env python3
"""Últimas correções com mídia já validada na coleção e deduplicação explícita."""
import base64,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parents[1]))
from nebli.decks import Anki,escrita,em_tela
A=Anki();MARK='CORRIGIDO, 24, 10, 26.'
NEW={
1791627550277:{'Extra':'These lipid-soluble signals bind intracellular nuclear receptors whose DNA-binding domain contains zinc fingers.<br><img src="Zinc - OG copy.jpg" width="620">'},
1791716425027:{'Extra':'- Nuclear arrangement identifies a giant-cell pattern, not an etiology.<br><img src="171e57d74985ce1440f8bf44f11dca1e.webp" width="620"><br><span style="font-size:10px">Ed Uthman, CC BY 2.0</span>'},
1792082183634:{'Extra':'Old nucleosomes distribute to both daughter DNA molecules and recruit reader–writer complexes that restore the same local mark.<br><img src="a4794dc612338ff62357e1a81d0dea71.jpg" width="620">'},
1792175890985:{'Extra':'Sporotrichosis can provoke a granulomatous tissue reaction with cigar-shaped yeasts. A granuloma is an immune-cell aggregate; it is not the compact fungal grain that defines a mycetoma.<br><img src="b42863726b6f038acfb7d737d5313991.webp" width="520">'},
1792588687020:{'Extra':'O flóculo pertence ao lobo floculonodular e fica junto à face lateral do tronco, posterior ao pedúnculo cerebelar médio.<br><img src="khref-ffa28ce9e80a1539d613-back.jpg" width="620">'},
1792786399910:{'Extra':'The passenger strand is discarded and the guide remains in RISC. Perfect guide–target pairing lets Argonaute cleave the mRNA.<br><img src="0cdfbe7e74604e36ffbdb68bbb03b1b7.jpg" width="620">'},
1792677730851:{'Extra':'- Postulate II asks to grow the agent in pure culture on artificial media<br>- Viruses exposed a limitation of the classical framework because they require living cells for propagation<br><img src="nebli-koch-postulates-commons.svg" width="620"><br><span style="font-size:10px">Mike Jones, CC BY-SA 3.0, Wikimedia Commons</span>'},
}
ARCHIVE={1792175049087}
SUSPEND_OTHER={1791626783828}
SUSPEND_BAD_VISUAL={1792258811404}
def mark(x):return x if MARK in (x or '') else (x or '')+('<br>' if x else '')+MARK
if __name__=='__main__':
 ids=sorted(set(NEW)|ARCHIVE|SUSPEND_BAD_VISUAL);notes={n['noteId']:n for n in A('notesInfo',notes=ids)};protected=em_tela(A);done=[];cards=[];skip=[]
 with escrita(A,'comentários 24/10 — mídia final e duplicata',sync=False):
  media=HERE/'Kochs_Postulates.svg'
  if media.exists():
   A('storeMediaFile',filename='nebli-koch-postulates-commons.svg',data=base64.b64encode(media.read_bytes()).decode())
  for nid in ids:
   if nid in protected:skip.append(nid);continue
   f=dict(NEW.get(nid,{}));f['NEBLI_Comentario']=mark(notes[nid]['fields'].get('NEBLI_Comentario',{}).get('value',''))
   A('updateNoteFields',note={'id':nid,'fields':f});done.append(nid)
  for nid in SUSPEND_OTHER|SUSPEND_BAD_VISUAL:
   if nid not in protected:cards.extend(A('findCards',query=f'nid:{nid}'))
  if cards:A('suspend',cards=cards)
  A('addTags',notes=done,tags='NEBLI::feedback::comentarios-20261024 NEBLI_comentario::respondido')
  A('removeTags',notes=done,tags='NEBLI_comentario::pendente')
 print({'tratadas':done,'suspensos':cards,'adiadas':skip})
