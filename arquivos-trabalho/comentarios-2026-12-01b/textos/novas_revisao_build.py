import json,re,sys
from pathlib import Path
P=Path(__file__).resolve().parents[1];sys.path.insert(0,str(P.parents[1]))
from nebli.revisao_feedback import texto,hash_campos,conferir
xs=json.loads((P/'textos/novas-propostas.json').read_text());ns={n['noteId']:{k:v['value'] for k,v in n['fields'].items()} for n in json.loads((P/'novas-notas.json').read_text())}
fix={
1793199689555:{'Extra':'Before budding, infected plasma membranes display viral fusion proteins<br>Those proteins can fuse neighboring cells, spreading infection without an extracellular virion<br><br>'},
1795111512474:{'Text':'In <u>serological indirect ELISA</u>, viral antigen captures patient immunoglobulin; the enzyme-labeled detection reagent is an {{c1::<b>anti-human antibody</b>}}','Extra':'It binds human immunoglobulin already attached to the plate<br>Its enzyme generates the signal after washing<br><br>'},
1795087764249:{'Text':'<u>Antibody-based detection of viral antigens</u>:<br><br>Fluorescent signal: {{c1::<b>immunofluorescence</b>}}<br>Enzyme-generated colored deposit: {{c1::<b>chromogenic immunohistochemistry</b>}}'},
}
# Remove punctuation that reads like a manufactured formula without sacrificing mechanism.
fix[1795111512474]['Text']='In <u>serological indirect ELISA</u>, viral antigen captures patient immunoglobulin, which is detected by an enzyme-labeled {{c1::<b>anti-human antibody</b>}}'
A={
1793199674583:[('patient’s antibodies against a virus','antigen detection','Antigen detection looks for a viral component, whereas the assay here measures the host antibody response.')],
1793199678680:[('antibodies block viral bridging of red cells','diffuse lattice','A lattice needs red-cell cross-linking by viral particles; blocking that linkage lets cells settle compactly.')],
1793199689555:[('fusion proteins displayed on infected cells','inclusion body','An inclusion is intracellular material; fusion of multiple whole cells creates one multinucleated syncytium.')],
1793199678183:[('Infects half of tissue cultures','LD50','LD50 counts lethal outcomes in animals, whereas this endpoint counts infected culture units.'),('Kills half of experimental animals','TCID50','TCID50 counts infected culture units rather than animal deaths at a dose endpoint.')],
1795088285236:[('direct immunofluorescence','secondary antibody','In the direct format the antigen-binding antibody itself carries the label; a labeled secondary is the indirect format.')],
1795111512474:[('patient immunoglobulin','anti-viral antibody','The patient anti-viral antibodies are already captured by viral antigen; the enzyme-linked reagent must recognize those human immunoglobulins.')],
1795087764249:[('Fluorescent signal','fluorescence in situ hybridization','The front limits detection to antibodies binding viral antigen, whereas hybridization uses a nucleic-acid probe.'),('Enzyme-generated colored deposit','immunofluorescence','Chromogenic immunohistochemistry develops a colored insoluble deposit, whereas immunofluorescence is read from emitted fluorescent light.')],
1795088284168:[('Viral protein','serology','In this contrast, antigen testing detects a viral component; serology detects patient antibodies rather than the viral protein.'),('Patient’s antiviral antibodies','antigen testing','Antigen tests seek a viral molecule, not the host immunoglobulin response listed on this line.')],
1793199687232:[('previously negative patient develops specific antibody bands','viral antigenemia','Antigenemia means circulating viral antigen; the blot here detects a new patient antibody response after prior negativity.')],
1795088284842:[('viral proteins bridge red cells','compact button','A button forms when cells are unbridged; cross-linked red cells instead spread out in a lattice.')],
1793199679508:[('a capture antibody retains the target','patient antibody','In the antigen sandwich format the captured analyte is antigen between two assay antibodies; patient-antibody detection is a different format.')],
}
reasons={1793199689555:'Explicita que as proteínas são exibidas na membrana celular antes do brotamento; célula-célula não depende da saída de um vírion extracelular. A versão anterior retidas nessa membrana podia confundir envelope do vírion com membrana celular.',1795111512474:'Original vivo confirma ELISA indireto sorológico e alvo anti-human antibody. Preserva o reagente específico em vez de mudar para antibodies genérico já escrito na pista.',1795087764249:'A histoquímica pode usar fluorescência em sentido amplo; chromogenic delimita a técnica por depósito colorido. Antibody-based na frente exclui FISH.'}
result=[]
for x in xs:
 nid=x['nid'];c=ns[nid]|x['fields']|fix.get(nid,{});c={k:c.get(k,'') for k in ['Text','Extra']}
 count=len(texto(' '.join(c.values())).split())
 resp=re.findall(r'\{\{c\d+::(.*?)(?:::.*?)?\}\}',c['Text'],re.S);assert len(resp)==len(A[nid])
 rf={'sha256':hash_campos(c),'lacunas':[dict(resposta=r,pista=p,alternativa=a,porque_nao=why) for r,(p,a,why) in zip(resp,A[nid])],'destaques':{k:[dict(trecho=texto(s),funcao='Destaca o nome ou padrão específico que o estudante deve recuperar: '+texto(s)) for s in re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>',v,re.I|re.S)] for k,v in c.items()},'clareza':'O contexto identifica o tipo de ensaio e seu alvo material sem depender da aula corrente; cada lacuna foi confrontada com técnica ou padrão vizinho. '+reasons.get(nid,x['diagnostico'])}
 errs=conferir(c,rf);assert not errs,(nid,errs)
 if count>45:print('LONGO',nid,count)
 result.append(dict(nid=nid,veredito='corrigir' if nid in fix else 'aprovado',correcoes=fix.get(nid,{}),evidencia=reasons.get(nid,'Frente e verso distinguem alvo, mecanismo e resultado; manter índices e figura anterior. A pista não requer recordar o contexto da aula.'),revisao_feedback=rf,palavras=count,figuras='não avaliadas por este revisor'))
(P/'textos/novas-revisao.json').write_text(json.dumps({'estado':'concluido_texto','escopo':'11 novas propostas; confrontadas com novas-notas.json; figuras não inspecionadas por este revisor','itens':result,'cobertura':{'hemaglutinacao':{'nid':1795088284842,'relacao':'Ligação cruzada de hemácias pelas partículas virais produz rede difusa.'},'inibicao_hemaglutinacao':{'nid':1793199678680,'relacao':'Anticorpos bloqueiam ligação cruzada, e hemácias sedimentam em botão.'},'decisao':'As duas relações têm frentes separadas no vivo e nas propostas; não há lacuna que exija criar nova nota para este pedido.'},'fontes':[{'url':'https://www.ncbi.nlm.nih.gov/books/NBK6591/','uso':'Proteínas de fusão são sintetizadas pela célula infectada, incorporadas à membrana celular e depois ao vírus em brotamento.'},{'url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC7150276/','uso':'Proteínas de envelope inseridas na membrana durante preparação do brotamento podem produzir sincícios.'},{'url':'https://www.fda.gov.tw/tc/includes/GetFile.ashx?cid=27266&id=f636694269817597469&type=2','uso':'Comparação ensaios HA/HI: rede versus botão.'},{'url':'https://www.atcc.org/-/media/resources/culture-guides/virology-guide.pdf','uso':'TCID50 como endpoint de infecção em 50% das unidades de cultura.'}]},ensure_ascii=False,indent=1))
print('11 textos revistos;',sum(x['veredito']=='corrigir' for x in result),'correções; schema sem falhas')
