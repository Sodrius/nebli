# -*- coding: utf-8 -*-
"""Correções do revisor da 79 — lote C (B4 e B5), com os cards novos das faltas."""
from pathlib import Path
p=Path("s_b45.py"); s=p.read_text()
F=[("'Adenomas are found on average <b>5 to 7 years</b> earlier than carcinomas, which is what you expect if the adenoma is the <u>previous</u> {{c1::step}}'",
 "'If the adenoma is the <b>earlier</b> step, patients with adenomas should be <u>younger</u> than those with carcinoma: on average by {{c1::5 to 7}} years'"),
("'Around a resected <b>carcinoma</b> one usually finds benign <u>adenomatous tissue</u>, and a small carcinoma with no adenoma beside it is {{c1::rare}}'",
 "'If carcinomas began malignant, little <u>benign</u> tissue would be left around them; instead a resected carcinoma is usually surrounded by {{c1::adenomatous}} tissue'"),
("extra='In the advanced carcinoma the adenoma disappears because the malignant clone <b>outgrew</b> it',",
 "extra='Small carcinomas with no adenoma beside them are <b>rare</b><br>In advanced ones the adenoma disappears because the malignant clone outgrew it',"),
("'The familial forms (polyposis and <b>Lynch</b>) begin with typical adenomas, and malignancy announces itself by villous change, high-grade dysplasia and <u>progressive</u> {{c1::molecular}} changes'",
 "'In <b>familial</b> polyposis and Lynch, the inherited first hit starts the <u>same sequence early</u>: typical {{c1::adenomas}} precede the carcinoma'"),
("extra='Inheriting the first hit <u>anticipates</u> the same sequence, which makes it visible earlier',",
 "extra='Signs that an adenoma is turning malignant: <b>villous change</b>, high-grade dysplasia and progressive genetic alterations',"),
("'The colon sequence takes <b>10 to 12 years</b>, and that window is what makes screening work: removing the adenoma stops the {{c1::carcinoma}} from ever forming'",
 "'An adenoma takes <b>10 to 12 years</b> to become carcinoma, so screening that removes it first lowers incidence by {{c1::65 to 85}}%'"),
("extra='Incidence falls 65 to 85% because the lesion is taken out <u>before</u> malignising<br>Colonoscopy also allows resection in the same procedure',",
 "extra='The adenoma gets <b>no time</b> to malignize<br>Colonoscopy is the most sensitive test and resects in the same procedure',"),
("""au('pancreas-sequencia', ORG('<b>Pancreas</b> follows the same model:<br><br>'
    'Starts the intraepithelial lesion: {{c1::KRAS}}<br>'
    'Makes it more aggressive: {{c1::p16}}<br>'
    'Opens the carcinoma: {{c2::p53}} and {{c2::BRCA2}}'),""",
 """au('pancreas-sequencia', ORG('Pancreas, same logic:<br><br>'
    '<b>Starts</b> the lesion: {{c1::KRAS}}<br>'
    '<b>Aggravates</b> it: {{c1::p16}}<br>'
    '<b>Opens</b> the carcinoma: {{c2::p53}} and {{c2::BRCA2}}'),"""),
("extra='There is no polyp: the lesion is <u>pancreatic intraepithelial neoplasia</u> in grades<br>The percentages are about half of the colon ones' + IMG('pt79-pancreas.jpeg', 720),",
 "extra='No polyp forms: the lesion is <b>pancreatic intraepithelial neoplasia</b>, in grades<br>The percentages are about half of the colon ones' + IMG('pt79-pancreas.png'),"),
("'A <b>molecular profile</b> like KRAS, p16, TP53 and SMAD4 is sequential because malignancy comes from the <u>progressive and ordered</u> build-up, which lets one predict {{c1::progression}} and target therapy'",
 "'A tumor with <b>KRAS</b> (early) and <b>TP53 plus SMAD4</b> (late) is sequential because malignancy comes from <u>ordered</u> mutation {{c1::accumulation}}'"),
("extra='KRAS marks the <b>early</b> lesion and TP53 with SMAD4 the <b>advanced</b> one<br>Order plus accumulation is what the examiner wants written',",
 "extra='The ordered profile lets one predict how the tumor will progress and choose <b>targeted therapy</b><br>Each stage has its own alteration',"),
("itens=['P60q22'],","itens=['P60q22', 'P58q211'],"),
]
for a,b in F:
    if a in s: s=s.replace(a,b)
# remove os dois cards que o revisor mandou suspender/fundir
for chave in ("evidencias-conjunto","multistep-prova"):
    i=s.find(f" au('{chave}'")
    if i>=0:
        j=s.find("\n au(", i+5)
        s=s[:i]+(s[j+1:] if j>0 else "")
# cards novos das faltas F1, F2 e F6
novos = """ au('distribuicao-70', ORG('<b>Adenomas and carcinomas</b> lie in the same places, <u>70%</u> of the time:<br><br>'
    'Sporadic: {{c1::left}} colon<br>'
    'Lynch (HNPCC): {{c1::right}} colon'),
    'A-aula', B4, 'a distribuição anatômica como evidência', 13,
    'lâmina 13 e transcrição p. 25-26: os dois 70% com lados opostos',
    extra='Same place points to <b>one lesion becoming the other</b><br>A right-sided cancer should make one look for a familial syndrome',
    itens=['L13'],
    lacuna=L('o acervo tem a lateralidade como quadro clínico; falta o uso dela como evidência da sequência')),
 au('sincronicos', '<b>Synchronous</b> means at the same time: {{c1::30-40}}% of patients with colorectal carcinoma also have a benign adenoma elsewhere in the colon',
    'A-aula', B4, 'adenomas sincrônicos e metacrônicos', 13,
    'lâmina 13 e transcrição p. 26: a quarta evidência, com o seguimento após a cirurgia',
    extra='Metachronous adenomas appear after surgery in similar proportion: the <b>whole mucosa</b> is at risk<br>No single finding proves the sequence; the convergence does',
    itens=['L13', 'F3p26'],
    lacuna=L('nenhum card do acervo traz adenomas sincrônicos nem metacrônicos')),
 au('classes-carcinogeno', ORG('<b>Carcinogen</b> classes:<br><br>'
    'Alkylating agents: {{c1::chemical}}<br>'
    'UV and ionizing rays: {{c1::radiation}}<br>'
    'HPV and EBV: {{c1::microbiological}}'),
    'A-aula', B1, 'as classes de carcinógeno que a lâmina lista', 2,
    'lâmina 2 e transcrição p. 3-4: os três tipos com exemplo',
    extra='Different agents, <b>same targets</b>: cell-cycle and repair genes',
    itens=['L2'],
    lacuna=L('as aulas 77 e 78 detalham cada agente; falta o quadro das três classes que esta lâmina dá')),
"""
s=s.replace(" # ──────────────── B5 ·", novos + " # ──────────────── B5 ·")
p.write_text(s); print("B4/B5 ok")
