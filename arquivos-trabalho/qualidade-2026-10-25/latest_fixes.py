import json,hashlib,re
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parent
original={n['noteId']:n for n in json.loads((R/'snapshot/notes.json').read_text())}
latest={n['noteId']:n for n in json.loads((R/'comentarios-atuais-20261026.json').read_text())}
latest.update({n['noteId']:n for n in json.loads((R/'preflight-notes-20261026.json').read_text())})
changes={c['nid']:c for c in json.loads((R/'correcoes-revisadas.json').read_text())}
def item(nid):
 n=latest.get(nid,original[nid]);fields={k:v['value'] for k,v in n['fields'].items()}
 if nid not in changes:changes[nid]={'nid':nid,'before':fields,'after':{},'motivos':[],'fontes':[],'comentario_resolvido':False,'revisao':'pendente','tabs':'pendente'}
 return changes[nid]
def fix(nid,text=None,extra=None,why='',resolved=True):
 c=item(nid)
 if text is not None:c['after']['Text']=text
 if extra is not None:c['after']['Extra']=extra
 c['motivos'].append(why);c['comentario_resolvido']=resolved or c['comentario_resolvido']
 c['fontes'].append('F-20261026-CODEX-01 e bibliografia específica na revisão.')
fix(1791625429033,'<b>Activated T cells</b> promote their own <b>clonal expansion</b> by secreting {{c1::IL-2}}.','IL-2 is a growth and survival signal for lymphocytes; activated T cells increase CD25, part of its high-affinity receptor. IL-12 instead comes mainly from antigen-presenting cells and favors Th1 differentiation and NK-cell IFN-γ production.',why='Diferencia IL-2 de IL-12 pelo produtor e pelo efeito discriminante, conforme pedido.')
fix(1791625422408,'<b>Dendritic cells and macrophages</b> promote <b>Th1 differentiation</b> and NK-cell IFN-γ production through {{c1::IL-12}}.','IL-12 links recognition by innate cells to a response useful against intracellular microbes. IL-2 chiefly supports lymphocyte expansion; NK cells can respond to both, so merely asking which cytokine activates NK does not distinguish their roles.',why='Corrige o outro lado do par IL-2/IL-12, sem alternativas binárias.')
fix(1791628675198,extra='These fungi are implanted through skin trauma and cause a chronic cutaneous or subcutaneous infection. In tissue, pigmented muriform cells provoke persistent granulomatous inflammation and fibrosis, contributing to slowly growing verrucous lesions. Muriform cells distinguish chromoblastomycosis from infections that retain pigmented hyphae in tissue.',why='Extra passa a explicar implantação, forma tecidual e lesão, em vez de enumerar gêneros.')
fix(1791629593971,extra='A follicle is the B-cell region of a secondary lymphoid organ. A primary follicle lacks a germinal center; after antigen stimulation, a secondary follicle contains a germinal center where B cells proliferate, mutate antibody genes and undergo selection. The initial T–B encounter occurs at the border with the T-cell zone, before some activated B cells seed that germinal center.<br><img src="a10fc17517aad74736e4bb8bd3204683.webp" style="width:100%;max-width:960px;height:auto;margin:18px auto 8px;display:block">',why='Distingue folículo, centro germinativo e local da primeira cooperação T–B.')
fix(1792487516279,'<div data-nebli-organizacao="true"><b>B-cell maturation</b><br><b>Bone marrow</b><br>Pro-B: {{c1::no complete μ chain::N…}}; no surface Ig<br>Pre-B: {{c1::cytoplasmic μ and pre-BCR::C…}}; no conventional light chain yet<br>Immature: {{c1::surface IgM::S…}}; no IgD<br><b>Peripheral cells</b><br>Mature naive: {{c2::surface IgM and IgD::S…}}<br>Plasma: {{c2::abundant cytoplasmic Ig::A…}}; antibody secretion<br>Memory: {{c2::surface BCR::S…}}; may retain IgM or be class-switched</div>','A productive heavy-chain rearrangement allows μ to pair with a surrogate light chain in the pre-BCR. Light-chain rearrangement then creates a complete IgM BCR. Mature naive B cells coexpress IgM and IgD by alternative RNA processing, not class-switch recombination. After antigen stimulation, activated clones can generate plasma cells or memory cells; those are alternative fates, not a required plasma-to-memory sequence.',why='Organizador detalhado solicitado, dividido em dois grupos reais; corrige precursor/pre-B e explica transições.')
c=item(1792487516279);c['add_tags']=['NEBLI::2026-uc03-imunologia-49-ativacao-celulas-b','NEBLI::2026-uc03-imunologia-17-reconhecimento-adaptativo','NEBLI::origem::Autoral'];cohort=[1792487516279,1791629587023,1791629587148,1791629587272,1791629587397,1791629587522,1791629587647];c['coorte_atomica']=cohort
for nid in cohort[1:]:
 c=item(nid);c['retirar_por_duplicacao']='organizador-maturacao-b-20261026';c['coorte_atomica']=cohort;c['motivos'].append('Pedido explícito de aposentar notas avulsas: conteúdo incorporado ao organizador 1792487516279, associado às aulas 17 e 49. Preservar história e marcas.');c['comentario_resolvido']=nid==1791629587148
