from pathlib import Path
import json
import nebli.semantica as s
R=Path(__file__).resolve().parent;s.IDX=R/'indice-acervos'
queries={
'CD40':'CD40 ligand CD40 antigen presenting cell B7 CD28 costimulation',
'Treg':'regulatory T cells interleukin 2 survival Foxp3',
'Th17':'TGF beta IL6 differentiation regulatory T cells Th17',
'Mediator':'Mediator complex activator RNA polymerase transcription',
'Bselection':'immature B cells central tolerance negative selection receptor editing',
'remodel':'ATP dependent chromatin remodeling nucleosome repositioning activator',
'giant':'Langhans foreign body giant cells nuclei arrangement',
'window':'therapeutic window minimum effective toxic concentration',
'clearance':'organ clearance extraction ratio blood flow',
'gut':'gut embryology septum transversum liver diaphragm',
'sinusoid':'continuous fenestrated discontinuous sinusoid capillaries',
'virion':'virus virion morphology capsid symmetry envelope size',
'productive':'virus susceptible permissive productive infection receptor',
'negativeRNA':'negative sense RNA virus nucleoprotein polymerase transcription',
'RNApolymerase':'RNA dependent RNA polymerase retrovirus reverse transcriptase',
'CRISPR':'CRISPR spacer phage immunity guide RNA Cas9 PAM',
'siRNA':'siRNA Dicer Argonaute RISC complementary RNA cleavage',
}
ix=s.Indice();out={}
for key,q in queries.items():
 rows=ix.buscar(q,k=8);out[key]={'consulta':q,'acervos':ix.acervos,'resultados':rows}
 print(key,len(rows),flush=True)
(R/'busca-revisao.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('Busca concluída em todos os acervos e NEBLI vivo.',flush=True)
