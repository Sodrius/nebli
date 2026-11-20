# Especificação — 79 Carcinogênese sequencial (UC03 P4, Patologia; 18 lâminas + transcrição de 36 páginas).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, _call


def _sem_destaque_na_lacuna(nid):
    """Gate de forma (MODELOS-AUTORAL C1): tira negrito, itálico e sublinhado de dentro das lacunas."""
    v = _call("notesInfo", notes=[nid])[0]["fields"]["Text"]["value"]
    def limpa(m):
        return "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|em|strong)>", "", m.group(2)) + "}}"
    return _re.sub(r"\{\{c(\d+)::(.*?)\}\}", limpa, v, flags=_re.S)


PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = ("Seções do tema percorridas e decididas card a card em busca/varredura-anking.json (67 HY 1-3: 22 entram, 45 fora com motivo): "
                 "FirstAid 30_Molecular_pathogenesis_of_colorectal_cancer (as duas vias) e 27_Polyposis_syndromes, Bootcamp 14_Colorectal_Carcinogenesis_Molecular_Pathway, "
                 "Pathoma 10_GI_09_Colorectal_Carcinoma, FirstAid Mismatch_Repair e SketchyPath Colorectal_Polyps_Cancer.")
SECOES_DA_AULA = ["#AK_Step1_v12::#FirstAid::09_Gastrointestinal::04_Pathology::30_Molecular_pathogenesis_of_colorectal_cancer",
                  "#AK_Step1_v12::#Bootcamp::Gastroenterology::09_Large_Intestine::14_Colorectal_Carcinogenesis_Molecular_Pathway"]
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt79-20261120a"
SHORT = "pt79"
LESSON = "2026-uc03-patologia-79-carcinogenese-sequencial"
DECK = "NEBLI::UC03::P4::Patologia::79 Carcinogênese sequencial"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 20/11/2026"
MEDIA = {n: f"img/{n}" for n in (
 "pt79-sequencia-colon.png", "pt79-percentuais.png", "pt79-genes-funcao.png", "pt79-morfologia.jpeg",
 "pt79-displasia.jpeg", "pt79-unicriptal.jpeg", "pt79-pancreas.jpeg", "pt79-adenomas.jpeg",
 "pt79-diferenciacao.jpeg", "pt79-invasao.jpeg", "pt79-adenomas-sessil.png",
 "pt79-alto-aumento.png", "pt79-morfologia.png", "pt79-pancreas.png",
 "pt79-carcinoma-parede.png")}
