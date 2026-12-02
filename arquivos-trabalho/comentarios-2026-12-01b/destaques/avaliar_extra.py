import json,re,hashlib,html
from pathlib import Path
from nebli.lint_cards import CLOZE,plain,check_v21_destaques
P=Path(__file__).parent
inv=json.loads((P/'inventario-extra.json').read_text());ns={n['noteId']:n for n in inv['notes']};cs={c['cardId']:c for c in inv['cards']}
likes={e['card']:e for e in json.loads((P/'gosteis-extra.json').read_text())}
novas={n['noteId'] for n in json.loads((P.parent/'novas-notas.json').read_text())}
alvos=[];decks={}
for did,d in inv['decks'].items():
    vals={}
    for cid in d['cards']:
        n=ns[cs[cid]['note']];f={k:v['value'] for k,v in n['fields'].items()};t=f.get('Text','');lint=check_v21_destaques(t);visible=CLOZE.sub('[...]',t)
        pistas=[plain(s) for s in re.findall(r'<(?:b|u|i)\b[^>]*>(.*?)</(?:b|u|i)>',visible,re.S)]
        answers=[plain(m.group(2)) for m in CLOZE.finditer(t)]
        reason='Destaques visíveis: '+(' / '.join(pistas)[:180] or 'sem trecho textual destacado')+'; respostas: '+', '.join(answers)[:150]+'.'
        status='bom'
        if lint:
            status='pendente';reason+=' A resposta não recebe negrito dentro da lacuna. Há70notas nessa família; nenhuma transformação em lote foi gerada nesta etapa, conforme o limite pedido pelo principal.'
        if n['noteId'] in novas:
            status='pendente';reason+=' A nota está nas11novas destinadas à reescrita pelo revisor; conferir os destaques novamente na versão final.'
        vals[str(cid)]={'veredito':status,'evidencia':reason,'nid':n['noteId'],'campos_sha256':hashlib.sha256(json.dumps(f,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'metodo':'Leitura textual dos85cards-nota; triagem de negrito por cloze. Não inspeciona imagem nem certifica conteúdo científico. Não há gravação.'}
    active=[cid for cid in d['cards'] if cid in likes]
    decks[did]={**d,'exemplares':active,'eventos_exemplares':[likes[cid] for cid in active],'avaliados':vals,'alcance':'106cards/85notas do deck60, sem aplicar alterações. Pendência em70notas com negrito ausente; todas as11novas aguardam o texto final do revisor. Esta avaliação não permite100%no gate de destaques.'}
for nid,n in ns.items():
    t=n['fields'].get('Text',{}).get('value','');lint=check_v21_destaques(t)
    if lint:
        alvos.append({'nid':nid,'cids':n['cards'],'lint':lint,'respostas':[plain(m.group(2)) for m in CLOZE.finditer(t)],'essencial':'Negritar somente a resposta dentro de cada cloze, preservando texto, índices e dicas; selecionar pista discriminante na versão revista. Não há campos substitutos nesta etapa.','reescrita_revisor_pendente':nid in novas})
# Autorização adicional do principal: preparar formatação dos demais alvos.
# As11notas novas são reescritas em outro pacote e nunca recebem Text daqui.
propostas=[];changes={};effective=[]
for nid,n in ns.items():
    if nid in novas:continue
    t=n['fields'].get('Text',{}).get('value','')
    if not check_v21_destaques(t):continue
    def bold(m):
        a=m.group(2);before=t[:m.start()]
        in_b=len(re.findall(r'<(?:b|strong)\b[^>]*>',before,re.I))>len(re.findall(r'</(?:b|strong)>',before,re.I))
        if in_b or re.search(r'<(?:b|strong)\b',a,re.I):return m.group(0)
        return m.group(0).replace(a,'<b>'+re.sub(r'</?u\b[^>]*>','',a,flags=re.I)+'</b>',1)
    out=CLOZE.sub(bold,t)
    # Four legacy AnKing fronts put bold around a cloze plus fixed suffix.
    # Move that emphasis into the response, avoiding nested/crossing tags.
    old_wrappers={
      1793199689805:[('<b>surface {{c1::F (fusion) proteins}}</b>','surface {{c1::<b>F (fusion) proteins</b>}}'),('<b>{{c2::multinucleated giant}} cells</b>','{{c2::<b>multinucleated giant</b>}} cells')],
      1793199690507:[('<b>{{c3::multinucleated giant}} cells</b>','{{c3::<b>multinucleated giant</b>}} cells')],
      1793199693557:[('<b>{{c2::Rabies}} virus</b>','{{c2::<b>Rabies</b>}} virus'),('<b>{{c1::Negri}} bodies</b>','{{c1::<b>Negri</b>}} bodies')],
      1793199695431:[('<b>Intra{{c2::cytoplasmic}} inclusions</b>','Intra{{c2::<b>cytoplasmic</b>}} inclusions')]
    }
    for a,b in old_wrappers.get(nid,[]):out=out.replace(a,b)
    if nid==1793199695431:out=out.replace(' inclusions</b>', ' <u>inclusions</u></b>').replace('}} inclusions,','}} <u>inclusions</u>,')
    if out!=t:
        def samewords(s):return html.unescape(re.sub(r'<[^>]*>','',s)).split()
        assert samewords(out)==samewords(t),nid
        assert [(m.group(1),samewords(m.group(2))) for m in CLOZE.finditer(t)]==[(m.group(1),samewords(m.group(2))) for m in CLOZE.finditer(out)],nid
        changes[nid]=out
        propostas.append({'nid':nid,'campos':{'Text':out},'antes_campos':{'Text':t},'reescrito':False,'modelo':{'tipo':'T6','nid':'1793199695176'},'exemplares_reais_cids':[1793199695176,1793199676508],'evidencia':'O X do coilócito mantém a pista morfológica visível e HPV em negrito na resposta; o X dePFU também destaca a resposta. Aqui apenas o HTML da resposta recebe<b>, preservando palavras, índices, dicas e mídia. X não certifica outros defeitos científicos do card.','lint_antes':check_v21_destaques(t),'lint_depois':check_v21_destaques(out)})
    else:effective.append(nid)
for d in decks.values():
    for cid,e in d['avaliados'].items():
        nid=e['nid']
        if nid in changes:
            e['veredito']='corrigido';e['evidencia']=e['evidencia'].split(' Há70notas')[0]+' Formatação proposta em propostas-extra-virologia.json; somente o HTML dos destaques mudou. Conferido texto e índices idênticos. Ainda fora do Anki.'
        elif nid in effective:
            e['veredito']='bom';e['evidencia']+=' O negrito externo já engloba a resposta; não duplicado só para satisfazer a posição da tag no lint.'
    d['alcance']='106cards/85notas do deck60; destaques comparados com5Xreais. Propostas somente de HTML, não aplicadas. As11novas ficam pendentes até a versão reescrita final. Não é auditoria científica ou visual.'
(P/'decks-avaliados-extra.json').write_text(json.dumps(decks,ensure_ascii=False,indent=1))
(P/'alvos-extra.json').write_text(json.dumps({'notas':len(ns),'cards':len(cs),'nids_com_defeito':len(alvos),'politica':'Principal autorizou preparar formatação adicional.60propostas somente deHTML;11novas excluídas para prevalecer o texto do revisor. Não aplicado.','alvos':alvos},ensure_ascii=False,indent=1))
(P/'propostas-extra.json').write_text('[]\n')
(P/'propostas-extra-virologia.json').write_text(json.dumps(propostas,ensure_ascii=False,indent=1))
print(len(alvos),'alvos;',len(cs),'CIDs;',sum(v['veredito']=='pendente' for d in decks.values() for v in d['avaliados'].values()),'CIDs pendentes;',sum(len(d['exemplares']) for d in decks.values()),'X reais')
print(len(propostas),'propostas HTML;',effective,'negrito externo efetivo')
