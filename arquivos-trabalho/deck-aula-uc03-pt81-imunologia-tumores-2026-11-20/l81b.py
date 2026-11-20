import json
I=[]
def it(id_,fonte,ref,bloco,saber,tipo,porque="",arquivo=None,paginas=None,fora=""):
    d={"id":id_,"fonte":fonte,"ref":ref,"bloco":bloco,"saber":saber,"tipo":tipo,"porque":porque,"fora":fora}
    if arquivo: d["arquivo"]=arquivo
    if paginas: d["paginas"]=paginas
    I.append(d)
# B2 - a vigilancia imunologica: hipotese, duvida e prova
it("L6","lamina","6","B2","A hipotese da vigilancia imunologica de Burnet: o sistema reconheceria e eliminaria celulas com configuracao molecular errada, como parte da homeostase","T1","se o reconhecimento serve para manter a ortodoxia quimica do corpo, a eliminacao do mutante e vantagem de sobrevivencia")
it("L7","lamina","7","B2","Prehn pos a hipotese em duvida: a maioria dos tumores desperta resposta, mas ela raramente limita o crescimento","T1","a existencia de resposta nao prova vigilancia eficaz; foi o que derrubou a ideia original")
it("L9","lamina","9","B2","A vigilancia foi essencialmente abandonada ate os hallmarks de Hanahan e Weinberg (2000 e 2011) devolverem a evasao imune ao centro","T5","a ideia so voltou quando a evasao virou uma das marcas do cancer, com evidencia experimental nova")
it("L10","lamina","10","B2","Shankaran e Schreiber (2001): IFN-gama e linfocitos T CD4 e CD8 previnem tumor primario e moldam a imunogenicidade do tumor","T1","camundongos sem esses elementos desenvolvem mais tumores e tumores mais imunogenicos, o que prova as duas funcoes")
it("F2p22","transcricao","Transcrição, p. 22-24","B2","O experimento mostra que o sistema imune nao so impede alguns tumores: ele seleciona as celulas que escapam, mudando o fenotipo do tumor que cresce","T1","e o conceito de imunoedicao: o tumor que aparece no imunocompetente ja foi filtrado pela resposta",arquivo="F2",paginas=[22,24])
it("L11","lamina","11","B2","Galon (2006): em 406 pacientes com carcinoma colorretal, o tipo, a densidade e a localizacao do infiltrado imune previram a evolucao clinica melhor que o estadiamento","T1","mostra em humanos que a resposta imune presente no tumor muda o desfecho, nao so em camundongo")
it("L12","lamina","12","B2","A imunoterapia foi eleita o avanco do ano em 2013 (Science)","T5",fora="nao dado na aula: lamina de contexto historico; o conteudo entra no bloco da terapia")
it("L13","lamina","13","B2","As tres conclusoes da aula: o sistema imune reconhece tumores e afeta a progressao, molda o fenotipo das celulas neoplasicas, e no paciente com cancer ele falhou","T4","e a pergunta que abre o resto da aula: por que falhou")
json.dump(I,open("itens-b2.json","w"),ensure_ascii=False,indent=1);print(len(I))
