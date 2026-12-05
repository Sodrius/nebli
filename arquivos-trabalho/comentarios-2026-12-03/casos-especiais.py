import json
from pathlib import Path

p = Path(__file__).parent
items = {i['nid']: i for i in json.loads((p / 'RODADA.json').read_text())['itens']}
translation = json.loads((p / 'propostas-iniciais.json').read_text())['1794420130030']['campos']
digestive = items[1795859796240]['antes_campos']['Text']
for old, new in (
    ('Simpático: esplâncnicos', '{{c1::<b>Simpático</b>}}: {{c1::<b>esplâncnicos</b>}}'),
    ('até a flexura esquerda', 'até a {{c2::<b>flexura esquerda</b>}}'),
):
    assert digestive.count(old) == 1
    digestive = digestive.replace(old, new)

proposals = {
    '1794420130030': {'fields': translation, 'fala_cumprida': True},
    '1792351070557': {'retirar_card': 1792351101732, 'fala_cumprida': True},
    '1792347669041': {
        'nova_nota': {
            'Text': '<u>Núcleos da base</u>, relações de conjunto:<br><br>'
                    'Putâmen + globo pálido → {{c1::<b>núcleo lentiforme</b>}}<br>'
                    'Caudado + conjunto acima → {{c1::<b>corpo estriado</b>}}<br>'
                    'Caudado + putâmen → {{c1::<b>estriado dorsal</b>}}',
            'Extra': 'The second line uses gross-anatomy terminology. The last line uses the current functional name for the dorsal striatum.',
        },
        'fala_cumprida': True,
        'fonte': 'Machado, cap. 7, §5.1.1–5.1.2; terminologia explicitada nos cards 1794421452244 e 1794421452247.',
    },
    '1795859796240': {
        'fields': {'Text': digestive},
        'fala_cumprida': True,
        'evidencia': 'Simpático e parassimpático com três lacunas em cada irmão. Índices c3 e c4 dos plexos intrínsecos preservados.',
    },
    '1794790689063': {'fala_cumprida': True, 'visto': True},
}
(p / 'casos-especiais.json').write_text(json.dumps(proposals, ensure_ascii=False, indent=2) + '\n')
