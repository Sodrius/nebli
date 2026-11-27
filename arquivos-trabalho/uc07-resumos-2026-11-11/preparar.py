"""Decisões editoriais sobre snapshot: índices locais, nunca consulta por termo para escrever."""
import json, hashlib
from pathlib import Path
from collections import Counter

P = Path(__file__).resolve().parent
D = json.loads((P/'antes.json').read_text())
CS = D['cards']
NS = {n['noteId']: n for n in D['notes']}
dec = {}

def escolher(indices, fonte, trecho):
    for i in indices:
        dec.setdefault(i, []).append({'fonte': fonte, 'trecho': trecho})

def faixa(a,b): return range(a,b+1)

# Identificação: nome da estrutura, com aliases anatômicos deliberadamente conferidos.
escolher([33,34,35,37,38,40,41,43,48,59,60,105,264,357,358,359,360,361,453,458,459,460,462,464,465,466,467,470,472,475,662,673,853],
 'Guia PDF20–22; GaKa PDF5–8; manuscrito PDF4–5',
 'Plexos cervical/braquial/lombossacral, nervos regionais, cone/cauda, intumescências, cornos, sulcos, funículos, canal central, raízes e filamentos radiculares; filamento terminal.')
escolher([42,50,51,677,679], 'GaKa PDF8; manuscrito PDF26–27',
 'Dura-máter, aracnoide e pia-máter; espaços epidural e subaracnóideo.')
escolher([0,1,2,7,8,18,19,20,21,24,25,31,32,117,144,178,179,263,269,270,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,343,344,351,365,366,367,368,369,370,371,372,374,402,411,417,420,421,422,423,437,438,498,499,502,506,509,514,516,521,525,530,532,691],
 'Guia PDF24–27; GaKa PDF9–12; manuscrito PDF6–9',
 'Bulbo/pirâmides/olivas/sulcos; tubérculos e fascículos grácil e cuneiforme; ponte/sulco basilar/pedúnculos; mesencéfalo/teto/tegmento/substância negra/colículos; nervos I–XII, ramos V1/V2/V3, origens e saídas; quarto ventrículo e plexos.')
escolher([9,10,12,13,14], 'GaKa PDF11',
 'Assoalho: sulco mediano, eminência medial, sulco limitante, trígono vagal e área vestibular.')
escolher([373,376,544,616], 'GaKa PDF9',
 'Cerebelo: vermis central, hemisférios, folhas/lóbulos; córtex cinzento e substância branca interna.')
escolher([342,345,346,347,348,349,350,352,353,354,355,356,362,363,364,381,382,383,658,659,660],
 'Guia PDF13–19,38–43; manuscrito PDF1,21–25',
 'Divisão do SNC/SNP, neurônio aferente/eferente, mielina, substâncias branca/cinzenta; lobos, sulco central, corpo caloso/ventrículos e cápsula interna.')
escolher([46,198,225,243], 'GaKa PDF25; manuscrito PDF19–20,25,30–32; Guia PDF36',
 'Artéria vertebral e artérias meníngeas; canal carotídeo; seio carotídeo no reflexo barorreceptor.')
escolher([49,54,55,104,200,205,206,226,227,228,229,230,231],
 'Guia PDF33–36; manuscrito PDF17–20',
 'Gânglios autônomos, comunicantes brancos/cinzentos, geniculado, petrosos maior/menor, gânglios sensitivos IX/X, corpo e seio carotídeos, parótida.')
# A inclusão acima não se estende aos ramos distais e núcleos que o resumo não nomeia.
escolher([444,445,446,471,480,497,501,503,515,517,657,661,713],
 'Guia PDF20–22,27–30; GaKa PDF5–7,9–12; manuscrito PDF2–5,15',
 'Lâmina/pedículo/forames vertebrais, funículo posterior, raiz posterior, hipotálamo e aberturas ósseas dos nervos cranianos.')

