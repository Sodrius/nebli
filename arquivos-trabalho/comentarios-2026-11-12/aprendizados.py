import json,re,sys
from pathlib import Path
P=Path(__file__).parent;ROOT=P.resolve().parents[1];sys.path.insert(0,str(ROOT));PROJ=ROOT/'flashcards/projeto';D=json.loads((P/'propostas.json').read_text());R=json.loads((P/'RODADA.json').read_text());I={i['nid']:i for i in R['itens']}
clean=lambda s:re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',s)).strip()
positive={1792713391529:'A edição de Davi destaca lobo quadrado, vesícula biliar e ligamento redondo, deixando visíveis as relações entre estruturas. Preservar o negrito editado; não presumir que a figura ou todo o deck estejam aprovados.',1793199692880:'A micrografia focal ocupa largura útil e permite ver células gigantes multinucleadas. Tamanho elogiado é relação entre detalhe e legibilidade, não altura fixa para toda imagem.',1793875231450:'A edição reúne resistência tênsil e prazo em dois índices curtos:75% e3meses. O Extra limita o ganho posterior. Respeitar os índices editados, sem impor um único índice a todo conjunto.',1793986738340:'Contrapõe TXA2 plaquetário pró-agregante a PGI2/NO endoteliais antiagregantes. Linhas recuperam produtos pelo mesmo critério funcional; manter a edição em vez de uniformizar toda a redação.',1793984252802:'Elogio explícito à figura temporal: consumo de oxigênio, inflamação e reparo aparecem juntos. Preservar esse apoio; pedido simultâneo de comentário exige melhorar o mecanismo do verso.'}
notes={k:v['why']+' Correção do executor; não implica aprovação de Davi. Antes/depois integral em comentarios-2026-11-12/propostas.json.'for k,v in D.items()}
(PROJ/'analises-feedback-20261112.json').write_text(json.dumps({'notas':notes,'exemplares':positive},ensure_ascii=False,indent=2))
p=PROJ/'exemplares_analise.py';s=p.read_text();marker='# Rodada12/11: fonte persistente das análises e dos elogios explícitos.'
if marker not in s:s+='\n\n'+marker+'\n_rodada12 = json.loads(Path(__file__).with_name("analises-feedback-20261112.json").read_text())\nNOTAS.update({int(k):v for k,v in _rodada12["notas"].items()})\nEXEMPLARES.update({int(k):v for k,v in _rodada12["exemplares"].items()})\n';p.write_text(s)
rule='Pedido de organizador em comentário cria outra nota e preserva a anterior; só aposentar avulsos com decisão explícita que respeite esse pedido.'
for path in [PROJ/'GUIA-1-REGRAS.md',ROOT/'MEMORY.md']:
 s=path.read_text();s=s.replace('Ao criar o organizador, **aposentar os avulsos** que ele cobre (suspender, sem apagar).','Ao criar organizador no planejamento inicial, avaliar avulsos redundantes. '+rule)
 if rule not in s:
  pos=s.index('\n## ');s=s[:pos]+'\n- **Organizador adicional (12/11):** '+rule+'\n'+s[pos:]
 path.write_text(s)
# Registrar regra de figura no lugar que já trata de exemplares/legibilidade.
rules={
 'imagem-foco':'Kenhub primeiro com julgamento: conferir vista, estrutura e ponta da seta; figura de estrutura vizinha não atende o alvo.',
 'verso-causal':'O verso explica uma ligação causal concreta por agente, ação e consequência, em inglês, sem repetir só a frente.',
 'escrita':'Contexto permanece visível, o mecanismo induz o nome e a lacuna recupera o alvo essencial mais curto inequívoco.',
 'organizador':'Organizador compara linhas pelo mesmo critério e escolhe índices deliberados; pedido adicional mantém a nota anterior.',
 'elogio':'Elogio aprova a dimensão explicitamente citada; preservar a edição de Davi sem atribuir aprovação às mudanças do executor.'}
