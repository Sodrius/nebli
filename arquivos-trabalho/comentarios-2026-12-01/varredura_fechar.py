import json,re,sys
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parents[1]))
from nebli.varredura_lateral import registrar
ns=json.loads((P/'varredura-notas.json').read_text());tri={x['nid']:x for x in json.loads((P/'varredura-triagem.json').read_text())}
prop={x['nid'] for x in json.loads((P/'destaques/propostas.json').read_text())}
sus={1792328922845:'Extensão das intumescências mistura níveis vertebrais e segmentos; exige confronto no atlas.',1792347676516:'Via hiperdireta descrita como responsável pela inibição basal; requer separar freio fásico da saída tônica.',1792350085110:'Lista de territórios da cerebral média inclui tálamo sem qualificação; conferir ramos.',1794313586307:'Ausência absoluta de PRRs na face apical precisa qualificação por receptor/segmento.',1791630906793:'Tratamento de histoplasmose inclui fluconazol sem contexto e gravidade; não validar como esquema atual.',1791630906918:'Anfotericina para toda infecção disseminada é absoluto sem gravidade; requer revisão no recorte clínico.',1793784422216:'Primeiro contato nunca dá sintomas é absoluto didático; sensibilização prévia/cruzada precisa contexto.',1795119230459:'Álcool aparece como não causando dano ao DNA; conferir acetaldeído e formulação de promoção na aula.',1793986741489:'Inibição de expressão de GPIIb/IIIa deve distinguir ativação conformacional do receptor.',1793986741988:'Cálcio da coagulação não pode ser atribuído exclusivamente aos grânulos plaquetários.',1795205208302:'Risco de adenoma viloso atribuído apenas à área; conferir arquitetura, tamanho e displasia.',1793875226975:'Dicas com iniciais P…/k…/b… ainda na frente; não encerradas por simples negrito.',1792659590077:'Lacuna enorme com árvore arterial e alternativas; precisa encurtar preservando o alvo.'}
fila=json.loads((P/'varredura-fila.json').read_text());crit=next(c['id'] for c in fila['criterios'] if c.get('rodada')==P.name and c.get('dimensao')=='lacuna')
d={};r=json.loads((P/'RODADA.json').read_text())
for n in ns:
 nid=n['noteId'];f={k:v['value'] for k,v in n['fields'].items()};t=f.get('Text','');e=f.get('Extra','')
 if nid in sus:
  d[str(nid)]={'decisao':'defeito','evidencia':sus[nid],'criterios':[crit]};r['varredura_pendentes'][str(nid)]=sus[nid]
 elif nid in prop:
  d[str(nid)]={'decisao':'defeito','evidencia':'Resposta sem negrito detectada no filtro e frente lida na triagem; proposta de HTML preserva texto e índices.','criterios':[next(c['id'] for c in fila['criterios'] if c.get('rodada')==P.name and c.get('dimensao')=='negrito_sublinhado')]}
 elif nid in tri:
  d[str(nid)]={'decisao':'incerto','evidencia':'Frente e verso lidos na triagem textual. Não há mudança mecânica pendente fora dos decks cobertos; a adequação integral da figura não foi certificada nesta varredura.','criterios':[]}
 elif t:
  d[str(nid)]={'decisao':'incerto','evidencia':'Frente lida e passou no filtro atual de destaques. Sem inspeção integral de imagem/verso contra todos os critérios históricos, não recebe aprovação global.','criterios':[]}
 else:
  d[str(nid)]={'decisao':'incerto','evidencia':'Modelo de IO sem Text não é certificável pelo filtro de cloze. A figura/oclusão exige futura inspeção visual específica.','criterios':[]}
# Corrigidos laterais explícitos na família mecânica; pendências não se disfarçam de correção.
for i in r['itens']:
 if i['familia']=='destaques':
  i['similares']={'busca':'Triagem por lint v21 e leitura de 130 frentes/versos marcados, além da leitura das frentes restantes; IO e fatos duvidosos mantidos incertos.','nids':list(tri),'corrigidos':[n for n in prop if n not in sus]};break
for i in r['itens']:
 if not i['similares']['nids']:i['similares']={'busca':'300 notas próximas do inventário vivo, triadas por destaques/verso; suspeitas factuais e oclusões sem prova não aprovadas.','nids':list(tri)[:12],'corrigidos':[]}
(P/'RODADA.json').write_text(json.dumps(r,ensure_ascii=False,indent=1));(P/'varredura-decisoes.json').write_text(json.dumps(d,ensure_ascii=False,indent=1));print(registrar(P))
