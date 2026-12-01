import json,re,html
from pathlib import Path
from nebli.lint_cards import CLOZE,check_v21_destaques,plain
P=Path(__file__).parent;inv=json.loads((P/'inventario-extra.json').read_text());ns={n['noteId']:n for n in inv['notes']};cs={c['cardId']:c for c in inv['cards']};likes={x['card']:x for x in json.loads((P/'gosteis.json').read_text())}
custom={1794421452180:[('<b>giro do cíngulo</b>','giro do cíngulo'),('Hipocampo, amígdala','<u>Hipocampo</u>, <u>amígdala</u>')],1795088287971:[('<b>renal tumor</b>','<u>renal tumor</u>'),('blood vessels, smooth muscle and adipose tissue','<u>blood vessels</u>, <u>smooth muscle</u> and <u>adipose tissue</u>')],1794420119353:[('classified as benign or malignant','<u>classified as benign or malignant</u>')],1794420124327:[('Abnormal growth','<u>Abnormal growth</u>')],1794420136631:[('spread is characteristic','<u>spread</u> is characteristic')],1794420146803:[('<i>Helicobacter pylori</i>','<u><i>Helicobacter pylori</i></u>')]}
props=[];changes={}
for nid,n in ns.items():
 t=n['fields'].get('Text',{}).get('value','');out=t
 if t and (check_v21_destaques(t) or nid in custom):
  def bold(m):
   a=m.group(2);before=out[:m.start()];external=len(re.findall(r'<(?:b|strong)\b[^>]*>',before,re.I))>len(re.findall(r'</(?:b|strong)>',before,re.I))
   if external or re.search(r'<(?:b|strong)\b',a,re.I):return m.group(0)
   return m.group(0).replace(a,'<b>'+re.sub(r'</?(?:u|strong)\b[^>]*>','',a,flags=re.I)+'</b>',1)
  out=CLOZE.sub(bold,out)
  for a,b in custom.get(nid,[]):out=out.replace(a,b)
 if out!=t:
  assert html.unescape(re.sub(r'<[^>]*>','',out)).split()==html.unescape(re.sub(r'<[^>]*>','',t)).split()
  changes[nid]=out;props.append({'nid':nid,'campos':{'Text':out},'antes_campos':{'Text':t},'reescrito':False,'modelo':{'tipo':'T4','nid':'1793784423639'},'evidencia':'Resposta recuperada em negrito; contexto/pista visível preservada'+('; seleção específica nos trechos '+', '.join(plain(b) for _,b in custom[nid])+'.' if nid in custom else '. Ajuste só de HTML; texto, dicas e índices idênticos.')})
res={}
for did,d in inv['decks'].items():
 vals={}
 for cid in d['cards']:
  n=ns[cs[cid]['note']];t=changes.get(n['noteId'],n['fields'].get('Text',{}).get('value',''));visible=CLOZE.sub('[...]',t);h=[plain(x) for x in re.findall(r'<(?:b|u)\b[^>]*>(.*?)</(?:b|u)>',visible,re.S|re.I)]
  vals[str(cid)]={'veredito':'corrigido' if n['noteId'] in changes else 'bom','evidencia':('Pista visível: '+' / '.join(h)[:120]+'; respostas: '+', '.join(plain(m.group(2)) for m in CLOZE.finditer(t))[:100]+'.') if t else 'Modelo visual sem Text: negrito de resposta textual não se aplica. Preservado sem transformação cega do IO.','metodo':'triagem mecânica e leitura dos sinalizados de destaques, não auditoria factual integral'}
 res[did]={**d,'exemplares':[cid for cid in d['cards'] if cid in likes],'eventos_exemplares':[likes[cid] for cid in d['cards'] if cid in likes],'avaliados':vals}
(P/'propostas-extra.json').write_text(json.dumps(props,ensure_ascii=False,indent=1));(P/'decks-avaliados-extra.json').write_text(json.dumps(res,ensure_ascii=False,indent=1))
print(len(props),'propostas;',sum(len(x['avaliados']) for x in res.values()),'cards')