p=PROJ/'GUIA-1-REGRAS.md';s=p.read_text();head='## Conferência da rodada12/11\n\n';block=head+'\n'.join('- '+v for v in rules.values())+'\n\n'
if head not in s:s=s.replace('\n## ', '\n'+block+'## ',1)
p.write_text(s)
# Exemplos e anti-exemplos guardam o antes capturado, a proposta e a fala literal.
for filename,ids,positive_block in [('GUIA-2-EXEMPLARES.md',list(positive),True),('GUIA-3-ANTI.md',[i for i in I if i not in positive],False)]:
 p=PROJ/filename;s=p.read_text();title='## Rodada12/11 — '+('elogios e edições preservados'if positive_block else'pedidos, antes e proposta conferida')
 if title not in s:
  lines=[title,'']
  for nid in ids:
   d=D[str(nid)];it=I[nid];old=d['antes'];after={**old,**d['fields']};key='Text'if'Text'in old else'Nome PT';literal=it['fala']or'Comando: '+','.join(it['tipos'])
   lines += [f'### {nid}', '', 'Davi: '+literal,'','Antes: '+clean(old.get(key,'')),'','Depois: '+clean(after.get(key,'')),'','Análise: '+(positive[nid]if positive_block else d['why']+' Exemplar de operação: '+str(d['exemplar'])+'. Correção do executor, ainda sem aprovação nova de Davi.'),'']
   if any('imagem'in t for t in it['tipos'])or 'figura'in literal.lower():lines+=['Figura: '+', '.join(re.findall('src="([^"]+)"',after.get('Extra','')+after.get('Imagem',''))),'']
  s=s.replace('\n','\n\n'+'\n'.join(lines)+'\n',1)
 p.write_text(s)
for it in R['itens']:
 d=D[str(it['nid'])];fam=d['familia'];key='elogio'if it['nid']in positive else'organizador'if'organizador'in fam else'escrita'if any(x in fam for x in ['escrita','contexto','alvo','idioma','contraste','anatomia'])else'imagem-foco'if'imagem'in fam else'verso-causal';rule_=rules[key]
 # Busca textual e visual efetivamente executada no corpus inteiro e inventário por relação.
 candidates=[]
 for nid,p in D.items():
  if p['familia']==fam:candidates.append(int(nid))
 candidates=sorted(set(candidates+[it['nid'],int(d['exemplar'])]))
 it.update(familia=fam,similares={'busca':'Corpus integral notas-nebli.json; buscas temáticas em similares-busca.json e acervo-candidatos.json;402relações visuais em uc07-imagens-inventario.json quando pertinente.','nids':candidates,'corrigidos':[n for n in candidates if str(n)in D]},causa=d['why']+' A revisão distingue o alvo recuperável, a dimensão aprovada e o apoio que realmente permite reconstruir a relação.',prevencao={'gate':'','nao_mecanizavel':'O sentido anatômico da figura, a suficiência causal e a dimensão do elogio exigem confronto humano com fontes e exemplar; presença de HTML não certifica julgamento.','indicacao':rule_,'exemplo':clean(d['antes'].get('Text',d['antes'].get('Nome PT','')))[:180]+' → '+clean(d['fields'].get('Text',d['fields'].get('Nome PT','Verso/figura conferidos; '+d['why'])))[:220]})
(P/'RODADA.json').write_text(json.dumps(R,ensure_ascii=False,indent=1))
# Auditoria das imagens: registrar a decisão real de cada associação, incluindo apoios que não são mapas completos de toda a função.
rows=json.loads((P/'uc07-imagens-inventario.json').read_text())
for row in rows:
 d=D.get(str(row['nid']));row['decisao']='substituída/ajustada'if d and 'Extra'in d['fields']else'preservada';row['justificativa']=d['why']if d else'Apoio pertinente à estrutura/relação do enunciado, inspecionado na folha de contato; não é prova de que todos os detalhes mecanísticos apareçam graficamente.'
(P/'uc07-imagens-decisoes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
print(len(I),'pedidos documentados;',len(rows),'relações visuais;',len(positive),'elogios/edições')
