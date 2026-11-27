"""Revisão humana dos candidatos locais rejeitados do lote 008."""
import json
from pathlib import Path
from nebli.kenhub.fallbacks_locais import validar

ROOT=Path.home()/"NEBLI-privado/kenhub/referencia-externa/lote-008"
CAT=ROOT/"catalogo-50.json"; REP=ROOT/"catalogo-50.fallbacks.json"
S={
("histology-of-lung","lung"):("Órgão par cujo parênquima realiza as trocas gasosas e se conecta à árvore brônquica.","txt:1"),
("kidney-nephron-and-juxtaglomerular-appartus","glomerular-capsular-space"):("Recebe o ultrafiltrado entre as camadas parietal e visceral da cápsula glomerular.","txt:4"),
("adrenal-histology","adrenal-medulla"):("Ocupa a porção central da suprarrenal e contém células cromafins secretoras de catecolaminas.","obj:2"),
("histology-of-stomach","circular-layer-of-muscular-coat-of-stomach"):("Contrai circunferencialmente a parede gástrica para misturar e propulsionar o conteúdo.","obj:4"),
("histology-of-stomach","longitudinal-layer-of-muscular-coat-of-stomach"):("Contrai ao longo do eixo do estômago e participa da propulsão do conteúdo.","obj:4"),
("liver-histology","rappaport-zone-ii"):("Situa-se entre as zonas periportal e centrolobular do ácino hepático.","txt:1"),
("lymph-node-histology","primary-follicle"):("Contém linfócitos B em repouso e não apresenta centro germinativo.","txt:2"),
("lymph-node-histology","secondary-follicle"):("Contém um centro germinativo formado após ativação antigênica de linfócitos B.","txt:2"),
("thymus-histology","hassall-s-corpuscles"):("Forma redemoinhos concêntricos de células epiteliorreticulares na medula do timo.","obj:2"),
("cornea-ciliary-body-histology","ciliary-muscle"):("Contrai para alterar a tensão zonular e ajustar a curvatura do cristalino durante a acomodação.","obj:3"),
("cornea-ciliary-body-histology","corneal-stroma"):("Ocupa a maior parte da espessura corneana entre a camada de Bowman e a membrana de Descemet.","obj:1"),
("cornea-ciliary-body-histology","corneal-surface-epithelium"):("Recobre externamente a córnea e protege sua superfície anterior.","obj:1"),
("cornea-ciliary-body-histology","corneal-endothelium"):("Reveste internamente a córnea e regula a hidratação do estroma.","obj:1"),
("cornea-ciliary-body-histology","bowman-s-layer"):("Separa o epitélio corneano anterior do estroma subjacente.","obj:1"),
("cornea-ciliary-body-histology","retinal-pigmented-epithelium"):("Recobre externamente a retina neural e sustenta os fotorreceptores.","obj:2"),
("histology-retina-layerscells","muller-cell"):("Estende-se por quase toda a espessura da retina e fornece suporte glial aos neurônios retinianos.","obj:2"),
("structural-organization-of-the-human-body","levels-of-organization"):("Ordena o corpo do nível químico ao organismo por complexidade crescente.","obj:5"),
("structural-organization-of-the-human-body","chemical-level-of-organization"):("Reúne átomos e moléculas que constituem a base dos níveis estruturais superiores.","cap:4821"),
("homeostasis-and-feedback-loops","negative-feedback-loops"):("Opõe-se ao desvio da variável regulada e a conduz de volta ao intervalo normal.","resumo:Feedback loops: types"),
("homeostasis-and-feedback-loops","positive-feedback-loops"):("Amplifica o desvio inicial até um evento terminal, como parto ou coagulação.","resumo:Feedback loops: examples"),
("introduction-to-cells","organelle"):("Executa uma função especializada dentro da célula.","obj:3"),
("introduction-to-cells","non-membranous-organelles"):("Executam funções celulares especializadas sem serem delimitadas por membrana.","obj:5"),
("introduction-to-cells","proteasome"):("Degrada proteínas danificadas ou marcadas para descarte no citoplasma e no núcleo.","obj:5"),
("transport-of-substances-through-the-cell-membranes","diffusion"):("Transporta partículas espontaneamente a favor do gradiente de concentração.","obj:7"),
("transport-of-substances-through-the-cell-membranes","osmosis"):("Transporta água através de uma membrana semipermeável em resposta ao gradiente osmótico.","obj:7"),
("cytoplasm-and-organelles","organelle"):("Executa uma função especializada no citoplasma e pode ou não ser delimitada por membrana.","obj:5"),
("cytoplasm-and-organelles","endomembrane-system"):("Modifica, classifica e direciona proteínas e lipídios aos seus destinos celulares.","obj:8"),
("the-cytoskeleton","intermediate-filament"):("Confere resistência mecânica à célula e ancora estruturas no citoplasma.","obj:6"),
("the-cytoskeleton","cellular-extensions"):("Projetam-se da superfície celular para ampliar a área ou produzir movimento.","obj:8"),
}
cat=json.loads(CAT.read_text());rep=json.loads(REP.read_text()); pending={(x['unit'],x['slug']) for x in rep['resultados'] if x['status']=='pendente'}
if pending!=set(S): raise SystemExit(f"divergência: faltam {pending-set(S)} sobram {set(S)-pending}")
for u in cat['units']:
 payload=json.loads((Path(u['source_dir'])/'itens.json').read_text()); items={x['slug']:x for x in payload['itens']}; current={x['structure']:x for x in u.get('written_cards',[])}
 for unit,slug in sorted(pending):
  if unit!=u['slug']:continue
  answer=items[slug].get('nome_pt') or items[slug].get('nome_en'); clue,key=S[(unit,slug)]; text=f"{{{{c1::{answer}}}}} — {clue}"
  if e:=validar(text,answer):raise SystemExit(f"{unit}/{slug}: {e}")
  current[slug]={"structure":slug,"text":text,"extra":f"[{key}]"}
 u['written_cards']=list(current.values())
for x in rep['resultados']:
 if (x['unit'],x['slug']) in pending:x.update(status='resolvido',metodo='curadoria_orquestrador',fonte=f"[{S[(x['unit'],x['slug'])][1]}]",erro='')
rep['resolvidos']=len(rep['resultados']);rep['pendentes']=0;rep['rejeitados_ollama']=[]
CAT.write_text(json.dumps(cat,ensure_ascii=False,indent=2)+'\n');REP.write_text(json.dumps(rep,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'curados':len(S),'pendentes':0}))
