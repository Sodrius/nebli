"""Ajustes após leitura de fontes/figuras e auditoria estrutural. Ainda sem escrita no Anki."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parent
notes={n['noteId']:n for n in json.loads((R/'snapshot/notes.json').read_text())}
changes={c['nid']:c for c in json.loads((R/'correcoes-com-midia.json').read_text())}
def item(nid):
 if nid not in changes:
  fields={k:v['value'] for k,v in notes[nid]['fields'].items()}
  changes[nid]={'nid':nid,'before':fields,'after':{},'before_sha256':hashlib.sha256(json.dumps(fields,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'motivos':[],'fontes':[],'comentario_resolvido':False,'revisao':'pendente','tabs':'pendente'}
 return changes[nid]
c=item(1791625430082);c['after']['Extra']+='<br><img src="nebli-cd40-macrofago-abbas-20261026.jpeg" style="width:100%;max-width:960px;height:auto">';c['fontes'].append('Abbas Básica fig.6-4 p.123 (PDF p.125), imagem incorporada vista.');c['comentario_resolvido']=True
c=item(1791716425502);c['after']['Extra']+='<br><b>Langhans-type</b><br><img src="171e57d74985ce1440f8bf44f11dca1e.webp" style="width:100%;max-width:800px;height:auto"><br><b>Foreign-body-type</b><br><img src="nebli-giant-foreign-webpath-infl016.jpg" style="width:100%;max-width:504px;height:auto">';c['fontes'].append('WebPath INFL056 / jpeg1/INFL016.jpg, vista: célula gigante na parte superior esquerda, núcleos dispersos junto a vegetal aspirado.');c['comentario_resolvido']=True
# Restaura cobertura perdida por referências a notas apagadas, sem ressuscitar a aula 61 antiga.
source_notes={n['noteId']:n for n in json.loads((R/'fontes-anking-lacunas-p1.json').read_text())}
source_map={1791984890453:1489970693302,1791984890700:1520301328706,1791984890952:1520301453074,1791984891204:1487117310594,1791984891454:1487117314403,1791984891827:1487117308213}
requests={}
for row in json.loads((R/'p1-auditoria-estrutural.json').read_text()):
 plan=json.loads((Path(row['run'])/'plan-aplicado.json').read_text())
 for old in row['notas_ausentes_snapshot']:
  src=source_map[old];shared=plan['compartilhados'][str(old)];req=requests.setdefault(src,{'source_nid':src,'old_nid':old,'associacoes':[]})
  req['associacoes'].append({'lesson':row['lesson'],'run':row['run'],'order':shared['order'],'ordem_tag':shared['ordem_tag'],'bloco':shared['bloco'],'alvo':shared['alvo'],'evid':shared['evid'],'cor':shared['cor']})
for src,req in requests.items():
 n=source_notes[src];req['source_fields']={k:v['value'] for k,v in n['fields'].items()};req['source_tags']=n['tags'];req['model']='NEBLI AnKing independente - v3';req['reason']='O recibo aponta para nota apagada; reusar AnKing original em nova cópia P1, compartilhada entre aulas afetadas, sem recriar o deck 61 antigo.'
# Originais preservados; correções científicas explicitadas somente nas cópias.
requests[1489970693302]['extra_correcao']='Type I interferons induce an antiviral state in neighboring cells, increasing mechanisms that inhibit translation and degrade RNA. This limits viral replication before those cells are infected.'
requests[1520301453074]['extra_correcao']='More MHC I improves viral-peptide presentation to CD8+ T cells. Type I interferons also enhance NK activity through separate signals; MHC I itself normally supplies an inhibitory signal to NK cells.'
requests[1487117308213]['extra_correcao']='Perforin helps deliver granzymes to the target cell. Granzymes trigger caspase pathways, causing apoptosis after the balance of activating and inhibitory NK signals favors killing.'
requests[1520301328706]['extra_correcao']='Interferon signaling induces antiviral proteins. PKR can inhibit translation initiation, while the OAS–RNase L pathway promotes RNA degradation; these responses make the cell less permissive to viral replication.'
(R/'lacunas-p1-propostas.json').write_text(json.dumps(list(requests.values()),ensure_ascii=False,indent=2))
# Corrige a mesma generalização encontrada no Extra AnKing: não é “em toda célula”.
c=item(1791625430332);c['after']['Text']=c['before']['Text'].replace('on all cells','by antigen-presenting cells');c['motivos'].append('Restringe afirmação de aumento de MHC II: a versão anterior dizia all cells.');c['fontes'].append('Abbas Básica, ativação de macrófagos e apresentação por MHC II.')
# Ciência: AIM2 é sensor citosólico; a frase antiga estava errada.
c=item(1792240187569);c['after']['Text']='<div data-nebli-organizacao="true"><b>Innate sensors by location</b>:<br>Cell surface and endosomes: {{c1::TLRs}}<br>Cytosol: {{c1::NLRs, RLRs and AIM2}}</div>';c['after']['Extra']='TLRs monitor extracellular or endosomal material, whereas cytosolic receptors detect material inside the cell. AIM2 recognizes double-stranded DNA in the cytosol and can assemble an inflammasome; it is not a nuclear sensor.';c['motivos'].append('Corrige localização de AIM2 e recupera organização espacial real, não palavra genérica cytoplasm.');c['fontes'].append('Abbas cap.2 + fonte primária de AIM2 a ser registrada na revisão independente.')
# Pedido explícito de juntar as referências por nível num organizador, com índices separados.
nid=1792328914296;c=item(nid)
c['after']['Text']='<div data-nebli-organizacao="true"><b>Níveis da medula em corte</b>:<br>Corno lateral simpático evidente: {{c1::T1 a L2}}<br>Intumescência cervical: {{c2::C5 a T1}}<br>Intumescência lombossacral: {{c2::L2 a S2}}</div>'
c['after']['Extra']='O corno lateral simpático ajuda a reconhecer segmentos toracolombares. Nas intumescências, o corno anterior é volumoso por reunir os motoneurônios dos membros. Os limites apresentados seguem os cards AnKing da aula; a extensão descrita das intumescências pode variar entre referências.<br><img src="393da414ecb28c7a423c83bfa7a1ccea.jpg" style="width:100%;max-width:960px;height:auto">'
c['motivos'].append('Agrupa três pistas no mesmo organizador, com índices separados conforme pedido explícito; dois cards anteriores ficam arquivados, sem apagar histórico.')
c['fontes'].append('Cópias AnKing 1792328913378 e 1792328916159: limites já presentes; organização explicitamente pedida em 1792328914296.')
c['comentario_resolvido']=True;c['coorte_atomica']=[1792328914296,1792328913378,1792328916159]
for nid in (1792328913378,1792328916159):
 c=item(nid);c['retirar_por_duplicacao']='organizador-medula-20261026';c['coorte_atomica']=[1792328914296,1792328913378,1792328916159];c['motivos'].append('Conteúdo incorporado ao organizador solicitado, nota 1792328914296; suspender/etiquetar retirada, preservando IDs, bandeiras, comentários e revisões.')
# Comentários positivos não são alterações para instalar; permanecem evidência no guia.
# Todos os campos preservados fora das chaves after.
(R/'correcoes-finais-candidatas.json').write_text(json.dumps(list(changes.values()),ensure_ascii=False,indent=2))
print(len(changes),'notas existentes +',len(requests),'cópias AnKing para lacunas demonstradas; ainda aguardam revisão/render/Tabs.')
