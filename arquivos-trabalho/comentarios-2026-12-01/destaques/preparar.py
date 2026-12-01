import json,re,hashlib,html
from pathlib import Path
from nebli.lint_cards import CLOZE,check_v21_destaques,plain
P=Path(__file__).parent
inv=json.loads((P/'inventario.json').read_text()); ns={n['noteId']:n for n in inv['notes']}; r=json.loads((P.parent/'RODADA.json').read_text())
custom={
1790981518578:[('<b>lower esophagus</b>','<u>lower esophagus</u>')],
1792083501161:[('<b>B-1 cells</b>','<u>B-1 cells</u>'),('T-independent antigens','<u>T-independent antigens</u>')],
1792350080385:[('artéria cerebral anterior','artéria cerebral <b>anterior</b>')],
1792350086885:[('sistema vertebrobasilar','sistema <u>vertebrobasilar</u>')],
1792695021541:[('<b>CAR</b>','CAR'),('nuclear pore','<u>nuclear pore</u>')],
1792697327853:[('<b>glossofaríngeo (IX)</b>','<u>glossofaríngeo (IX)</u>')],
1793984247575:[('<b>FGF-2</b>','<u>FGF-2</u>'),('endothelial-cell proliferation and migration','<u>endothelial-cell proliferation</u> and migration')],
1794245991991:[('<b>lesão cerebelar</b> lateral','lesão cerebelar <u>lateral</u>')],
1794520560246:[('gastric mucosa','<u>gastric mucosa</u>'),('acid secretion','<b>acid</b> secretion'),('bicarbonate secretion','<b>bicarbonate</b> secretion')],
1794790684914:[('1/3 <b>posterior da&nbsp;língua</b>','1/3 <b>posterior</b> da língua')],
1794828443149:[('<b>Transmitter and receptor</b>','<u>Transmitter and receptor</u>')],
1795119237606:[('AML, CML and <b>papillary thyroid carcinoma</b>','<u>AML, CML</u> and <u>papillary thyroid carcinoma</u>'),('breaks DNA strands','<u>breaks DNA strands</u>')],
1795185236202:[('one intact allele','<u>one intact allele</u>')],
1795688936636:[('reduz o peristaltismo e a secreção','<u>reduz o peristaltismo e a secreção</u>')],
1795688940382:[('<u>dor</u> do <b>estômago</b>','<u>dor do estômago</u>'),('T6–T9','<b>T6–T9</b>')],
1795859798781:[('Simpático, colo ascendente e transverso:','Simpático, colo <u>ascendente e transverso</u>:'),('Simpático, colo descendente e sigmoide:','Simpático, colo <u>descendente e sigmoide</u>:'),('Parassimpático, colo ascendente e transverso:','Parassimpático, colo <u>ascendente e transverso</u>:'),('Parassimpático, colo descendente e sigmoide:','Parassimpático, colo <u>descendente e sigmoide</u>:')],
1795859800080:[('<b>plexo celíaco</b>','plexo celíaco'),('sem sinapse','<u>sem sinapse</u>')],
1790981519128:[('portal vein','<u>portal vein</u>')],1790981525201:[('watershed region','<u>watershed region</u>')],1791023256867:[('locally by ECL-cell','<u>locally</u> by ECL-cell'),('hormonally by G-cell','<u>hormonally</u> by G-cell')],1792695022916:[('HIV','<u>HIV</u>')],1793984244203:[('stem cells','<u>stem cells</u>')],1793984244646:[('stem cells','<u>stem cells</u>')],1793984245050:[('stem cells','<u>stem cells</u>')],1794500223206:[('duct lumen negative','<u>duct lumen negative</u>'),('through the tight junctions','<u>through the tight junctions</u>')],1794500231434:[('blocks ileal bile acid reabsorption','<u>blocks ileal bile acid reabsorption</u>')],1794828453501:[('nervous system','<u>nervous system</u>')],1794828453854:[('nervous system','<u>nervous system</u>')]
}
suspicious={1792328922845,1792347676516,1792350085110,1794313586307,1791630906793,1791630906918,1793784422216}
original_nids=set(ns)
lateral=json.loads((P.parent/'varredura-notas.json').read_text())
for n in lateral:
 if n['noteId'] not in suspicious: ns.setdefault(n['noteId'],n)
