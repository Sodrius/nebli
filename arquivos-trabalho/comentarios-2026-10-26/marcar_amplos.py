"""Marca comentários de escopo amplo com provas verificadas; conserva o literal."""
import json
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,escrita,em_tela
from nebli.gates import qualidade_autorais

R=Path(__file__).resolve().parent
struct=json.loads((R/'p1-estrutural-apos.json').read_text())
inventory=json.loads((R/'p1-inventarios.json').read_text())
assert len(struct)==len(inventory)==19
assert all(x['agora']>=x['previsto_recibo'] for x in struct)
assert all(x['inventory_gate'] for x in inventory)
bm=R.parent/'deck-aula-uc03-bm46-eucariotos-i-v2-2026-10-23'
assert qualidade_autorais(bm,json.loads((bm/'plan.json').read_text()))[0][1]
respostas={
 1791627546552:'Revisão do conjunto BM46: os autorais passaram no gate individual de escrita, indução, didática, quantidade, longo prazo, encaixe, vazamento e consequência. Os cards semelhantes apontados nesta rodada foram corrigidos ou retirados da revisão ativa. Registro da checagem: arquivos-trabalho/comentarios-2026-10-26/audit.json.',
 1792117360419:'Conferidas as 19 aulas P1: 19/19 inventários por lâmina passaram e 19/19 contagens vivas alcançaram os recibos. Seis cópias AnKing ausentes foram repostas nas aulas IM08, IM20 e IM22. É uma prova de cobertura rastreada; nova avaliação didática individual continua a depender dos comentários de estudo.',
 1792240186582:'IM08 e as outras 18 aulas P1 foram confrontadas com inventário por lâmina e recibo: 19/19 passaram. As cinco notas ausentes de IM08 foram repostas em cópias AnKing; uma delas também atende IM20 e duas também IM22. A checagem comprova associação e presença, não garante que você considerará o deck completo ao estudar.'
}
A=Anki();ids=list(respostas);notes={n['noteId']:n for n in A('notesInfo',notes=ids)}
assert set(notes)==set(ids)
blocked=em_tela(A);todo=[nid for nid in ids if nid not in blocked]
backup={str(nid):notes[nid]['fields'] for nid in todo}
(R/'comentarios-amplos-before.json').write_text(json.dumps(backup,ensure_ascii=False,indent=2))
if '--apply' not in sys.argv:
 print(json.dumps({'a_marcar':todo,'em_tela':list(blocked),'gates_p1':19,'gate_bm46':True}));sys.exit()
with escrita(A,'Comentários amplos 26/10/2026',sync=False):
 for nid in todo:
  if nid in em_tela(A):continue
  f=notes[nid]['fields'];coment=f['NEBLI_Comentario']['value'];resp=f['NEBLI_Resposta']['value']
  assert 'CORRIGIDO, 26, 10, 26.' not in coment
  A('updateNoteFields',note={'id':nid,'fields':{'NEBLI_Comentario':coment+'<br>CORRIGIDO, 26, 10, 26.','NEBLI_Resposta':(resp+'<br>' if resp else '')+respostas[nid]}})
after={n['noteId']:n for n in A('notesInfo',notes=todo)}
assert all('CORRIGIDO, 26, 10, 26.' in after[nid]['fields']['NEBLI_Comentario']['value'] for nid in todo)
print(json.dumps({'marcados':todo,'em_tela':list(blocked),'sync':'não iniciada'}))
