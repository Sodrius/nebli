import json
R='arquivos-trabalho/deck-aula-uc03-bm85-telomeros-reparo-2026-11-26'
d=json.load(open(f'{R}/fontes.json'))
L={'F1':'lâminas da aula (27), lidas uma a uma; figuras das lâminas 7, 8, 12, 15-19, 23 abertas como imagem',
 'F2':'palavras cruzadas da aula; 11 pistas são desta aula (3 xeroderma, 4 BCL2, 13 instabilidade, 14 intrínseca, 17 microssatélites, 18 apoptose, 20 telômero, 22 cólon, 23 BRCA, 24 MSH2, 25 telomerase)',
 'F3':'transcrição completa da aula, 52 páginas lidas inteiras',
 'F4':'gabarito das palavras cruzadas, conferido pista a pista',
 'F16':'Apostila Guia de BM, Aula 9 Telômeros e Defeitos de Reparo (p. 58-61) lida inteira; erros registrados: troca ATM→CHK1/ATR→CHK2 e “metilação” da 8-oxoguanina (é oxidação)',
 'F26':'UC3.pdf (veteranos): capítulo Telômeros e Defeitos de Reparo p. 575-581 lido inteiro (inclui imetelstat, INVAC-1, Lynch); p. 545-558 e 570-574 conferidos (oncogenes, carcinogênese sequencial: outras aulas)',
 'F30':'Apostila Guia de Patologia: p. 59-62 (biologia dos tumores) e 67-68 (carcinogênese sequencial, microssatélites e MLH1/MSH2) lidas; p. 27-28 envelhecimento (aula 13)',
 'F49':'P3 2015: 2.2 (hPMS1/hPMS2/hMLH1: inabilidade de reparo é carcinogênica), 17 e 18 (HPV E6/E7) lidas com gabarito',
 'F50':'P3 2016: 1.3 (E6 degrada p53; E7 não ativa telomerase), 2.3 V/F do p53 (reparo, p21, BAX) e 2.5 telomerase (INCORRETA: promove encurtamento) lidas com gabarito',
 'F51':'P3 2017 p. 11: comentário sobre encurtamento telomérico no fígado cirrótico e reativação da telomerase nos nódulos regenerativos, lido',
 'F56':'P3 sub 2015: 2.3 BRCA1 como supressor e 2.4 telomerase aumentada e imortalidade, lidas com gabarito; p. 7 UV e reparo por excisão (dímeros)',
 'F57':'P4 2017 4.1: mapa das marcas do câncer com gabarito (replicação permanente → telomerase; instabilidade → microssatélites, MSH; resistência à apoptose → p53)',
 'F59':'P4 2019 2.8: IHQ de MLH1, papel dos genes de reparo na carcinogênese e na aquisição de metástase (sem gabarito; resposta reconstruída pela aula)',
 'F60':'P4 2024: 1.4 telomerase aumentada → imortalidade; 1.6 TERT como oncogene; 1.7 mutação inicial por troca de base → pesquisar mismatch (MLH1, MSH2), lidas com gabarito',
 'F61':'P4 2025 2.3: MSH2 é gene de reparo, não supressor em essência (gabarito); 3.2 e p. 18 HBV/regeneração e instabilidade (aula 78)',
 'F79':'Robbins, Bases Patológicas das Doenças cap. 7: p. 316-318 (evasão da apoptose; potencial replicativo ilimitado/telomerase, Fig. 7-34 e 7-35) e 323-324 (instabilidade genômica: HNPCC, xeroderma, Bloom, ataxia, Fanconi, BRCA) lidas inteiras'}
