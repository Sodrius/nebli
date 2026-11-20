# -*- coding: utf-8 -*-
"""Faltas de completude apontadas pelo revisor: 3 graves + 3 leves; e retirada dos 3 cards repetidos."""
from pathlib import Path
import re
b3 = Path("spec_b3.py"); s = b3.read_text()
novos = """ au('inativar-supressor', ORG('<b>Inactivating a suppressor</b> allele:<br><br>'
    '<u>Point</u> change: {{c1::mutation}}<br>'
    '<u>Lost</u> segment: {{c1::deletion}}<br>'
    '<u>No sequence change</u>: {{c1::epigenetic}} silencing'),
    'V-prova', B3, 'os três modos de inativar um supressor', 33,
    'exercício Q4 pede os três mecanismos; Alberts p. 1143-1144 detalha as vias do segundo hit',
    extra='Both alleles must go: the second hit is often <b>chromosome loss</b> or mitotic recombination, which leaves only the mutant DNA',
    itens=['EX4', 'AB1138'],
    lacuna=L('o acervo tem mutação e metilação separadas; nenhum card reúne os três modos como o exercício pede')),
 au('classificar-gene', ORG('<b>Reading a tumour profile</b>:<br><br>'
    '<u>Hyperactive</u>, tumour grows: {{c1::oncogene}}<br>'
    '<u>Inactive</u>, tumour grows: {{c1::suppressor}}'),
    'V-prova', B3, 'como classificar o gene pelo dado da prova', 34,
    'provas P4 2017 1.7, 2024 1.3 e 1.6 e P3 2016 2.4 cobram exatamente essa leitura',
    extra='Expression alone is not enough: a protein can be <b>overexpressed yet nonfunctional</b>, which is loss of function<br>Inhibiting it helps: oncogene',
    itens=['P55q17', 'P58q13', 'P58q16', 'P48q24'],
    lacuna=L('o AnKing define ganho e perda de função; nenhum card ensina a inferir a classe a partir do dado de expressão da prova')),
 au('reparo-carcinogenico', 'Losing a <b>DNA-repair</b> gene is carcinogenic because mutations in oncogenes and suppressors are {{c1::not corrected}} and pass to the daughter cells',
    'A-aula', B3, 'por que falha de reparo é carcinogênica', 32,
    'prova P3 2015 2.2 cobra o princípio com hMLH1, hPMS1 e hPMS2',
    extra='Repair genes neither push nor brake the cycle: they keep the <b>mutation rate</b> low<br>Losing them speeds up every other step',
    itens=['P47q22'],
    lacuna=L('o AnKing traz BRCA e recombinação homóloga; nenhum card diz por que perder reparo acelera a carcinogênese')),
 au('tres-controles', ORG('<b>Three controls broken</b> in nearly every cancer:<br><br>'
    '<u>Growth</u>: {{c1::PI3K}} pathway<br>'
    '<u>Cell division</u>: {{c1::Rb}} pathway<br>'
    '<u>Stress and DNA damage</u>: {{c1::p53}} pathway'),
    'A-aula', B3, 'os três controles centrais do câncer', 34,
    'Alberts p. 1148-1149: em quase todo glioblastoma e ovário há mutação nas três vias',
    extra='In one tumour usually <b>one gene per pathway</b> is hit: what matters is losing the control, not which gene',
    itens=['AB1138', 'F3p25'],
    lacuna=L('o acervo tem cada via isolada; nenhum card mostra que as três são quebradas em quase todo câncer')),
"""
s = s.replace(" # ──────────────── B3 ·", novos + " # ──────────────── B3 ·") if " # ──────────────── B3 ·" in s else novos + s
# ak de Li-Fraumeni volta (falta 3)
s = s.replace(""" au('elefantes-peto'""", """ ak('ak-li-fraumeni', 1517602052000, 'A-aula', B3, 'p53 germinativa e síndrome de Li-Fraumeni', 31,
    'AnKing HY do tema: a herança do primeiro hit no p53, resposta 14 das cruzadas (nenhum outro card trata p53 germinativo)', itens=['CR1']),
 au('elefantes-peto'""")
b3.write_text(s)
# retirar os 3 cards que o revisor reprovou por repetição
b1 = Path("spec_b1.py"); t = b1.read_text()
for chave in ("doenca-genetica-epigenetica", "genes-proliferacao-morte"):
    t = re.sub(r" au\('" + chave + r"'.*?\n(?= (?:au|sh|ak)\(|\])", "", t, flags=re.S)
b1.write_text(t)
u = b3.read_text()
u = re.sub(r" au\('ganho-perda-moeda'.*?\n(?= (?:au|sh|ak)\(|\])", "", u, flags=re.S)
b3.write_text(u)
print("faltas e retiradas aplicadas")
