"""Monta antes/depois revisáveis. Não acessa nem escreve no Anki."""
import json,re,html
from pathlib import Path
from plano import EDIT,NOVOS

R=Path(__file__).resolve().parent
M=Path('/Users/davisousa/Library/Application Support/Anki2/User 1/collection.media')
ns={n['noteId']:n for n in json.loads((R/'nebli-snapshot.json').read_text())}
ns.update({n['noteId']:n for n in json.loads((R/'antes.json').read_text())})
rod=json.loads((R/'RODADA.json').read_text()); itens={i['nid']:i for i in rod['itens']}

def img(src):
    assert (R/'img'/src).exists() or (M/src).exists(),src
    return f'<img src="{html.escape(src)}" style="display:block;width:100%!important;max-width:900px!important;height:auto!important;max-height:none!important;margin:16px auto 0">'

ASSET_OVERRIDE={1791023298718:'coment1711-quilomicron.png',1793986755117:'coment1711-organizacao-trombo.png',1793986759614:'coment1711-colateral.png',1794495625017:'coment1711-hemorragias.png',1794688540912:'coment1711-kh-bolsa-relacoes.jpg',1794850943019:'coment1711-kh-bolsa-estruturas.jpg',1794688986933:'coment1711-kh-bolsa-estruturas.jpg'}
ASSET_OVERRIDE.update({1794313586858:'coment1711-th3-tr1.png',1794323273167:'coment1711-dc-epitelio.png',1791780605649:'coment1711-mcell-dc.png'})
ASSET_OVERRIDE.update({1794313587889:'coment1711-camara-anterior.png',1794688532287:'coment1711-regioes-abdominais.jpg',1794688535188:'coment1711-kh-bolsa-relacoes.jpg'})
EDIT[1794313587889]['extra_texto']='Avascular cornea and local inhibitory signals limit inflammatory damage to the <b>visual axis</b><br>Figure: 1 cornea; 11 lens; 12 iris; 13 anterior chamber'
for nid,f in ASSET_OVERRIDE.items():EDIT.setdefault(nid,{})['imagem']=f

SALIVA='<table style="width:100%;font-size:20px;line-height:1.25;border-collapse:collapse;margin:14px auto"><tr><th>Gland</th><th>Secretion</th><th>At rest</th></tr><tr><td>Parotid</td><td>Serous</td><td>~20–25%</td></tr><tr><td><b>Submandibular</b></td><td>Mixed, mostly serous</td><td>~60–70%</td></tr><tr><td>Sublingual</td><td>Mixed, mostly mucous</td><td>~5%</td></tr></table>'
SALIVA=re.sub(r'<(td|th)>',r'<\1 style="font-size:20px!important;line-height:1.25!important;padding:5px!important;font-style:normal!important;color:inherit!important">',SALIVA)

for nid,stem in [(1792345987491,'intralaminar'),(1792338896538,'acessorio'),(1792328896320,'ramo-lateral')]:
    e=EDIT[nid];e['MascaraP']=f'<img src="coment1711-{stem}-Q.png">';e['MascaraR']=f'<img src="coment1711-{stem}-R.png">';e['Pergunta']=''
EDIT[1792328896320]['Imagem']='<img src="coment1711-ramo-lateral.jpg">'
EDIT[1794688539561].update({'Image':'<img src="coment1711-gastrofrenico-base.png">','Question Mask':'<img src="coment1711-gastrofrenico-Q.svg">','Answer Mask':'<img src="coment1711-gastrofrenico-A.svg">','Original Mask':'<img src="coment1711-gastrofrenico-O.svg">'})
EDIT[1794688540062].update({'Image':'<img src="coment1711-kh-gastrocolico.jpg">','Question Mask':'<img src="coment1711-gastrocolico-Q.svg">','Answer Mask':'<img src="coment1711-gastrocolico-A.svg">','Original Mask':'<img src="coment1711-gastrocolico-O.svg">','Remarks':'<b>Ligamento gastrocólico</b><div class="kh-com">Part of <b>greater omentum</b>, opened to enter the lesser sac</div>'})
for nid in [1794688539561,1794688540062]:
    remarks=EDIT[nid].get('Remarks',ns[nid]['fields']['Remarks']['value'])
    EDIT[nid]['Remarks']='<style>.io-field-descr,#io-revl-btn{display:none}</style><div style="font-size:22px!important;line-height:1.3">'+remarks+'</div>'
EDIT[1794688538045].update({'Imagem Frente':img('coment1711-kh-gastroesplenico.jpg'),'Imagem Verso':img('coment1711-kh-gastroesplenico.jpg')+'<div style="font-size:24px;line-height:1.3;margin:10px auto"><b>Ligamento gastroesplênico</b><br>Carries short gastric and left gastro-omental vessels</div>'})
for nid in [1794688539561,1794688540062]:
    for k in ['Image','Question Mask','Answer Mask','Original Mask']:
        EDIT[nid][k]=EDIT[nid][k].replace('<img ','<img style="display:block;width:100%;max-width:100%;height:auto" ')

changes=[]
for nid,e in EDIT.items():
    n=ns[nid];antes={k:v['value'] for k,v in n['fields'].items()};depois=dict(antes)
    for k,v in e.items():
        if k in antes:depois[k]=v
    if 'extra_texto' in e:
        if 'Extra' in antes:
            fotos=re.findall(r'<img\b[^>]*>',antes['Extra'],re.I)
            depois['Extra']=e['extra_texto']+'<br><br>'+''.join(fotos)
        else:raise ValueError((nid,'sem Extra'))
    if e.get('imagem'):
        texto=re.sub(r'<img\b[^>]*>','',depois.get('Extra',''),flags=re.I).strip()
        texto=re.sub(r'(?:<br\s*/?>\s*)+$','',texto,flags=re.I)
        depois['Extra']=texto+'<br><br>'+img(e['imagem'])
    if e.get('tabela_saliva'):depois['Extra']=e['extra_texto']+SALIVA+'<br><br>'
    if 'Extra'in depois:
        # Não padroniza o texto de Davi elogiado nem toca a frente por estética.
        depois['Extra']=re.sub(r'((?:^|<br\s*/?>|</?div\b[^>]*>|</?p\b[^>]*>)\s*)(?:[-–—•]\s+)',r'\1',depois['Extra'],flags=re.I)
        depois['Extra']=re.sub(r'(<br\s*/?>\s*)+$','',depois['Extra'],flags=re.I)+'<br><br>'
    if nid in itens and itens[nid]['fala']:
        marker='VISTO' if e.get('elogio') else 'CORRIGIDO'
        depois['NEBLI_Comentario']=antes.get('NEBLI_Comentario','').rstrip()+f'<br>{marker}, 17, 11, 26.'
    campos={k:v for k,v in depois.items() if v!=antes.get(k)}
    changes.append(dict(nid=nid,model=n['modelName'],antes=antes,depois=depois,campos=campos,opcoes={k:v for k,v in e.items() if k not in antes},tags_antes=n['tags']))

(R/'propostas.json').write_text(json.dumps(changes,ensure_ascii=False,indent=1))
(R/'novos.json').write_text(json.dumps(NOVOS,ensure_ascii=False,indent=1))
faltam=sorted(set(itens)-set(EDIT))
print(len(changes),'notas preparadas;',len(NOVOS),'novas; sem proposta:',faltam)
for nid in faltam:print(itens[nid])
