import json
def it(I,id_,fonte,ref,bloco,saber,tipo,porque="",arquivo=None,paginas=None,fora=""):
    d={"id":id_,"fonte":fonte,"ref":ref,"bloco":bloco,"saber":saber,"tipo":tipo,"porque":porque,"fora":fora}
    if arquivo: d["arquivo"]=arquivo
    if paginas: d["paginas"]=paginas
    I.append(d)
I=[]
# B2 - descoberta dos oncogenes e via Ras (laminas II 22-31)
it(I,"L22","lamina","22","B2","Os genes criticos causadores de tumor sao os oncogenes","T5","abre o bloco: a pergunta da aula passa a ser qual gene, alterado como, produz cada propriedade tumoral")
it(I,"L23","lamina","23-24","B2","Rous (1911): filtrado sem celulas de um sarcoma de galinha induz o mesmo tumor em outra ave, primeiro virus tumoral","T1","se o agente atravessa o filtro que retem celulas e ainda transmite o tumor, a causa e um agente submicroscopico transmissivel, nao a celula doente")
it(I,"L25","lamina","25","B2","Stehelin, Varmus e Bishop (1976): o gene transformante do virus do sarcoma aviario tem copia no DNA normal da ave (Nobel 1989)","T1","o oncogene viral nao foi inventado pelo virus: ele foi capturado do genoma do hospedeiro numa infeccao anterior")
it(I,"L26","lamina","26","B2","Bishop e Varmus propuseram os proto-oncogenes: genes celulares normais que, mutados, viram oncogenes; Weinberg confirmou","T1","o cancer deixa de ser doenca infecciosa e passa a ser alteracao de genes proprios; o virus so revelou quais genes importam")
it(I,"L27","lamina","27","B2","No experimento de Weinberg o oncogene isolado de tumor humano de bexiga era uma versao mutante da GTPase Ras","T2","fragmentos de DNA tumoral transfectados em fibroblastos geraram focos transformados, e o fragmento humano recuperado era Ras mutado")
it(I,"L28","lamina","28","B2","Proto-oncogene vira oncogene por mutacao dominante com ganho de funcao: uma copia alterada ja descontrola o crescimento","T1","o produto fica ativo sem estimulo, entao a copia normal restante nao compensa, ao contrario do que ocorre com supressor")
it(I,"L29","lamina","29","B2","Tres acidentes convertem proto-oncogene em oncogene: mutacao na sequencia codificadora, amplificacao genica e rearranjo cromossomico","T4","a mutacao faz proteina hiperativa em quantidade normal; a amplificacao e o rearranjo fazem proteina normal em excesso ou proteina de fusao hiperativa")
it(I,"L30","lamina","30","B2","Classes de proteinas codificadas por oncogenes: fatores de crescimento, receptores, sinalizacao intracelular, quinases, proteinas G, fatores de transcricao, reparo do DNA, controle do ciclo e apoptose","T4","todas as classes ficam na mesma via: levar e executar o sinal de proliferacao e sobrevivencia, por isso o ganho de funcao em qualquer ponto produz o mesmo efeito")
it(I,"L31","lamina","31","B2","Proto-oncogenes promovem crescimento e divisao ou inibem a morte celular; cerca de 300 oncogenes sao conhecidos","T5","e a definicao funcional que separa proto-oncogene de supressor: um acelera, o outro freia")
# laminas I (F3): via Ras e mecanismos
it(I,"F3p14","apostila","Oncogenes I, p. 14-15 (via Ras no esquema MAPK)","B2","Ras e uma GTPase de membrana que, ativada pelo receptor via Grb2 e SOS, dispara a cascata MAPKKK, MAPKK e MAPK ate o nucleo","T2","o receptor nao fala direto com o nucleo: Ras converte o sinal de membrana em cascata de fosforilacao que ativa transcricao de genes do ciclo",arquivo="F3",paginas=[14,15])
it(I,"F3p16","apostila","Oncogenes I, p. 16 (ciclo GTP/GDP do Ras, G12V)","B2","Ras alterna entre ativo com GTP e inativo com GDP: GEF troca GDP por GTP e GAP acelera a hidrolise; a mutacao G12V impede a hidrolise e deixa Ras constitutivamente ativo","T1","a atividade do Ras e transitoria porque ele hidrolisa o proprio GTP; perdida a hidrolise, o sinal fica ligado sem fator de crescimento",arquivo="F3",paginas=[16])
it(I,"F3p25","apostila","Oncogenes I, p. 25-26 (MAPK/PI3K e genes mutados)","B2","PIK3CA, PTEN, KRAS e BRAF sao os genes das vias MAPK e PI3K mais mutados em cancer (mama, colorretal, endometrio, melanoma, pulmao, pancreas)","T5","sao os pontos de passagem obrigatoria do sinal de crescimento, por isso concentram as mutacoes motoras",arquivo="F3",paginas=[25,26])
json.dump(I,open("itens-b2.json","w"),ensure_ascii=False,indent=1)
print(len(I))
