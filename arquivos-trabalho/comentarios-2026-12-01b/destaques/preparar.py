"""Propostas fora do Anki; texto e índices são invariantes."""
import json,re,html
from pathlib import Path
from nebli.lint_cards import CLOZE,plain,check_v21_destaques
P=Path(__file__).parent
inv=json.loads((P/'inventario.json').read_text()); ns={n['noteId']:n for n in inv['notes']}; cs={c['cardId']:c for c in inv['cards']}
likes={x['card']:x for x in json.loads((P/'gosteis.json').read_text())}
# Seleções específicas após leitura das frentes, não descoberta por qualquer palavra.
custom={
1793875233025:[('<b>Persistent injury</b>','<u>Persistent injury</u>'),('raise collagen synthesis','<u>raise collagen synthesis</u>'),('lower the activity','<u>lower the activity</u>')],
1792340182034:[('<b>colículo <u>superior</u> integra informação espacial visual</b>','colículo <b>superior</b> integra informação <u>espacial visual</u>')],
1792339391264:[('<b>nervos oculomotor (III) e troclear (IV)</b>','nervos <u>oculomotor (III)</u> e <u>troclear (IV)</u>')],
1792339410815:[('<b>nervos oftálmico (V1) e maxilar (V2)</b>','nervos <u>oftálmico (V1)</u> e <u>maxilar (V2)</u>')],
1792341532282:[('<b>nervos nasopalatino e palatinos maior e menores</b>','nervos <u>nasopalatino</u> e <u>palatinos maior e menores</u>')],
1792343136652:[('<b>ramos cardíacos cervicais superiores e inferiores</b>','ramos <u>cardíacos cervicais</u> superiores e inferiores')],
1792350116385:[('<b>artérias temporais <u>anterior</u> <u>inferior</u> e <u>posterior</u> <u>inferior</u></b>','artérias temporais <u>anterior inferior</u> e <u>posterior inferior</u>')],
1794421451630:[('<u>ADH e ocitocina</u>','<u>ADH e ocitocina</u>'),('produzidos em neurônios do hipotálamo','produzidos em <u>neurônios do hipotálamo</u>')],
1792345302422:[('<u>quatro partes principais</u>','quatro partes principais'),('do diencéfalo','do <u>diencéfalo</u>')],
1792345304372:[('<u>partes principais</u>','partes principais'),('polos anterior','polos <u>anterior</u>')],
1792345305074:[('<u>diencéfalo ocupa</u>','<u>diencéfalo</u> ocupa')],
1792345311296:[('<u>maior divisão</u>','maior divisão'),('do subtálamo','do <u>subtálamo</u>')],
1792345311950:[('<u>função</u>','função'),('do subtálamo','do <u>subtálamo</u>')],
1792345644771:[('<u>características externas</u>','características externas'),('do tálamo','do <u>tálamo</u>')],
1792345971547:[('<u>Além</u>','Além'),('núcleos intralaminares','núcleos <u>intralaminares</u>')],
1792345974323:[('<u>massa</u>','massa'),('branca em Y','branca <u>em Y</u>')],
1792345976446:[('<u>figura</u>','figura'),('grupo anterior','grupo <u>anterior</u>')],
1792345978546:[('<u>figura</u>','figura'),('grupo lateral','grupo <u>lateral</u>')],
1792345988143:[('<u>figura</u>','figura'),('núcleos intralaminares','núcleos <u>intralaminares</u>')],
1792345991347:[('<u>figura</u>','figura'),('núcleo reticular','núcleo <u>reticular</u>')],
1792345993095:[('<u>figura</u>','figura'),('grupo medial','grupo <u>medial</u>')],
1792345991044:[('<u>núcleo reticular envolve cada tálamo lateral</u>','<u>núcleo reticular</u> envolve cada tálamo lateral')],
1792346370617:[('<u>Logo atrás</u>','Logo atrás'),('área pré-óptica','<u>área pré-óptica</u>')],
1792346378394:[('<u>Depois</u>','Depois'),('área anterior','<u>área anterior</u>')],
1792346396268:[('<u>hipotálamo pesa só cerca</u>','<u>hipotálamo</u> pesa só cerca')],
1792346396868:[('<u>corpos</u>','corpos'),('neurônios do hipotálamo','<u>neurônios do hipotálamo</u>')],
1792346397167:[('<u>hipotálamo pode</u>','<u>hipotálamo</u> pode')],
1792346782870:[('<u>hipófise pesa só cerca</u>','<u>hipófise</u> pesa só cerca')],
1792346787268:[('<u>adeno-hipófise (lobo</u> anterior)','<u>adeno-hipófise</u> (lobo anterior)')],
1792346787567:[('<u>adeno-hipófise secreta</u>','<u>adeno-hipófise</u> secreta')],
1792346796593:[('<u>neuro-hipófise não</u>','<u>neuro-hipófise</u> não')],
1792346796894:[('<u>neuro-hipófise (lobo</u> posterior)','<u>neuro-hipófise</u> (lobo posterior)')],
1792346797194:[('<u>neuro-hipófise libera</u>','<u>neuro-hipófise</u> libera')],
1792346810572:[('<u>Ramos</u>','Ramos'),('artéria hipofisária superior','<u>artéria hipofisária superior</u>')],
1792346816519:[('<u>capilares primários se unem</u>','<u>capilares primários</u> se unem')],
1792343139600:[('<b>anterior surface of the stomach</b>','<b>anterior</b> surface of the stomach')],
1792344090947:[('<b>fecha o ádito da laringe</b>','<b>fecha</b> o ádito da laringe')],
}
props=[]; final={}; marked=[]
for nid,n in ns.items():
    fields={k:v['value'] for k,v in n['fields'].items()};changes={};t=fields.get('Text','');out=t
    if t and check_v21_destaques(t):
        # These missing-response cases were read: mostly the newly inventoried
        # diencephalon deck. Visible criteria are underlined, responses bold.
        def outside(s):
            return re.sub(r'<b>(.*?)</b>',lambda m:'<u>'+re.sub(r'</?u>','',m.group(1))+'</u>',s,flags=re.S)
        chunks=[];end=0
        for m in CLOZE.finditer(t):
            chunks.append(outside(t[end:m.start()]));a=m.group(2)
            if not re.search(r'<(?:b|strong)\b',a,re.I):
                a='<b>'+re.sub(r'</?u>','',a)+'</b>'
            chunks.append(m.group(0).replace(m.group(2),a,1));end=m.end()
        chunks.append(outside(t[end:]));out=''.join(chunks);marked.append(nid)
    for field in ('Text','Extra'):
        s=out if field=='Text' else fields.get(field,'')
        for a,b in custom.get(nid,[]):s=s.replace(a,b)
        if s!=fields.get(field,''):changes[field]=s
    if changes:
        for k,v in changes.items():
            assert html.unescape(re.sub(r'<[^>]*>','',v)).split()==html.unescape(re.sub(r'<[^>]*>','',fields[k])).split(),nid
        final[nid]={**fields,**changes}
        props.append({'nid':nid,'campos':changes,'antes_campos':{k:fields[k] for k in changes},'reescrito':False,
            'modelo':{'tipo':'T4','nid':'1793784423639'},'anti':'1794491889492',
            'evidencia':'Resposta em negrito dentro da lacuna; pista visível sublinhada. '+('Trechos selecionados especificamente para deslocar a ênfase de rótulo genérico ou frase inteira para o critério.' if nid in custom else 'Mantidos texto, resposta, dicas, índices e mídia; adaptação do contraste de destaques do Modelo.'),
            'lint_antes':check_v21_destaques(t) if t else [],'lint_depois':check_v21_destaques(changes.get('Text',t)) if t else []})