custom[1790980914355]=[('GI tract','<u>GI tract</u>')]
custom[1793199675757]=[('multiply only inside living cells','<u>multiply only inside living cells</u>')]
props=[]; changes={}
for nid,n in ns.items():
 t=n['fields'].get('Text',{}).get('value',''); out=t
 if t and (check_v21_destaques(t) or nid in custom):
  def bold(m):
   a=m.group(2)
   before=out[:m.start()]
   external_b=len(re.findall(r'<(?:b|strong)\b[^>]*>',before,re.I))>len(re.findall(r'</(?:b|strong)>',before,re.I))
   if not external_b and not re.search(r'<(?:b|strong)\b',a,re.I):
    value=re.sub(r'</?(?:u|strong)\b[^>]*>','',a,flags=re.I)
    return m.group(0).replace(a,'<b>'+value+'</b>',1)
   return m.group(0)
  out=CLOZE.sub(bold,out)
  for a,b in custom.get(nid,[]): out=out.replace(a,b)
 if out!=t:
  assert html.unescape(re.sub(r"<[^>]*>","",out)).split()==html.unescape(re.sub(r"<[^>]*>","",t)).split(),(nid,plain(t),plain(out))
  # Lint may flag bold inherited from an outer HTML tag; preserve effective original emphasis.
  changes[nid]=out
  props.append({'nid':nid,'campos':{'Text':out},'antes_campos':{'Text':t},'reescrito':False,'lateral':nid not in original_nids,'modelo':{'tipo':'T4','nid':'1793784423639'},'evidencia':'Resposta recebe negrito dentro de cada lacuna; a pista visível conserva o destaque original'+(' e os qualificadores foram discriminados pela seleção específica de trechos.' if nid in custom else '. Conteúdo, índices e texto preservados.'),'lint_antes':check_v21_destaques(t),'lint_depois':check_v21_destaques(out)})
liked=json.loads((P/'gosteis.json').read_text()); gostados={e['card']:e for e in liked}; cs={c['cardId']:c for c in inv['cards']}
result={}
for did,d in inv['decks'].items():
 vals={}
 for cid in d['cards']:
  c=cs[cid]; n=ns[c['note']]; t=changes.get(c['note'],n['fields'].get('Text',{}).get('value',''))
  if t:
   visible=CLOZE.sub('[...]',t); dest=re.findall(r'<(?:b|u)\b[^>]*>(.*?)</(?:b|u)>',visible,re.S|re.I)
   evidence='Pista visível: '+(' / '.join(plain(x) for x in dest)[:130] or 'figura/campo próprio do modelo')+'; respostas: '+', '.join(plain(m.group(2)) for m in CLOZE.finditer(t))[:130]+'.'
  else: evidence='Modelo visual '+n['modelName']+': destaque textual da resposta não se aplica; nome/figura preservados, sem reescrita indiscriminada de IO.'
  vals[str(cid)]={'veredito':'corrigido' if c['note'] in changes else 'bom','evidencia':evidence,'metodo':'triagem lint + leitura dos sinalizados; IO preservado'}
 result[did]={**d,'exemplares':[x for x in d['cards'] if x in gostados],'eventos_exemplares':[gostados[x] for x in d['cards'] if x in gostados],'avaliados':vals}
(P/'propostas.json').write_text(json.dumps(props,ensure_ascii=False,indent=1)); (P/'decks-avaliados.json').write_text(json.dumps(result,ensure_ascii=False,indent=1))
print(len(props),'propostas;',sum(len(x['avaliados']) for x in result.values()),'cards avaliados;',sum(not x['exemplares'] for x in result.values()),'decks sem X real')