D={'F62':'cópia idêntica (mesmo tamanho e texto) das lâminas F1, que a turma nomeou como transcrição',
 'F63':'cópia idêntica das palavras cruzadas F2','F64':'cópia idêntica do gabarito F4','F65':'cópia idêntica da transcrição F3',
 'F5':'exercícios da aula 1 de recombinação V(D)J; nada desta aula',
 'F6':'Grand Round 1 (caso clínico de outra aula); busca sem trecho desta aula','F7':'Grand Round 2 diabetes; sem trecho desta aula','F8':'caso clínico do Grand Round 2; sem trecho desta aula','F9':'Grand Round 2; sem trecho desta aula','F17':'resumo do Grand Round 1; sem trecho desta aula','F19':'resumo do Grand Round 2; único achado é “morbimortalidade”, falso positivo de imortalidade','F31':'Grand Round 4 micose; sem trecho desta aula',
 'F10':'apostila de radiologia; sem trecho desta aula','F13':'resumo de radiologia; sem trecho desta aula','F18':'apostila ilustrativa de radiologia; sem trecho desta aula',
 'F11':'flashcards de veteranos de patologia e microbiologia; lidos, nenhum de telômero ou reparo','F14':'flashcards de veteranos de imunologia; nada desta aula','F27':'flashcards de veteranos de BM; lidos, nenhum de telômero, reparo ou epigenética desta aula',
 'F12':'apostila de microbiologia: NER e fotorreativação bacterianos (aula 34 Genética bacteriana) e reparo do DNA do HBV (aula viral); conferidos, outras aulas',
 'F15':'exercício de hipersensibilidade; outra aula','F20':'resumo de microbiologia P3; sem trecho desta aula','F21':'apostila de imunologia; sem trecho desta aula','F24':'guia de doenças granulomatosas; outra aula','F29':'resumo de imunologia; BCL2 de linfócitos (aula de regulação imune), conferido',
 'F22':'Grande Resumo P2: BCL2 em linfócitos T e de memória (aulas de imunologia), conferido no trecho',
 'F23':'Grande Resumo P3: telômero como heterocromatina (aula 46), CRISPR e reparo (aula 54), telomerase e problema da extremidade (aula viral), conferidos',
 'F25':'Grande Resumo P1: apoptose intrínseca (aula 09), senescência replicativa (aula 13), NHEJ da recombinação V(D)J (aula 18), conferidos',
 'F28':'material de BM P3: desacetilases e epigenética da regulação em eucariotos (aulas 46/52), conferido; lâminas 24-26 desta aula entram pelos itens próprios',
 'F32':'P1 2015 p. 12: telômeros no envelhecimento (aula 13), conferido','F33':'P1 2016: BCL2 na apoptose neuronal e telômeros no envelhecimento (aulas 09 e 13), conferido','F35':'P1 2018 p. 13: telomerase no envelhecimento (aula 13), conferido',
 'F66':'apostila de exercícios de bioquímica; nada desta aula','F67':'exercícios de oncogenes e supressores (aula 76); características do câncer e p53/RB pertencem à 76','F68':'exercícios de RNAs não codificantes (aula 54); menção a reparo de DNA genérica','F69':'exercícios de recombinação (aula 18)','F70':'exercícios de expressão gênica em procariotos (aula 29)',
 'F71':'monitoria resumo P1: BCL2 (aula 09) e telômeros no envelhecimento (aula 13), conferidos','F72':'monitoria resumo P2 sem texto extraível; P2 não tem esta aula (que é da P4)','F73':'monitoria resumo P3 sem texto extraível; P3 de 2026 não tem esta aula (que é da P4)',
 'F74':'Alberts BMC (livro grande, não extraído); referência da aula é o Robbins cap. 7, que o próprio slide cita','F76':'Alberts Fundamentos (livro grande); referência da aula é o Robbins','F77':'Watson (livro grande); referência da aula é o Robbins','F78':'Zaha (livro grande); referência da aula é o Robbins',
 'F75':'Alberts Exercícios: problemas de pesquisa do cap. 5 (replicação e reparo) em nível de laboratório, além do que a aula dá; o conteúdo da aula vem do Robbins e da apostila'}
ids={a['id'] for a in d['arquivos']}
if 'F79' not in ids:
    d['arquivos'].append({"id":"F79","origem":"bibliografia","categoria":"livro","original":"Robbins e Cotran - Bases Patológicas das Doenças, cap. 7 Neoplasia","local":".cache/fontes/UC03/30758e5a225f-Robbins - Bases Patológicas das Doenças.pdf","texto":".cache/fontes/UC03/30758e5a225f-Robbins - Bases Patológicas das Doenças.txt"})
for a in d['arquivos']:
    i=a['id']
    if i in L: a['estado']='lido'; a['motivo']=L[i]
    elif i in D: a['estado']='descartado'; a['motivo']=D[i]
d['referencia']={"livro":"Robbins e Cotran, Bases Patológicas das Doenças (bibliografia da Patologia na UC03; figura do slide de abertura é do Robbins)","secao":"cap. 7 Neoplasia: Evasão da apoptose; Potencial de replicação ilimitado: telomerase (Fig. 7-34, 7-35); Instabilidade genômica, viabilizadora da malignidade (HNPCC, xeroderma, Bloom/ataxia/Fanconi, BRCA)","arquivo":"F79"}
json.dump(d,open(f'{R}/fontes.json','w'),ensure_ascii=False,indent=1)
sem=[a['id'] for a in d['arquivos'] if a.get('estado') not in ('lido','descartado') and a['categoria'] not in ('prova','uc')]
print('sem decisão:',sem)