decks={}
for did,d in inv['decks'].items():
    vals={}
    for cid in d['cards']:
        n=ns[cs[cid]['note']];f=final.get(n['noteId'],{k:v['value'] for k,v in n['fields'].items()});t=f.get('Text','')
        if t:
            visible=CLOZE.sub('[...]',t);clues=[plain(z) for z in re.findall(r'<(?:b|u)\b[^>]*>(.*?)</(?:b|u)>',visible,re.S)]
            ev='Destaques visíveis: '+(' / '.join(clues)[:170] or 'critério na figura/campos de imagem')+'; lacunas: '+', '.join(plain(m.group(2)) for m in CLOZE.finditer(t))[:170]+'.'
        else:
            answer=f.get('Extra',f.get('Remarks',f.get('Imagem Verso','')))
            bolds=[plain(z) for z in re.findall(r'<b>(.*?)</b>',answer,re.S)]
            ev='Modelo visual '+n['modelName']+'; negrito no verso: '+(' / '.join(bolds)[:170] or 'resposta no rótulo gráfico, sem Text')+'. Avaliação de destaques; não valida seta, figura ou anatomia.'
        vals[str(cid)]={'veredito':'corrigido' if n['noteId'] in final else 'bom','evidencia':ev,'metodo':'Triagem formal de todos; leitura dos 400 clozes independentes e dos 180 sinalizados; demais clozes UC07 triados por tamanho de destaque. Veredito limitado a destaques, não auditoria factual.'}
    active=[cid for cid in d['cards'] if cid in likes]
    decks[did]={**d,'exemplares':active,'eventos_exemplares':[likes[cid] for cid in active],'avaliados':vals,'pendencia_exemplar':None if active else 'Nenhum X/gostei ativo neste deck; não fabricar aprovação. Modelo externo de formatação 1793784423639 usado como comparação.'}
(P/'propostas.json').write_text(json.dumps(props,ensure_ascii=False,indent=1))
(P/'decks-avaliados.json').write_text(json.dumps(decks,ensure_ascii=False,indent=1))
print(len(props),'propostas;',len(marked),'notas sem resposta em negrito;',len(decks),'decks;',sum(len(d['avaliados']) for d in decks.values()),'cards')
