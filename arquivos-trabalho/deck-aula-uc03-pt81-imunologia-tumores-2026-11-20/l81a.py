import json
I=[]
def it(id_,fonte,ref,bloco,saber,tipo,porque="",arquivo=None,paginas=None,fora=""):
    d={"id":id_,"fonte":fonte,"ref":ref,"bloco":bloco,"saber":saber,"tipo":tipo,"porque":porque,"fora":fora}
    if arquivo: d["arquivo"]=arquivo
    if paginas: d["paginas"]=paginas
    I.append(d)
# B1 - recapitulacao: resposta x tolerancia (laminas 2-4; transcricao 4, 6, 8)
it("L2","lamina","2","B1","Reconhecimento especifico leva a resposta (eliminacao) ou a tolerancia (aceitacao), e as duas deixam memoria","T3","no paciente com cancer o tumor ja interagiu com o sistema imune e gerou memoria, provavelmente de tolerancia")
it("F2p4","transcricao","Transcrição, p. 4","B1","O que decide entre resposta e tolerancia e o estado do tecido: tecido em homeostase tende a tolerar, tecido em desequilibrio permite eliminar","T1","o sistema pergunta como esta o tecido, nao o que e o antigeno; por isso o tumor que nao rompe a homeostase e tolerado",arquivo="F2",paginas=[4])
it("F2p4b","transcricao","Transcrição, p. 4 (final)","B1","Cada tecido tem um tonus imune proprio: mucosa intestinal, pulmao e sistema nervoso central pendem para a tolerancia","T1","responder demais nesses lugares custaria a funcao do orgao, entao a selecao favoreceu o desvio para tolerar",arquivo="F2",paginas=[4])
it("L3","lamina","3","B1","O esquema da resposta: reconhecer o rompimento da homeostase, dar alarme, recrutar plasma e celulas (inata) e levar a paisagem molecular aos orgaos linfoides (adquirida)","T2","a resposta adquirida modula a inata; sem o alarme inicial nao ha nem uma nem outra")
it("F2p6","transcricao","Transcrição, p. 6","B1","A drenagem linfatica leva a paisagem molecular do tecido ao linfonodo, onde o clone reconhece e, conforme o desequilibrio, gera resposta ou tolerancia","T1","e no linfonodo que a decisao e tomada, com a informacao que veio do tecido",arquivo="F2",paginas=[6])
it("L4","lamina","4","B1","Da sinalizacao a efetuacao: citocinas e quimiocinas coordenam, adesao no endotelio recruta, anticorpos neutralizam e opsonizam, e a citotoxicidade (ADCC, NK, CTL) elimina a celula doente","T4","sao as ferramentas que o sistema teria para matar a celula tumoral, e cada mecanismo de escape ataca uma delas")
it("F2p8","transcricao","Transcrição, p. 8","B1","O linfocito CD8 so vira citotoxico depois de ativacao especifica: CD8 nao e sinonimo de citotoxico","T1","o professor insiste nisso porque a evasao age justamente nessa ativacao, e nao no fenotipo",arquivo="F2",paginas=[8])
json.dump(I,open("itens-b1.json","w"),ensure_ascii=False,indent=1);print(len(I))