# Relações: uma menção do órgão não libera uma doença ou circuito inteiro.
escolher([22,23,36,57,61,62,63,99,100,101,102,103,106,107,143,152,153,154,272,273],
 'Guia PDF13–19,21–22,24–27; GaKa PDF9–10',
 'Decussação motora, gânglios sensitivos, níveis e função dos cornos, branca/cinzenta; musculatura somática; saídas cranianas e troclear dorsal.')
escolher(faixa(384,396), 'Guia PDF17–18,22,24–27; GaKa PDF9–12; manuscrito PDF16–17',
 'Contagens/divisões; raízes aferente/eferente; pré/pós-ganglionares; partes do encéfalo; fossa interpeduncular; grácil medial; aqueduto; óptico e forame jugular.')
escolher(faixa(399,410), 'Guia PDF22,24–26; GaKa PDF9–12',
 'Limites e relevo do bulbo, pirâmides e trato corticoespinal, oliva e emergências IX–XII; raízes do nervo espinal e sulco intermédio.')
escolher(faixa(412,432), 'Guia PDF24–26; GaKa PDF10–12',
 'Tubérculos/fascículos; paredes, assoalho e comunicações do IV; plexo corioide; ponte e pedúnculos; basilar; pedúnculos cerebrais/cerebelares.')
escolher(faixa(433,443), 'Guia PDF20,26; GaKa PDF9–12',
 'Pedúnculos e conexão ao tronco, subdivisões mesencefálicas; substância negra; colículos e corpos geniculados; cérebro = telencéfalo + diencéfalo.')
escolher(faixa(447,488), 'Guia PDF20–22; GaKa PDF5–8',
 'Laminectomia, limites medulares, crescimento, punção, intumescências, plexos, cornos/colunas, funículos e sulcos, raízes, 31 pares, saídas e topografia vertebromedular.')
escolher(faixa(493,528), 'Guia PDF26–27; GaKa PDF9,12; manuscrito PDF7–9,17–18',
 'Classificação, origem e funções dos nervos cranianos, aberturas de saída, trigêmeo e ramos; facial gustação; VIII audição/equilíbrio; IX/X função orofaríngea e visceral.')
escolher([531,533,534,535,536,537,538,554,555,556,557],
 'Guia PDF13–19,27; GaKa PDF9,21',
 'XI músculos do pescoço, XII língua; tenda, organização superficial do cerebelo; receptores e arco reflexo.')
escolher(faixa(558,576), 'Guia PDF13–15; GaKa PDF2–3',
 'Neurulação, vesículas, partes do neurônio; astrócitos e cicatriz glial.')
escolher([579,580,581,583,584,586,590,591,593,594,595,596,597,598,599,600,601,602,610,611,612,613,614,617,618,619,620,621,622,623,624],
 'Guia PDF13–19; GaKa PDF2–4',
 'Glia/sinapses/mielina; morfologia neuronal; pseudounipolar sem passagem pelo soma; divisões, substâncias, núcleos/gânglios e intumescências.')
escolher(faixa(638,647), 'Guia PDF13–14; GaKa PDF2–3',
 'Vesículas e cavidades, glia radial e eliminação de sinapses na maturação.')
escolher([649,655,656,665,666,669], 'Guia PDF13,15,19,38; manuscrito PDF22',
 'Epêndima; bipolares na retina; eferência visceral autônoma; núcleos cranianos e somatotopia; Broca no frontal inferior.')
escolher(faixa(674,682), 'GaKa PDF7–8; manuscrito PDF26–28',
 'Filamento pial, punção lombar, espaços, meninges, saco dural/aracnoide em S2; raquianestesia/peridural.')
escolher(faixa(686,690), 'GaKa PDF11; manuscrito PDF33–34',
 'Aberturas laterais e mediana do IV e produção de líquor no plexo corioide.')
escolher([694,695,697,698,699,703,709,721,722,775,776,797,798,799,820,821,822,825],
 'Guia PDF26–27,33–36; GaKa PDF12; manuscrito PDF17–20',
 'Melanina/colículos auditivos; nomes e origens dos nervos; pupila/reflexo pupilar; gânglio trigeminal; funções sensitivas/motoras da língua; controle respiratório; barorreflexo IX/X e inervação glandular.')