BUSCA = ("Três caminhos (20/11/2026): seções de recurso do AnKing (busca/secoes, 26 seções; decisão card a card em busca/varredura-anking.json); "
         "palavra-chave em AnKing e Referências Externas; cruzamento com as notas NEBLI vivas (busca/entra-vs-vivo.json). ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'

B1, B2, B3, B4, B5 = "B1", "B2", "B3", "B4", "B5"
L = lambda t: ("busquei no AnKing (seções FirstAid 30 e 27, Bootcamp 14, Pathoma Colorectal, Mismatch repair), nas Referências Externas e nas notas "
               "NEBLI vivas: " + t)

CARDS = [
 # ──────────────── B1 · o conceito (lâmina 2; transcrição p. 2 e 4) ────────────────
 au('conceito-sequencial', 'In <b>sequential carcinogenesis</b> a mutation <u>spreads</u> only in the clone the <u>previous</u> one created, so {{c1::selection}} sets the order',
    'V-pilar', B1, 'o que torna a carcinogênese sequencial', 2, 'transcrição p. 2: a lógica da aula inteira',
    extra='A mutation with no advantage in the current cell is lost<br>That is why the <b>order repeats</b> between patients',
    itens=['F3p2'],
    lacuna=L('o acervo tem a sequência do cólon como fato; nenhum card explica por que a ordem existe')),
 au('toda-sequencial', 'Many <b>tumors</b> follow a sequence, but the one whose <u>percentages per stage</u> are high enough to show the order is {{c1::colon}} cancer',
    'A-aula', B1, 'por que o cólon é o exemplo', 2, 'transcrição p. 2: o professor explica a escolha do exemplo',
    extra='In the pancreas the logic holds with about <b>half</b> the percentages<br>Genes and percentages differ between tumors',
    itens=['F3p2b'],
    lacuna=L('nenhum card do acervo compara a força estatística da sequência entre tumores')),
 au('fatores-envolvidos', ORG('<b>Carcinogens</b> damage genes that:<br><br>'
    '<u>Accelerate</u> division: {{c1::oncogenes}}<br>'
    '<u>Brake</u> division: {{c1::suppressors}}<br>'
    '<u>Fix</u> replication errors: {{c1::repair}} genes'),
    'V-pilar', B1, 'os três grupos de fatores da aula', 2, 'lâmina 2 e transcrição p. 4: a lista que abre a aula',
    extra='The agent creates <b>no new gene</b><br>Chemicals, radiation and viruses (papillomavirus, Epstein-Barr) all act through these three groups',
    itens=['L2', 'F3p4'],
    lacuna=L('o AnKing trata cada grupo separado; a lâmina os apresenta como os três alvos do mesmo processo')),
 au('iniciacao-promocao', 'In chemical carcinogenesis, <b>initiation</b> is a <u>permanent</u> DNA lesion by a mutagenic agent; {{c1::promotion}} is proliferation by an agent that need not be mutagenic',
    'A-aula', B1, 'iniciação e promoção como base do acúmulo', 2, 'prova P3 2016 Q4, que associa cada evento à fase',
    extra='Proliferation lets the initiated cell pile up <b>more mutations</b><br>Without it the first lesion stays in one cell',
    itens=['P49q4'],
    lacuna=L('as aulas 77 e 78 cobrem os agentes; falta aqui a ligação entre promoção e acúmulo de mutações')),
 # ──────────────── B2 · a progressão morfológica do cólon (lâminas 3 a 9) ────────────────
 au('adenoma-forma', 'A <b>pedunculated</b> adenoma hangs on a <u>stalk</u> and comes out whole at colonoscopy; the one with a <u>broad base</u> is {{c1::sessile}} and harder to resect',
    'A-aula', B2, 'pediculado × séssil', 3, 'lâmina 3 e transcrição p. 6: a comparação que o professor faz',
    extra='An adenoma is a benign tumor of <b>glandular epithelium</b><br>A stalk makes complete removal easier' + IMG('pt79-adenomas-sessil.png'),
    itens=['L3'],
    lacuna=L('o AnKing descreve pólipo séssil e pediculado sem a consequência prática que a aula tira')),
 ak('ak-polipo-forma', 1482886768778, 'A-aula', B2, 'pólipos são planos, sésseis ou pediculados', 3,
    'AnKing do tema que nomeia as formas macroscópicas da lâmina 3', itens=['L3']),
 au('graus-diferenciacao', ORG('Colon adenocarcinoma by differentiation:<br><br>'
    '<b>Clear</b> glands: {{c1::well}}<br>'
    '<b>Branched</b> glands: {{c1::moderately}}<br>'
    'Gland <b>unclear</b>: {{c2::poorly}}<br>'
    '<b>No</b> lineage: {{c2::undifferentiated}}'),
    'A-aula', B2, 'os quatro graus de diferenciação', 4, 'lâmina 4 e transcrição p. 8',
    extra='Losing the architecture follows the <b>accumulation</b> of mutations, so the grade shows how far the sequence went<br>Panels read left to right, top to bottom' + IMG('pt79-diferenciacao.jpeg'),
    itens=['L4', 'F3p8'],
    lacuna=L('o acervo tem grau de diferenciação como conceito geral; a aula pede os quatro degraus com o critério de cada um')),
 au('displasia-criterio', '<b>Dysplasia</b> of the colonic epithelium: the nucleus fills more of the cell and the <u>single regular layer</u> with goblet cells becomes {{c1::pseudostratified}}',
    'A-aula', B2, 'como se reconhece a displasia', 5, 'lâmina 5 e transcrição p. 10',
    extra='Nuclei stack at different heights because proliferating cells <b>outgrow</b> the single layer<br>It is the microscopic face of the colonoscopy polyp' + IMG('pt79-displasia.jpeg'),
    itens=['L5', 'F3p10'],
    lacuna=L('o AnKing define displasia em geral; falta o critério morfológico que a lâmina do cólon mostra')),
 au('adenoma-unicriptal', 'In the <b>earliest adenoma</b> the clone has not <u>expanded</u> or gained the next mutations, so one fragment removes it whole: the adenoma is {{c1::unicryptal}}',
    'A-aula', B2, 'o estágio mais inicial', 6, 'lâmina 6 e transcrição p. 12',
    extra='The neoplastic lesion occupies <b>a single crypt</b> only<br>It is the earliest point of the whole sequence' + IMG('pt79-unicriptal.jpeg'),
    itens=['L6', 'F3p12'],
    lacuna=L('nenhum card do acervo trata o adenoma unicriptal nem o que ele significa na sequência')),
 au('displasia-alto-grau', 'As the <b>adenoma</b> grows, <u>bizarre nuclei</u> pile up and goblet cells fade: {{c1::high-grade}} dysplasia, just before invasion',
    'A-aula', B2, 'o passo imediatamente anterior à invasão', 7, 'lâmina 7 e transcrição p. 14',
    extra='Continued proliferation raises the chance of a <b>new mutation</b>, and the phenotype follows' + IMG('pt79-alto-aumento.png', 560),
    itens=['L7', 'F3p14'],
    lacuna=L('o acervo traz displasia de alto grau em outros órgãos, não no degrau do adenoma do cólon')),
 au('sequencia-morfologica', ORG('Adenoma to cancer, same clone:<br><br>'
    '<u>One</u> gland: {{c1::unicryptal}}<br>'
    '<u>Glands</u> only: {{c1::tubular}}<br>'
    'Glands + <u>fronds</u>: {{c2::tubulovillous}}<br>'
    '<u>Fronds</u> only: {{c2::villous}}<br>'
    'Beyond the mucosa: <b>invasive</b> carcinoma'),
    'V-pilar', B2, 'a sequência morfológica da aula', 9, 'lâmina 9 e transcrição p. 18: a ordem que sempre se repete',
    extra='The constancy of this order is the <b>first argument</b> for the sequential model' + IMG('pt79-morfologia.png'),
    itens=['L9', 'F3p18'],
    lacuna=L('o AnKing tem os tipos de adenoma soltos; falta a ordem que a aula cobra como sequência')),
 au('invasao-parede', 'A colon lesion is carcinoma only after it crosses the <b>muscularis mucosae</b> into the {{c1::submucosa}}',
    'V-prova', B2, 'o critério de invasão', 22, 'transcrição p. 22: a leitura histológica do professor',
    extra='Before that it is still an adenoma, however ugly it looks<br>In the figure the mass breaks the thin line under the villi (the <b>muscularis mucosae</b>) and fills the pale band below' + IMG('pt79-carcinoma-parede.png'),
    itens=['F3p22'],
    lacuna=L('o acervo traz invasão da membrana basal em geral; falta o critério na parede do cólon que a aula lê na lâmina')),
 au('viloso-maligniza', 'The <b>villous</b> adenoma malignizes more often than the tubular one because its <u>fronds</u> give a far larger {{c1::surface area}} of epithelium at risk',
    'A-aula', B2, 'por que o viloso é pior', 9, 'apostila guia de Patologia p. 67',
    extra='More exposed cells mean more chances of the <b>next mutation</b> landing' + IMG('pt79-adenomas.jpeg'),
    itens=['F28p68'],
    lacuna=L('o AnKing diz que o viloso tem maior potencial maligno sem explicar o porquê que a apostila dá')),
 ak('ak-adenoma-potencial', 1482886802591, 'A-aula', B2, 'o adenoma é benigno com alto potencial maligno', 3,
    'AnKing do tema: define o papel do adenoma como lesão precursora', itens=['L3', 'F28p67']),
 ak('ak-adenoma-progride', 1482886805436, 'A-aula', B2, 'o adenoma progride pela sequência adenoma-carcinoma', 9,
    'AnKing do tema que nomeia a sequência que a aula ensina', itens=['L9']),
 # ──────────────── B3 · a sequência molecular (lâminas 8, 15 e 16) ────────────────
 au('sequencia-genes', ORG('Colon sequence, step by gene:<br><br>'
    '<b>Normal</b> mucosa loses: {{c1::APC}}<br>'
    'Mucosa <b>at risk</b>: {{c1::β-catenin}}<br>'
    'Adenoma <b>grows</b>: {{c2::KRAS}}<br>'
    'Carcinoma <b>appears</b>: {{c2::p53}}'),
    'V-pilar', B3, 'a sequência de genes do cólon', 8, 'lâmina 8 e transcrição p. 16: o eixo da aula',
    extra='APC in 80% of adenomas, β-catenin in half of the rest: <b>same WNT pathway</b><br>Telomerase marks the carcinoma at the end' + IMG('pt79-sequencia-colon.png'),
    itens=['L8', 'F3p16', 'CR1', 'CR0'],
    lacuna=L('o AnKing tem cada passo em card separado; nenhum organizador liga o passo ao gene como a lâmina faz')),
 ak('ak-sequencia-apc', 1482886811614, 'A-aula', B3, 'a sequência começa com mutação de APC', 8,
    'AnKing HY do tema, primeiro passo da lâmina 8', itens=['L8', 'CR2']),
 ak('ak-apc-supressor', 1482886832690, 'A-aula', B3, 'APC é gene supressor de tumor', 8,
    'AnKing HY do tema que classifica o gene do primeiro passo', itens=['L8']),
 ak('ak-apc-wnt-79', 1526005348026, 'A-aula', B3, 'APC regula negativamente a beta-catenina e a via WNT', 8,
    'AnKing do tema: o mecanismo que explica por que APC e beta-catenina são o par da lâmina', itens=['L8', 'F3p16'],
    duplicacao_ok='ganho: um card dá o passo da sequência e o outro o mecanismo (APC freando a beta-catenina na via Wnt), que é o que faz o par'),
 ak('ak-kras-polipo', 1482886825934, 'A-aula', B3, 'depois de APC, KRAS leva à formação do adenoma', 8,
    'AnKing HY do tema, segundo passo da sequência', itens=['L8']),
 ak('ak-p53-smad', 1482886835161, 'A-aula', B3, 'a progressão a carcinoma vem de p53 e perda de SMAD', 8,
    'AnKing HY do tema, passo do carcinoma na lâmina 8 e na 16', itens=['L8', 'L16']),
 au('percentuais-sequencia', ORG('Colon sequence, how often:<br><br>'
    '<b>APC</b>: {{c1::80}}% of adenomas<br>'
    '<b>KRAS</b>: 10% of small, {{c1::50}}% of large adenomas<br>'
    '<b>p53</b>: rare in adenomas, {{c2::80}}% of carcinomas'),
    'V-pilar', B3, 'os números que sustentam a ordem', 16, 'lâmina 16 e transcrição p. 34',
    extra='Each gene appears in the stage where it <b>acts</b>, not before: evidence of order' + IMG('pt79-percentuais.png'),
    itens=['L16'],
    lacuna=L('nenhum card do acervo traz os percentuais por estágio, que são o argumento quantitativo da aula')),
 au('p53-ponto-virada', 'The step that frees the clone to accumulate advantageous mutations, <u>rare in adenomas</u> but present in 80% of <b>colon cancers</b>, is loss of {{c1::p53}}',
    'V-prova', B3, 'por que p53 é o ponto de virada', 16, 'transcrição p. 34: o professor chama de ponto de virada',
    extra='p53 is the <b>central suppressor</b>: losing it opens the way to metalloproteinases and angiogenesis<br>It acts indirectly, by allowing further mutations',
    itens=['F3p34'],
    lacuna=L('o AnKing diz que p53 marca a progressão; falta o raciocínio dos percentuais que a aula usa')),
 au('metastase-telomerase', 'In <b>metastatic</b> colon tumors <u>telomerase</u> keeps the telomeres long, so the clone escapes {{c1::senescence}}',
    'A-aula', B3, 'o que os passos finais acrescentam', 16, 'transcrição p. 34 (parte final)',
    extra='Telomerase blocks the <b>normal division limit</b><br>Loss of SMAD, on 18q, cuts the transforming growth factor beta (TGF-β) brake',
    itens=['F3p34b'],
    lacuna=L('o acervo trata telomerase e SMAD isolados; falta o papel deles como passos finais da sequência')),
 au('genes-por-funcao', ORG('<b>Colon genes</b> by function lost:<br><br>'
    '<u>Proliferation</u>: K-ras, c-myc, p53, {{c1::Rb}}<br>'
    '<u>Differentiation</u>: {{c1::APC}}, K-ras, erbB<br>'
    '<u>Involution</u>: p53, {{c2::bcl-2}}<br>'
    '<u>Repair</u>: p53, {{c2::MLH1}}, {{c2::MSH2}}'),
    'A-aula', B3, 'os genes agrupados por função perdida', 15, 'lâmina 15 e transcrição p. 30',
    extra='<b>p53</b> sits in three rows: it halts the cycle so repair genes can act<br>MLH1 and MSH2 are mismatch repair genes' + IMG('pt79-genes-funcao.png'),
    itens=['L15', 'F3p30', 'F24p570'],
    lacuna=L('o AnKing agrupa por classe formal (oncogene/supressor); a aula agrupa pela função que a mutação perde')),
 au('microssatelites', '<b>Microsatellite instability</b> from lost mismatch repair does <b>not</b> drive {{c1::proliferation}} itself: it only raises the chance that a <u>driver gene</u> is hit',
    'V-prova', B3, 'o que é instabilidade de microssatélites', 15, 'transcrição p. 32 e Robbins p. 754',
    extra='Slips happen mostly in <b>repeating non-coding</b> stretches (microsatellites), where polymerase errors go uncorrected',
    itens=['F3p32', 'RB754'],
    lacuna=L('o AnKing define microssatélite e a via, sem dizer por que a instabilidade acelera a sequência')),
 ak('ak-microssatelite-def', 1482959684979, 'A-aula', B3, 'microssatélites são sequências repetidas não codificantes', 15,
    'AnKing HY do tema que dá a definição que o item pede', itens=['F3p32']),
 ak('ak-via-msi', 1482959688086, 'A-aula', B3, 'a via de instabilidade de microssatélites vem de mutação ou metilação dos genes de reparo', 15,
    'AnKing HY do tema: a segunda via da carcinogênese colorretal', itens=['F3p32', 'RB754']),
 ak('ak-via-cromossomica', 1482959670270, 'A-aula', B3, 'PAF e a maioria dos esporádicos seguem a via de instabilidade cromossômica', 8,
    'AnKing HY do tema que nomeia a via do APC, que é a da lâmina 8', itens=['L8', 'RB329']),
 ak('ak-via-msi-lynch', 1482959678760, 'A-aula', B3, 'Lynch e alguns esporádicos seguem a via dos microssatélites', 12,
    'AnKing HY do tema, par da via anterior; HNPCC é citada na lâmina 12', itens=['L12', 'RB754']),
 ak('ak-mmr-genes', 1467819736477, 'A-aula', B3, 'MSH2 e MLH1 reconhecem e excisam o pareamento errado', 15,
    'AnKing do tema que nomeia os genes de reparo da lâmina 15', itens=['L15', 'P59q17']),
 sh(1795087768370, 'azul', B3, 'o reparo que corrige erros de replicação é o mismatch repair', 15,
    'cópia NEBLI viva da UC02 Biologia Molecular 01: define a via de reparo que a aula cita', itens=['L15']),
 au('reparo-acelera', 'Losing a <b>repair</b> gene is carcinogenic <u>without touching the cell cycle</u>: it raises the {{c1::mutation rate}}, so errors in oncogenes and suppressors are copied to daughter cells',
    'V-prova', B3, 'por que falha de reparo é carcinogênica', 15, 'provas P3 2015 2.2 e P4 2019 2.8',
    extra='Repair neither proliferates nor brakes: it only keeps the <b>error rate</b> low<br>Losing it speeds up every other step',
    itens=['P48q22', 'P58q28'],
    lacuna=L('o AnKing associa reparo a síndromes; falta o princípio que as duas provas cobram')),
 ak('ak-lynch-mmr', 1482959695838, 'A-aula', B3, 'Lynch vem de defeito herdado de reparo, com instabilidade de microssatélites', 12,
    'AnKing HY do tema: a forma familiar que a lâmina 12 cita como evidência', itens=['L12', 'P59q17', 'CR3']),
 ak('ak-lynch-heranca', 1482959701217, 'A-aula', B3, 'a herança da Lynch é autossômica dominante', 12,
    'AnKing HY do tema, que completa a forma familiar sem polipose', itens=['L12']),
 ak('ak-fap-apc', 1482886892911, 'A-aula', B3, 'a PAF vem de mutação herdada de APC no 5q', 12,
    'AnKing HY do tema: a outra forma familiar citada na lâmina 12', itens=['L12']),
 ak('ak-fap-polipos', 1482886888524, 'A-aula', B3, 'a PAF é autossômica dominante com centenas a milhares de pólipos', 12,
    'AnKing HY do tema que descreve a PAF da lâmina 12', itens=['L12']),
 ak('ak-fap-two-hit', 1482886895750, 'A-aula', B3, 'o câncer na PAF surge pelo two-hit', 12,
    'AnKing HY do tema: liga a forma familiar ao modelo dos dois hits', itens=['L12']),
 ak('ak-serrilhado', 1482886861200, 'A-aula', B3, 'o pólipo serrilhado evolui por hipermetilação de ilhas CpG com instabilidade e BRAF', 15,
    'AnKing do tema: terceira via, que mostra o mesmo acúmulo por caminho epigenético', itens=['F3p32']),
 ak('ak-serrilhado-mmr', 1582227682279, 'A-aula', B3, 'no pólipo serrilhado os genes de reparo são silenciados por metilação', 15,
    'AnKing do tema que explica o mecanismo epigenético do serrilhado', itens=['F3p32']),
 ak('ak-supressores-colon', 1508798844926, 'A-aula', B3, 'APC e DCC são os supressores associados ao colorretal', 8,
    'AnKing HY do tema, completa os supressores da via do cólon', itens=['L8']),
 ak('ak-apc-fap', 1517957880406, 'A-aula', B3, 'APC é o supressor do colorretal associado à PAF', 12,
    'AnKing HY do tema, ligação entre o gene do primeiro passo e a forma familiar', itens=['L12'],
    duplicacao_ok='ganho: a mesma resposta vista como passo esporádico e como mutação herdada da PAF, que é a evidência da lâmina 12'),
 au('acumulo-x-ordem', 'In colon cancer the <b>accumulation</b> of altered genes counts more than their exact {{c1::order}}',
    'A-aula', B3, 'a ressalva do livro sobre a ordem', 16, 'Robbins p. 330, que a aula também faz na p. 2',
    extra='The typical order is <b>statistical</b>: the clone needs the full set of hits<br>So the same genes can fall in a different order',
    itens=['RB330', 'RB329'],
    lacuna=L('o acervo apresenta a sequência como fixa; a ressalva do livro não está em nenhum card')),
 # ──────────────── B4 · as evidências de que a sequência existe (lâminas 10, 12 e 13) ────────────────
 au('evidencia-idade', 'If the adenoma is the <b>earlier</b> step, an adenoma should be found <u>younger</u> than a carcinoma: on average by {{c1::5 to 7}} years',
    'A-aula', B4, 'a evidência da idade', 10, 'lâmina 10 e transcrição p. 20',
    extra='Alone it could be chance in different people<br>It only convinces <u>together with</u> the other evidence',
    itens=['L10'],
    lacuna=L('nenhum card do acervo traz as evidências epidemiológicas que sustentam o modelo')),
 au('evidencia-contiguidade', 'If <b>carcinomas</b> began malignant, little <u>benign</u> tissue would be left around them; instead a resected one is usually surrounded by {{c1::adenomatous}} tissue',
    'V-prova', B4, 'a evidência da contiguidade', 10, 'lâmina 10 e transcrição p. 20',
    extra='Small carcinomas with no adenoma beside them are <b>rare</b><br>In advanced ones the adenoma disappears because the malignant clone outgrew it',
    itens=['L10', 'F3p20'],
    lacuna=L('o acervo não traz a contiguidade adenoma-carcinoma como argumento do modelo')),
 au('evidencia-familiar', 'In <b>familial</b> polyposis and Lynch, the inherited first hit starts the <u>same sequence early</u>: typical {{c1::adenomas}} precede the carcinoma',
    'A-aula', B4, 'a evidência das formas familiares', 12, 'lâmina 12',
    extra='The inherited hit is already in <b>every cell</b>, so adenomas start early and in number<br>Malignant turn: <b>villous change</b>, high-grade dysplasia, new alterations',
    itens=['L12'],
    lacuna=L('o AnKing descreve PAF e Lynch como síndromes; falta o papel delas como evidência da sequência')),
 au('perfil-sequencial-prova', 'A tumor with <b>KRAS</b> (early) and <b>TP53 plus SMAD4</b> (late) is sequential because malignancy comes from the {{c1::ordered accumulation}} of mutations',
    'V-prova', B4, 'a resposta que a P4 2025 pontua', 17, 'prova P4 2025 2.2, com critério de correção',
    extra='The ordered profile lets one <b>predict</b> how the tumor will progress<br>Each stage has its own alteration',
    itens=['P60q22', 'P58q211'],
    lacuna=L('o acervo tem os genes do pâncreas; falta a resposta estruturada que o gabarito cobra')),

 au('distribuicao-70', ORG('Adenomas and carcinomas lie in the same places, <u>70%</u> of the time:<br><br>'
    '<b>Sporadic</b>: {{c1::left}} colon<br>'
    '<b>Lynch</b> (hereditary nonpolyposis colorectal cancer): {{c1::right}} colon'),
    'A-aula', B4, 'a distribuição anatômica como evidência', 13,
    'lâmina 13 e transcrição p. 25-26: os dois 70% com lados opostos',
    extra='Same place points to <b>one lesion becoming the other</b><br>A right-sided cancer should make one look for a familial syndrome',
    itens=['L13'],
    lacuna=L('o acervo tem a lateralidade como quadro clínico; falta o uso dela como evidência da sequência')),
 au('sincronicos', '<b>Synchronous</b> means at the same time: in {{c1::30-40}}% of colorectal carcinomas a benign adenoma sits elsewhere in the same colon',
    'A-aula', B4, 'adenomas sincrônicos e metacrônicos', 13,
    'lâmina 13 e transcrição p. 26: a quarta evidência, com o seguimento após a cirurgia',
    extra='Metachronous adenomas appear after surgery in similar proportion: the <b>whole mucosa</b> is at risk<br>No single finding proves the sequence; the convergence does',
    itens=['L13', 'F3p26'],
    lacuna=L('nenhum card do acervo traz adenomas sincrônicos nem metacrônicos')),
 au('classes-carcinogeno', ORG('Carcinogen classes:<br><br>'
    '<b>Alkylating</b> agents: {{c1::chemical}}<br>'
    '<b>UV</b> and ionizing rays: {{c1::radiation}}<br>'
    '<b>Papillomavirus</b> and Epstein-Barr: {{c1::microbiological}}'),
    'A-aula', B1, 'as classes de carcinógeno que a lâmina lista', 2,
    'lâmina 2 e transcrição p. 3-4: os três tipos com exemplo',
    extra='Different agents, <b>same targets</b>: cell-cycle and repair genes',
    itens=['L2'],
    lacuna=L('as aulas 77 e 78 detalham cada agente; falta o quadro das três classes que esta lâmina dá')),
 # ──────────────── B5 · consequência prática e o segundo exemplo (lâminas 14 e 17) ────────────────
 au('janela-10-anos', 'An adenoma takes <b>10 to 12 years</b> to become carcinoma, and taking it out in that window lowers the rate of carcinoma by {{c1::65 to 85}}%',
    'V-prova', B5, 'por que a janela temporal importa', 14, 'lâmina 14 e transcrição p. 28',
    extra='The adenoma gets <b>no time</b> to malignize<br>Colonoscopy is the most sensitive test and resects in the same procedure',
    itens=['L14', 'F3p28'],
    lacuna=L('o AnKing traz rastreamento como conduta; falta a ligação com o tempo da sequência, que é o ponto da aula')),
 au('pancreas-sequencia', ORG('Pancreas, same logic:<br><br>'
    '<b>Starts</b> the lesion: {{c1::KRAS}}<br>'
    '<b>Aggravates</b> it: {{c1::p16}}<br>'
    '<b>Opens</b> the carcinoma: {{c2::p53}} and {{c2::BRCA2}}'),
    'A-aula', B5, 'a sequência do pâncreas', 17, 'lâmina 17 e transcrição p. 36',
    extra='No polyp forms: the lesion is <b>pancreatic intraepithelial neoplasia</b>, in grades<br>The percentages are about half of the colon ones' + IMG('pt79-pancreas.png'),
    itens=['L17', 'F3p36'],
    lacuna=L('o AnKing tem KRAS e p16 no pâncreas; nenhum card os põe como sequência comparável à do cólon')),
]

_TEXTO = {'ak-polipo-forma': ('{{c2::pedunculated (on a stalk)}}', '{{c2::pedunculated}} (on a stalk)'),
          'ak-fap-apc': ('{{c3::Familial adenomatous polyposis (FAP)}}', 'Familial adenomatous polyposis ({{c3::FAP}})'),
          'ak-fap-polipos': ('{{c2::Familial adenomatous polyposis (FAP)}}', 'Familial adenomatous polyposis ({{c2::FAP}})')}

# Reescritas de campo de cópia AnKing (relatório AnKing, F-20261111-CODEX-03)
_ALTURA = ('ak-polipo-forma', 'ak-fap-polipos')
for _c in CARDS:
    if _c["kind"] == "text" and _c["key"] in _ALTURA:
        _ex = _call("notesInfo", notes=[_c["src"]])[0]["fields"]["Extra"]["value"]
        _ex = _re.sub(r'<img([^>]*?) (?:height|width)="\d+"', r'<img\1 style="width:100%;max-width:760px;height:auto"', _ex)
        _ex = _re.sub(r'<div><i><span style="font-size: 10pt;">Photo credit:.*', '', _ex, flags=_re.S)
        _ex = _re.sub(r'(?i)<[^>]*>\s*(photo credit|image credit|source)\s*:.*', '', _ex, flags=_re.S)
        _c["extra"] = _ex
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = ("as figuras do AnKing vinham com altura ou largura fixa (250 a 451 px) e ficavam pequenas no celular; "
                                                               "troquei por largura responsiva (100%, máximo 760 px), sem mexer no texto nem nas imagens")
for _c in CARDS:
    if _c["kind"] == "text" and "text" not in _c:
        _c["text"] = _sem_destaque_na_lacuna(_c["src"])
        if _c["key"] in _TEXTO:
            _de, _para = _TEXTO[_c["key"]]
            _c["text"] = _c["text"].replace(_de, _para)
            REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = ("a lacuna original tinha quatro palavras (pedunculated (on a stalk)); "
                                                                   "nas três notas a lacuna de quatro palavras foi encurtada, deixando o nome por extenso visível e a sigla na lacuna (MODELOS-AUTORAL B4)")
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = ("negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, "
                                                               "MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está")
        REESCRITA_MOTIVOS[_c["key"]].setdefault("Extra", "linha de crédito da imagem retirada de baixo da figura, que distrai na revisão (MODELOS-AUTORAL C5); texto e figura do AnKing preservados")
for _nid in (1795087768370,):
    for _campo in ("Text", "Extra"):
        REESCRITA_MOTIVOS.setdefault(f"sh-{_nid}", {})[_campo] = (
            "diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa por tags")

finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = {"objetivo": "entender que a malignidade surge pelo acúmulo ordenado de mutações", "centrais": [["núcleo da aula: o acúmulo ordenado de mutações e a sequência do cólon", "conceito-sequencial", "cruzadas-sintese", "evidencia-contiguidade", "evidencias-conjunto", "fatores-envolvidos", "invasao-parede", "janela-10-anos", "microssatelites", "multistep-prova", "p53-ponto-virada", "percentuais-sequencia", "perfil-sequencial-prova", "reparo-acelera", "sequencia-genes", "sequencia-morfologica"]], "exemplos": ["L14", "L17"], "outras_aulas": ["metástase (82)", "telômeros e reparo (85)", "epidemiologia (74)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
