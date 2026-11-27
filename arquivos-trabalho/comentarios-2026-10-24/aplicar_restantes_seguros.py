#!/usr/bin/env python3
"""Correções restantes que dispensam reconstrução de seta ou nova curadoria visual."""
import re, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
from nebli.decks import Anki, escrita, em_tela
A=Anki(); MARK="CORRIGIDO, 24, 10, 26."

POSITIVE={1790981525201,1790999833029,1791023298343,1791762415623,1792588686961,1792588686968,1792677737476}
NEW={
1790999834254:{"Extra":"Pharyngeal and esophageal phases are reflexes run by the brainstem<br><br><img src=\"nebli-uc08-fi09-p06f.png\" width=\"680\">"},
1791625427531:{"Text":"In {{c1::<b>cross-presentation</b>}}, <b>dendritic cells</b> route ingested antigens onto MHC I to activate CD8+ T cells","Extra":"This lets naïve CD8+ T cells respond even when the virus or tumor did not directly infect the dendritic cell."},
1791625435783:{"Extra":"FOXP3 programs regulatory T cells. Without functional Tregs, self-reactive lymphocytes escape peripheral suppression, producing the enteropathy, endocrinopathy and systemic autoimmunity of IPEX."},
1792659592051:{"Extra":"Their mesocolon fuses with the posterior parietal peritoneum. The mesentery proper of the small intestine stays free.<br><img src=\"langman-15-30.png\" width=\"680\">"},
1792659596600:{"Extra":"Its connection with the gut narrows into the bile duct.<br><img src=\"langman-15-14.png\" width=\"680\">"},
1792659597673:{"Extra":"The umbilical vein closes after birth and leaves this ligament.<br><img src=\"langman-15-10.png\" width=\"680\">"},
1792659598025:{"Extra":"Gut blood (vitelline, later portal) and placental blood (umbilical) pass between hepatocytes. The vitelline veins later form the portal vein.<br><img src=\"langman-13-47.png\" width=\"680\">"},
1792659599275:{"Extra":"<table border=\"1\"><tr><th>Bud</th><th>Derivatives</th></tr><tr><td>Ventral</td><td>Uncinate process and inferior head</td></tr><tr><td>Dorsal</td><td>Body, tail and superior head</td></tr></table><br><img src=\"langman-15-20.png\" width=\"680\">"},
1792677734751:{"Extra":"Group VI is an RNA virus (retrovirus); group VII is a DNA virus (hepatitis B). The two panels below connect genome type to the route toward mRNA.<br><img src=\"mb57-baltimore.jpg\" width=\"680\">"},
1792677736804:{"Extra":"In enveloped viruses the nucleocapsid sits inside a lipid envelope. The capsid protects the genome and helps deliver it to a new cell.<br><img src=\"mb57-estruturas.jpg\" width=\"620\">"},
1792677739352:{"Extra":"Without nucleic acid no helical particle forms, unlike an empty icosahedral shell. Human helical viruses carry RNA nucleocapsids inside an envelope.<br><img src=\"mb57-estruturas.jpg\" width=\"620\">"},
1792713391778:{"Text":"On the <b>visceral surface of the liver</b>, the caudate lobe is bounded by the IVC groove on the right and the fissure for the {{c1::<b>ligamentum venosum</b>}} on the left","Extra":"Its inferior boundary is the porta hepatis. These landmarks identify the caudate lobe even though its functional blood supply comes from both sides.<br><img src=\"khref-e6aa7b8b516af689d66f-back.jpg\">"},
}

def marked(raw):
 return raw if MARK in (raw or '') else (raw or '') + ('<br>' if raw else '') + MARK

if __name__=='__main__':
 ids=sorted(POSITIVE|set(NEW)); notes={n['noteId']:n for n in A('notesInfo',notes=ids)}; protected=em_tela(A); done=[]; skipped=[]
 with escrita(A,'comentários 24/10 — imagens existentes e positivos',sync=False):
  for nid in ids:
   if nid in protected: skipped.append(nid); continue
   fields=dict(NEW.get(nid,{})); fields['NEBLI_Comentario']=marked(notes[nid]['fields'].get('NEBLI_Comentario',{}).get('value',''))
   A('updateNoteFields',note={'id':nid,'fields':fields});done.append(nid)
  if done:
   A('addTags',notes=done,tags='NEBLI::feedback::comentarios-20261024 NEBLI_comentario::respondido')
   A('removeTags',notes=done,tags='NEBLI_comentario::pendente')
 print({'alteradas_ou_arquivadas':done,'adiadas_tela':skipped})