# Segunda leitura: não confundir a função geral mencionada com detalhe adicional.
# O resumo não dá estes alvos completos: manter reserva em vez de inferir cobertura.
for i in [198,225,200,205,206,226,227,228,229,508,522,523,524,527,713,721,799]:
    dec.pop(i, None)

# Ampliação explícita de 11/11: apostila OU resumo OU prova. Inclusão editorial por
# relação efetivamente cobrada; não depende da ocorrência de uma palavra solta.
escolher([87,93,95,117,124,731,732,733,734,735,736,737,738,739,740,743,754,755,756,759,762,763,764,765],
 'P1 Turma A 2025 Q3,Q8,Q27,Q28,Q29',
 'Wallenberg: dor/temperatura ipsilateral na face e contralateral no corpo; Brown-Séquard e vias corticoespinal/coluna dorsal/espinotalâmica; Romberg sensitivo; sinais motores cruzados no tronco.')
escolher([377,378,379,380,545], 'Prova 2023 Q5; provas com gabarito Q22',
 'Núcleos cerebelares: denteado, emboliforme, globoso e fastigial; caudado pertence aos núcleos da base.')
escolher([311,312,313,551,730,835,839,840,841,842,843,844,845,846,847,849,850,851,852],
 'P1 Turma A 2025 Q7,Q23,Q28',
 'Lesão hemisférica cerebelar: déficits ipsilaterais, tremor de ação/intenção, dismetria/disdiadococinesia; distinguir ataxia de tronco/vérmis e ataxia sensitiva/Romberg.')
escolher([508,701,702,706,707,710,711,712,754,786,794,795,799,802,803,804,805,806,807,808,813,814],
 'P1 Turma A 2025 Q2,Q24,Q27',
 'Abducente/reto lateral; reflexo corneano V1 aferente e VII eferente; paralisia facial periférica ipsilateral com perda de fechamento ocular; distinguir lesão central e cruzamento da via motora no tronco.')
escolher([631,632,633,634,635,636,637,648,651,652,663,664,670,671,672],
 'Provas com gabarito Q12,Q24; Prova2023 Q3,Q9,Q12; P1 Turma A2025 Q12',
 'Plasticidade sináptica/aprendizado, resposta elétrica e transdução; localização funcional em neuroimagem e organização topográfica. Traçadores/transporte são suporte de investigação anatômica, a completar na revisão da aula01.')
# A última linha não justifica detalhe de transporte/traçador nem plano sagital:
for i in [632,633,634,663,664,670]: dec.pop(i,None)

rows=[]
for i,c in enumerate(CS):
    n=NS[c['note']]
    tags=n['tags']
    text=c['fields'].get('Text',{}).get('value','')
    io=('Kenhub IO' in c['modelName'] or 'Kenhub Referência' in c['modelName']
        or 'Qual estrutura a seta' in text or 'abertura óssea' in text
        or 'Identifique o nível' in text)
    ak=any(t.lower().startswith('nebli::origem::anking') for t in tags)
    flag=3 if io else 4 if ak else 5
    rows.append({'indice_snapshot':i,'card_id':c['cardId'],'note_id':c['note'],
                 'flag':flag,'ativo':i in dec,'evidencias':dec.get(i,[]),
                 'motivo': 'Alvo ou relação recuperada consta nos resumos.' if i in dec else
                 'Não localizado suporte específico para este alvo/relação nos resumos lidos; reserva temporária, sem retirar do deck.',
                 'antes':{'queue':c['queue'],'flags':c['flags'],'mod':c['mod'],'deckName':c['deckName']}})
assert len(rows)==854 and len({r['card_id'] for r in rows})==854
assert all(r['evidencias'] for r in rows if r['ativo'])
(P/'plano.json').write_text(json.dumps({'snapshot_sha256':hashlib.sha256((P/'antes.json').read_bytes()).hexdigest(),'cards':rows},ensure_ascii=False,indent=1))
print(Counter((r['ativo'],r['flag']) for r in rows))