fix(1792659588301,extra=item(1792659588301)['before']['Extra']+'<br><img src="langman-15-9.png" style="width:100%;max-width:1075px;height:auto;margin:18px auto 8px;display:block">',why='Acrescenta figura do livro, preservando a frente e o negrito editados por Davi.')
fix(1792659592302,extra='Neural crest cells migrate into the gut wall and form enteric neurons and glia. The surrounding smooth muscle and connective tissue instead arise from splanchnic mesoderm. The image shows a myenteric ganglion among the muscle layers, the mature structure produced by that migration.<br><img src="wl-auerbach.jpg" style="width:100%;max-width:560px;height:auto;margin:18px auto 8px;display:block">',why='Figura focal do plexo, com origem neural distinta do músculo adjacente.')
fix(1792659600805,'<b>Pancreas {{c1::divisum}}</b> results from failure of {{c2::ductal fusion}} between the dorsal and ventral pancreatic buds.','Normally, the duct systems connect after the buds come together. In pancreas divisum, much of the gland drains through the dorsal system and the minor papilla. The image shows normal development for comparison; the defect is failure of the ductal connection.<br><img src="langman-15-20.png" style="width:100%;max-width:1150px;height:auto;margin:18px auto 8px;display:block">',why='Figura de fusão normal como referência; retira mnemônico inventado e idade conflitante, preservando os dois irmãos.')
fix(1792659606977,'<div data-nebli-organizacao="true"><b>Hepatocyte ER functions</b>:<br>Rough ER: synthesis of {{c1::secreted plasma proteins}}<br>Smooth ER: drug modification that often increases {{c2::water solubility}}</div>','Secreted proteins enter the rough-ER–Golgi pathway and can be released toward the sinusoidal blood. Smooth-ER enzymes oxidize or conjugate many lipophilic compounds, facilitating export into blood or bile and subsequent excretion. Biotransformation is not always detoxification: some metabolites are more reactive than their precursors.',why='Recupera relação funcional com secreção e excreção, em vez de dois exemplos triviais.')
fix(1792695034865,extra=item(1792695034865)['before']['Extra']+'<br><img src="nebli-baltimore-iv-p68-20261026.jpeg" style="width:100%;max-width:600px;height:auto;margin:18px auto 8px;display:block">',why='Acrescenta diagrama focal da própria aula, conectando RNA positivo, molde negativo e síntese de RNA positivo.')
# Rever toda a família de imagens da BC10: aumentar só até resolução disponível e dar espaço.
media=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
for nid,n in original.items():
 if not any('2026-uc08-biocel-10-' in t for t in n['tags']) or any(t.startswith('NEBLI::retirado::') for t in n['tags']):continue
 c=item(nid);value=c['after'].get('Extra',c['before'].get('Extra',''))
 def layout(m):
  tag=m[0];src=re.search(r'src="([^"]+)"',tag)
  if not src:return tag
  path=R/'media'/src[1]
  if not path.exists():path=media/src[1]
  try:
   with Image.open(path) as im:w=im.width
  except Exception:return tag
  tag=re.sub(r'\s+(?:width|height|style)="[^"]*"','',tag)
  return tag[:-1]+f' style="width:100%;max-width:{min(w,1150)}px;height:auto;margin:18px auto 8px;display:block">'
 new=re.sub(r'<img\b[^>]*>',layout,value)
 if new!=value:c['after']['Extra']=new;c['motivos'].append('Família BC10: imagem responsiva limitada pela resolução nativa, com 18px de espaço superior.')
 if nid in (1792659587475,1792659591802,1792659597673):c['comentario_resolvido']=True
# Rebase apenas de campos não conflitantes; preservar edições novas do usuário.
conflicts=[]
for nid,c in list(changes.items()):
 if not c['after'] and not c.get('retirar_por_duplicacao') and not c.get('add_tags'):del changes[nid];continue
 n=latest.get(nid,original[nid]);now={k:v['value'] for k,v in n['fields'].items()}
 touched=set(c['after'])-{'NEBLI_Comentario'}
 changed={k for k in now if now[k]!=c['before'].get(k)}
 if changed&touched:conflicts.append({'nid':nid,'campos':sorted(changed&touched)})
 else:c['before']=now
 c['before_sha256']=hashlib.sha256(json.dumps(c['before'],sort_keys=True,ensure_ascii=False).encode()).hexdigest()
(R/'conflitos-preparacao.json').write_text(json.dumps(conflicts,ensure_ascii=False,indent=2))
(R/'correcoes-atualizadas.json').write_text(json.dumps(list(changes.values()),ensure_ascii=False,indent=2));print(len(changes),'notas propostas;',len(conflicts),'conflitos de campos; coleção intacta.')
