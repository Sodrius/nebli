"""Ajustes editoriais finais, idempotentes, antes do lote no Anki."""
import json
from pathlib import Path

p = Path(__file__).with_name('propostas.json')
rows = json.loads(p.read_text())
by = {x['nid']: x for x in rows}

def put(nid, **fields):
    by[nid]['after'].update(fields)
    by[nid].setdefault('motivos', []).append('Revisão final de precisão e recuperação, 26/10/2026.') if 'Revisão final de precisão e recuperação, 26/10/2026.' not in by[nid].get('motivos', []) else None

for nid, indices in {1792786402034:[1], 1792659588801:[1], 1792624459224:[1,2], 1792695036313:[2], 1792786400257:[1]}.items():
    by[nid]['aposentar_indices'] = indices

put(1792166970267, Extra='Central tolerance acts while lymphocytes develop in thymus or bone marrow. Peripheral tolerance restrains mature self-reactive clones that escaped central tolerance, including clones recognizing self antigens also represented centrally.')
put(1792788315518, Text='In the class example of <b>transthyretin expression in hepatocytes</b>, {{c1::HNF1 and HNF3}} illustrate combinatorial control.')
put(1792240187569, Text='<div data-nebli-organizacao="true"><b>Examples of innate sensors by location</b>:<br>Cell surface and endosomes: {{c1::TLRs}}<br>Cytosol: {{c1::NLRs, RLRs and AIM2}}</div>', Extra='These are selected examples, not an exhaustive list. TLRs can be at the cell surface or in endosomes; NLRs, RLRs, AIM2 and cGAS are examples of cytosolic sensing pathways. AIM2 detects cytosolic double-stranded DNA and can assemble an inflammasome.')
put(1792786396836, Extra='During defense against phages, a surviving bacterium can acquire a fragment of invader DNA as a new spacer; plasmids and other mobile elements can also supply spacers. Transcription of the array produces guide RNAs for a later encounter. In type II systems, crRNA and tracrRNA guide Cas9 to a matching DNA target beside a suitable PAM.')
put(1792753628995, Text='<b>Influenza variants</b> able to infect the {{c1::lower}} airway may cause severe pneumonia; disease severity also depends on the host and other viral properties.')
put(1792756972610, Text='<div data-nebli-organizacao="true"><b>Rotavirus diarrhea</b> has two components:<br>NSP4 can increase Ca2+-linked Cl− secretion: {{c1::secretory}}<br>Injured enterocytes lose brush-border lactase activity: {{c1::osmotic}}</div>')
put(1792166970014, Extra='Autoimmunity reflects misdirected adaptive responses involving autoreactive T cells and/or antibodies, depending on the disease. Autoinflammatory disorders center on dysregulated innate pathways; inflammatory mechanisms can overlap in practice.')
put(1792166977992, Text='<b>Immunodeficiencies</b> are {{c1::primary}} when due to an inborn defect (inherited or de novo), and {{c1::secondary}} when caused by acquired conditions such as HIV infection, malnutrition or chemotherapy.')
put(1791630904844, Extra='In the yeast phase, outer α-glucan can mask underlying β-glucan from recognition by dectin-1. This is a recognition effect; the earlier β-glucanase claim was unsupported.')
put(1792786398632, Text='After a <b>Cas9 cut</b>, NHEJ can introduce {{c1::indels}}.<br>An out-of-frame coding change may cause {{c2::loss of function}}.')
put(1792753615215, Text='<b>Early viral containment</b> relies on {{c1::innate}} immunity.<br><b>Antigen-specific responses and memory</b> rely on {{c1::adaptive}} immunity.')
put(1792788315204, Text='An <b>enhancer</b> can act {{c1::far from its target promoter}}.<br>It can also act in either {{c1::orientation}}, if regulatory contacts are maintained.')
put(1792487516279, Text='<div data-nebli-organizacao="true"><b>B-cell maturation</b><br><u>Bone marrow</u><br>{{c1::Pro-B::P…}}: no complete μ chain or surface Ig<br>{{c1::Pre-B::P…}}: cytoplasmic μ and pre-BCR, no conventional light chain<br>{{c1::Immature B::I…}}: surface IgM, no IgD<br><u>Peripheral cells</u><br>{{c2::Mature naive B::M…}}: surface {{c3::IgM and IgD::I…}}<br>{{c2::Plasma cells::P…}}: antibody-secreting effectors<br>{{c2::Memory B cells::M…}}: persistent antigen-experienced B cells</div>')

p.write_text(json.dumps(rows, ensure_ascii=False, indent=2))
print('Ajustadas', len(rows), 'propostas; 5 decisões sobre índices órfãos')
