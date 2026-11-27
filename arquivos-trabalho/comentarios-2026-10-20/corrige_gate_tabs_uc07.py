#!/usr/bin/env python3
from nebli.decks import Anki, escrita, em_tela

A = Anki()
U = {
    1792338900314: {"Text": "Os <b>núcleos vestibulares</b> projetam-se ao {{c1::<b>núcleo do trato solitário</b>}}, integrando sinais de movimento a respostas autonômicas",
                    "Extra": "Essa é uma conexão central vestibuloautonômica; não percorre diretamente o nervo vestibulococlear (VIII).<br><br><img src=\"kh-nervus-vestibulocochlearis.jpg\">"},
    1792339411415: {"Text": "Com exceção dos nervos I e II, os nervos cranianos {{c1::<b>III–XII</b>}} relacionam-se ao tronco encefálico",
                    "Extra": "O XI é a ressalva: sua raiz espinal nasce na medula cervical e ascende pelo forame magno; a classificação histórica de uma raiz craniana é discutida.<br><br><img src=\"kh-cap-397.jpg\">"},
    1792343131602: {"Text": "O <b>ramo faríngeo</b> do vago participa do plexo faríngeo e se comunica com o ramo {{c1::<b>faríngeo</b>}} do glossofaríngeo",
                    "Extra": "O plexo faríngeo também recebe fibras simpáticas. O ramo carótico do IX segue ao seio e ao corpo carotídeos.<br><br><img src=\"kh-pharyngeal-branch-of-vagus-nerve.jpg\">"},
    1792344100222: {"Nome PT": "Núcleo parabraquial (área gustativa da ponte)",
                    "Extra": "O núcleo parabraquial é um retransmissor gustativo proeminente em outros mamíferos. Na via humana clássica, as aferências fazem a primeira sinapse na parte rostral do núcleo do trato solitário e seguem ao VPM do tálamo."},
    1792345659124: {"Text": "O <b>tálamo</b> forma grande parte das paredes {{c1::<b>laterais</b>}} do terceiro ventrículo",
                    "Extra": "O teto do terceiro ventrículo relaciona-se à tela corioidea e ao fórnice; não é formado pelo tálamo.<br><br><img src=\"kh-third-ventricle.jpg\">"},
    1792425552761: {"Text": "A área 41 de Brodmann é o {{c1::<b>córtex auditivo primário</b>}}; a área 42 é córtex auditivo secundário",
                    "Extra": "A área 41 ocupa os giros temporais transversos de Heschl; a 42 participa do processamento auditivo de ordem superior.<br><br><img src=\"417dddf00764ab8e3513800ca5bab2be.png\" width=\"600\">"},
    1792431158504: {"Nome PT": "Representação cortical sensitiva dos genitais",
                    "Extra": "A representação sensitiva genital ocupa a face medial do córtex somatossensitivo, no lóbulo paracentral; não corresponde a uma área motora genital única."},
    1792431161055: {"Nome PT": "Córtex viscerossensitivo (ínsula)",
                    "Extra": "A ínsula integra sinais interoceptivos e viscerais com redes cinguladas e somatossensitivas; não existe um único 'córtex dos órgãos internos' isolado."},
}

current = em_tela(A)
skipped = sorted(current & set(U))
with escrita(A, "correções do gate final dos Tabs UC07", sync=False):
    for nid, fields in U.items():
        if nid in current:
            continue
        A("updateNoteFields", note={"id": nid, "fields": fields})
        A("addTags", notes=[nid], tags="NEBLI::feedback::gate-tab-20261020")
print({"corrigidos": sorted(set(U) - current), "pulados_em_tela": skipped})
