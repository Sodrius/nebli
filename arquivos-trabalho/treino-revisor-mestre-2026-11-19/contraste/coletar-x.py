import argparse
import json
import re
from pathlib import Path
from nebli.decks import Anki
from nebli.explicacoes import card_hash, liked_cards

parser=argparse.ArgumentParser(description='Exporta exemplos X/gostei com hash confirmado, em leitura do Anki.')
parser.add_argument('saida', type=Path)
args=parser.parse_args()
if args.saida.exists():
    parser.error('Use um arquivo novo para preservar coletas anteriores.')
a=Anki()
eventos={int(e['card']):e for e in liked_cards(verbose=False) if e.get('card_hash')}
selecionados=list(eventos)[:40]
notes=a('cardsInfo',cards=selecionados)
casos=[]; vistos=set()
for c in notes:
    e=eventos.get(c.get('cardId'))
    fields=c.get('fields',{})
    if not e or not fields or 'Text' not in fields or c['note'] in vistos:continue
    values=[f['value'] for f in sorted(fields.values(),key=lambda x:x['order'])]
    if card_hash(values,c['ord'])!=e['card_hash']:continue
    if fields.get('NEBLI_Comentario',{}).get('value','').strip():continue
    clean=lambda s:re.sub(r'<img\b[^>]*>','[imagem não incluída]',s,flags=re.I)
    vistos.add(c['note'])
    casos.append({'nid':c['note'],'cid':c['cardId'],'frente':clean(fields['Text']['value']),
                  'extra':clean(fields.get('Extra',{}).get('value','')),
                  'feedback':'X/gostei','em':e['em'],'hash':e['card_hash']})
with args.saida.open('x', encoding='utf-8') as arquivo:
    json.dump(casos,arquivo,ensure_ascii=False,indent=2)
print(f'{len(casos)} versões com X e hash verificado entre {len(selecionados)} eventos ativos consultados')
