"""Fecha comentários com verificação anatômica e do organizador."""
import json
from pathlib import Path
from nebli.decks import Anki, escrita, em_tela

A = Anki()
ROOT = Path(__file__).resolve().parent
DATE = "03, 11, 26"
changes = {
 1790999836655: {
  "Text": '<div data-nebli-organizacao="true"><b>GI hormone release</b> by digestive signals:<br>- Stomach distension and nutrients → {{c1::gastrin::G…}}<br>- Duodenal acid → {{c1::secretin::S…}}<br>- Duodenal fat and amino acids → {{c1::CCK::C…}}</div>',
  "Extra": 'Gastrin is released by antral G cells; secretin by duodenal S cells; cholecystokinin (CCK) by duodenal/jejunal I cells. Each responds to a different phase of digestion.',
  "NEBLI_Resposta": 'Organizei os estímulos lado a lado, com o hormônio como alvo. Reaproveitei este card para não acrescentar outro avulso.'
 },
 1792713393203: {
  "NEBLI_Resposta": 'Você tinha razão: nesta secção do ligamento hepatoduodenal, a seta está no círculo verde do ducto biliar, enquanto a artéria é o círculo vermelho. Suspendi o card com seta errada; o pedículo hepático permanece em 1792713392838.'
 },
 1792713402378: {
  "NEBLI_Resposta": 'Conferi a ampliação: a seta marca o ramo direito antes da união com o ramo esquerdo. O ducto hepático comum é o segmento inferior após essa união; mantive o nome deste card.'
 },
 1793199691883: {
  "Extra": 'Cowdry type A bodies are <b>intranuclear</b> eosinophilic inclusions with a clear halo. The surrounding chromatin is pushed toward the nuclear edge.<br><br><img src="5f639bb53c2df0930748949e84df6dcb.webp" style="width:100%;max-width:850px;height:auto"><br><small>Histology of herpesvirus infection: compare the inclusion with the surrounding nuclei.</small>'
 }
}

def main():
 ids=list(changes)
 ns={n['noteId']:n for n in A('notesInfo', notes=ids)}
 (ROOT/'backup-antes-restantes.json').write_text(json.dumps({str(k):{'fields':{f:v['value'] for f,v in n['fields'].items()},'tags':n['tags']} for k,n in ns.items()},ensure_ascii=False,indent=1))
 done=[]
 with escrita(A,'comentarios-2026-11-03-restantes',sync=False):
  for nid in ids:
   if nid in em_tela(A): print('PULADO EM TELA',nid); continue
   n=A('notesInfo',notes=[nid])[0];fields=changes[nid].copy()
   old=n['fields']['NEBLI_Comentario']['value']
   fields['NEBLI_Comentario']=old+('<br><br>' if old.strip() else '')+f'CORRIGIDO, {DATE} (Codex).'
   A('updateNoteFields',note={'id':nid,'fields':fields})
   tags=[t for t in n['tags'] if t.startswith('NEBLI::comando::')]
   if tags:A('removeTags',notes=[nid],tags=' '.join(tags))
   if nid==1792713393203:
    cards=A('findCards',query=f'nid:{nid}')
    A('suspend',cards=cards)
   done.append(nid)
 print('Aplicados',done)

if __name__=='__main__':main()
