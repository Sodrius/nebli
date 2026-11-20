import json
def it(I,id_,fonte,ref,bloco,saber,tipo,porque="",arquivo=None,paginas=None,fora=""):
    d={"id":id_,"fonte":fonte,"ref":ref,"bloco":bloco,"saber":saber,"tipo":tipo,"porque":porque,"fora":fora}
    if arquivo: d["arquivo"]=arquivo
    if paginas: d["paginas"]=paginas
    I.append(d)
I=[]
it(I,"L2","lamina","2","B1","Risco de desenvolver cancer ao longo da vida (SEER): cerca de 1 em 2 homens e 1 em 3 mulheres","T5",fora="nao dado na aula: numero de abertura; epidemiologia e a aula 74")
it(I,"L4","lamina","4","B1","Cancer rompe a sociedade de celulas: a celula tumoral deixa de obedecer sinais sociais e de se sacrificar","T1","organismo multicelular depende de celula que so prolifera sob sinal e morre quando preciso; a celula egoista e selecionada")
it(I,"L5","lamina","5","B1","Tumores pelo tecido de origem: carcinoma (epitelio, 80%), sarcoma (conjuntivo), leucemia e linfoma (sangue), glioma e neuroblastoma (nervoso)","T4","carcinoma predomina porque o epitelio e o tecido que mais prolifera no adulto e o mais exposto a agentes externos")
it(I,"L6","lamina","6","B1","Seis propriedades da celula tumoral: crescimento sem fator, insensibilidade a inibidores, escape da apoptose, potencial replicativo infinito, angiogenese continua, invasao e metastase","T4","cada propriedade e um controle normal perdido; os genes criticos sao justamente os que mantinham esses controles")
it(I,"L7","lamina","7","B1","O cancer se desenvolve em etapas: ducto normal, hiperplasia, hiperplasia atipica, carcinoma in situ, carcinoma invasivo","T2","cada etapa e uma alteracao herdavel nova selecionada; so a ultima rompe a membrana basal")
it(I,"L8","lamina","8","B1","Na histologia da progressao a desordem cresce do epitelio normal ate o carcinoma invasivo que ultrapassa a membrana basal","T6","a lamina mostra o processo microevolutivo no tecido: cada grau e um clone mais alterado")
it(I,"L9","lamina","9","B1","Menos de 1 em 1000 celulas tumorais na circulacao forma metastase","T5",fora="outra aula: 82 Angiogenese e metastases, onde os cards de metastase moram")
it(I,"L10","lamina","10","B1","O PET com fluordesoxiglicose acende o tumor porque a celula tumoral capta e metaboliza muito mais glicose","T1","a via PI3K/Akt/mTOR ativada aumenta transportador de glicose e glicolise; o FDG fosforilado fica retido na celula")
it(I,"L11","lamina","11","B1","Benigno e maligno se separam pela capacidade invasiva: adenoma e adenocarcinoma, condroma e condrossarcoma","T3","o benigno fica dentro da lamina basal e cura com a retirada local; o maligno invade, entra em vasos e metastatiza")
it(I,"L13","lamina","13","B1","Cancer e doenca genetica e epigenetica: alteracoes herdaveis por mutacao ou por silenciamento sem mudar a sequencia","T1","o clone so se perpetua se a alteracao passa as filhas; mutacao somatica e metilacao/heterocromatina sao as duas formas herdaveis")
it(I,"L14","lamina","14","B1","Uma mutacao nao basta para causar cancer; um numero limitado de mutacoes em genes criticos basta","T1","ha cerca de 10^16 divisoes na vida e cada gene muta muitas vezes; se uma mutacao bastasse nao seriamos viaveis")
it(I,"L15","lamina","15","B1","Camundongo com Myc e Ras juntos desenvolve tumor muito antes do que com Myc ou Ras sozinho: os oncogenes cooperam","T6","cada oncogene vence uma barreira diferente, Myc empurra o ciclo e Ras da sinal de crescimento continuo")
it(I,"L16","lamina","16","B1","Estimam-se 6 a 7 eventos geneticos e epigeneticos em 20 a 40 anos ate o cancer; herdar um gene alterado adianta o processo","T5","cada evento e raro e precisa ser selecionado; quem ja nasce com um evento precisa de um a menos")
it(I,"L17","lamina","17","B1","Evolucao clonal: a celula com mutacao vantajosa prolifera mais, domina o tecido e sobre ela cai a mutacao seguinte","T2","e selecao natural dentro do corpo, o que gera as duas previsoes do modelo: tumor monoclonal e risco que sobe com a idade")
it(I,"L18","lamina","18","B1","Prova de clonalidade: na mulher todas as celulas do tumor tem o mesmo cromossomo X ativo, enquanto o tecido normal e mosaico","T1","a inativacao do X e aleatoria e herdada; se o tumor vem de uma unica celula, herda o X que estava ativo nela")
it(I,"L19","lamina","19","B1","A incidencia de cancer sobe de forma ingreme com a idade","T1","se bastasse uma mutacao com risco fixo por ano a incidencia seria igual em toda idade; a subida mostra acumulo de varias")
it(I,"L20","lamina","20","B1","Conhecer os genes criticos melhora diagnostico e prognostico e permite terapia dirigida","T5",fora="nao dado na aula: lamina de motivacao; o conteudo entra no bloco de terapia")
it(I,"L21","lamina","21","B1","Os genes alterados no cancer controlam proliferacao e morte celular","T1","o tamanho do tecido e o equilibrio entre divisao e apoptose; mexer nesse equilibrio faz o tecido crescer")
json.dump(I,open("itens-b1.json","w"),ensure_ascii=False,indent=1)
print(len(I))
