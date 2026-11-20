import json
I=[]
def it(id_,fonte,ref,bloco,saber,tipo,porque="",arquivo=None,paginas=None,fora=""):
    d={"id":id_,"fonte":fonte,"ref":ref,"bloco":bloco,"saber":saber,"tipo":tipo,"porque":porque,"fora":fora}
    if arquivo: d["arquivo"]=arquivo
    if paginas: d["paginas"]=paginas
    I.append(d)
# B1 - o conceito de carcinogenese sequencial (laminas 2; transcricao p.2,4)
it("L2","lamina","2","B1","Os fatores da carcinogenese sequencial: reguladores do ciclo (oncogenes e supressores), genes de reparo do DNA e os carcinogenos quimicos, fisicos e biologicos","T4","sao os tres grupos sobre os quais o agente age; o cancer sai da combinacao deles, nao de um so")
it("F3p2","transcricao","Transcrição, p. 2","B1","Carcinogenese sequencial: as mutacoes acontecem numa ordem mais ou menos definida, e o cancer de colon e o exemplo classico","T1","cada mutacao so se fixa sobre o clone que a anterior criou, entao a ordem nao e acaso; e isso que permite prever a progressao",arquivo="F3",paginas=[2])
it("F3p2b","transcricao","Transcrição, p. 2 (segunda parte)","B1","Hoje se sabe que toda carcinogenese e de certa forma sequencial, mas os percentuais e a sequencia exata variam de neoplasia para neoplasia","T1","o modelo e geral; o que muda e quais genes e com que frequencia, por isso o colon continua sendo o exemplo mais nitido",arquivo="F3",paginas=[2])
it("F3p4","transcricao","Transcrição, p. 4","B1","Os agentes carcinogenicos agem sobre reguladores do ciclo e sobre genes de reparo e replicacao do DNA","T1","o agente nao cria um gene novo: ele danifica os genes que governam divisao e correcao de erro",arquivo="F3",paginas=[4])
# B2 - o exemplo do colon: morfologia
it("L3","lamina","3","B2","Adenoma e tumor benigno de epitelio glandular; o pediculado tem pediculo e o sessil tem base larga","T3","a forma importa na pratica: o pediculado sai inteiro na colonoscopia, o sessil e mais dificil de ressecar")
it("L4","lamina","4","B2","Graus de diferenciacao do adenocarcinoma: bem, moderadamente, pouco diferenciado e indiferenciado","T4","quanto menos a celula lembra a glandula de origem, mais avancada esta a progressao do clone")
it("F3p8","transcricao","Transcrição, p. 8","B2","Bem diferenciado ainda forma glandula; indiferenciado nao permite nem dizer de que celula veio","T1","a perda da arquitetura acompanha o acumulo de mutacoes, e por isso o grau indica o estagio da sequencia",arquivo="F3",paginas=[8])
it("L5","lamina","5","B2","Displasia no epitelio do colon: relacao nucleo-citoplasma aumentada e pseudoestratificacao","T6","e a primeira alteracao visivel: o epitelio deixa de ser a camada regular com caliciformes")
it("F3p10","transcricao","Transcrição, p. 10","B2","Na displasia a celula tem mais nucleo que citoplasma e o epitelio perde a camada unica regular; o polipo visto na macroscopia corresponde a isso no microscopio","T1","e a mesma lesao vista em duas escalas, o que liga a imagem da colonoscopia ao que o patologista ve",arquivo="F3",paginas=[10])
it("L6","lamina","6","B2","Adenoma unicriptal: a lesao neoplasica ocupa uma unica cripta","T6","e o estagio mais inicial, em que retirar aquele pedaco cura o paciente")
it("F3p12","transcricao","Transcrição, p. 12","B2","No adenoma unicriptal a lesao esta em uma cripta so, e a retirada nessa fase cura","T1","o clone ainda nao se expandiu nem acumulou as mutacoes seguintes",arquivo="F3",paginas=[12])
it("L7","lamina","7","B2","Displasia de alto grau no adenoma que cresceu: muito nucleo, poucas celulas caliciformes, anaplasia","T6","mostra o passo seguinte da sequencia, logo antes da invasao")
it("F3p14","transcricao","Transcrição, p. 14","B2","O adenoma que cresce perde celulas caliciformes, ganha nucleos bizarros e chega a displasia de alto grau","T1","a proliferacao continuada aumenta a chance de novas mutacoes, e o fenotipo acompanha",arquivo="F3",paginas=[14])
it("L9","lamina","9","B2","Sequencia morfologica: adenoma unicriptal, tubular, tubuloviloso, viloso e carcinoma invasor","T2","cada forma e um estagio do mesmo clone; a progressao e observada na pratica (Fenoglio)")
it("F3p18","transcricao","Transcrição, p. 18","B2","A sequencia morfologica se repete sempre: unicriptal, tubular, tubuloviloso, viloso e invasao","T2","a constancia dessa ordem e o primeiro argumento a favor do modelo sequencial",arquivo="F3",paginas=[18])
json.dump(I,open("itens-b12.json","w"),ensure_ascii=False,indent=1);print(len(I))
