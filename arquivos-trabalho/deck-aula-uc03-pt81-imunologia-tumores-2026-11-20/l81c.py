import json
I=[]
def it(id_,fonte,ref,bloco,saber,tipo,porque="",arquivo=None,paginas=None,fora=""):
    d={"id":id_,"fonte":fonte,"ref":ref,"bloco":bloco,"saber":saber,"tipo":tipo,"porque":porque,"fora":fora}
    if arquivo: d["arquivo"]=arquivo
    if paginas: d["paginas"]=paginas
    I.append(d)
# B3 - por que o sistema falha: sneaking through e paralelismo
it("L14","lamina","14","B3","O tumor pode crescer desapercebido (sneaking through): sem rompimento da homeostase nao ha PAMP nem DAMP para os PRR, e o sistema tolera","T1","a resposta adaptativa depende do alarme inato; sem destruicao de tecido o antigeno tumoral chega ao linfonodo em contexto de tolerancia")
it("F2p28","transcricao","Transcrição, p. 28","B3","Quando o tumor ja cresceu e rompe a homeostase, os antigenos dele ja estavam presentes antes: o sistema os trata como constitutivos","T1","o que foi tolerado quando era pouco continua tolerado depois, porque a memoria ja se formou",arquivo="F2",paginas=[28])
it("L15","lamina","15","B3","Progressao da doenca e desenvolvimento dos mecanismos de escape sao fenomenos paralelos: proliferacao, imortalidade, angiogenese e invasao vem junto com a evasao","T1","so chega a cancer o clone que, alem das capacidades malignas, tambem adquire como escapar da resposta")
it("F2p30","transcricao","Transcrição, p. 30","B3","As alteracoes que a celula acumula nao sao so internas: elas mudam tambem o modo de interagir com o sistema imune","T1","o clone que prolifera e rompe o tecido sem escapar e eliminado, entao a evasao e selecionada junto com o resto",arquivo="F2",paginas=[30])
it("L16","lamina","16","B3","Os mecanismos de escape se dividem em inerentes a celula neoplasica (resistencia ao reconhecimento e modulacao das funcoes efetoras) e dependentes do microambiente (estroma, leucocitos infiltrantes, alteracoes circulatorias e metabolicas)","T4","e o eixo que organiza o resto da aula: o que a celula faz sozinha e o que o ambiente faz por ela")
it("F2p32","transcricao","Transcrição, p. 32","B3","O tumor nao e parasita no sentido estrito: o parasita foi selecionado para poupar o hospedeiro, e o tumor destroi o microambiente e morre junto","T1","a microevolucao dentro do corpo seleciona o mais apto no curto prazo, mesmo que isso acabe com o proprio ambiente",arquivo="F2",paginas=[32])
# B4 - escape intrinseco da celula tumoral
it("L17","lamina","17","B4","Escape intrinseco: a celula tumoral superexpressa inativadores de complemento (CD35/CR1, CD46/MCP, CD55/DAF, CD59) e perde HLA de classe I, mais comumente pela beta-2-microglobulina","T2","sem beta-2-microglobulina nao ha classe I na membrana, e sem classe I o linfocito citotoxico nao reconhece a celula")
it("F2p34","transcricao","Transcrição, p. 34","B4","Perder a classe I torna a celula invisivel ao CTL, mas a deixa suscetivel a lise pela celula NK; e o CD55 superexpresso pode virar porta de entrada para virus oncoliticos","T1","as NK leem a ausencia de classe I como sinal de perigo, entao o escape de um mecanismo expoe a celula a outro",arquivo="F2",paginas=[34])
it("L18","lamina","18","B4","Escape intrinseco: resistencia aumentada a apoptose e efeito Warburg, cuja acidificacao do meio inibe NK e CTL, modifica o infiltrado e depende de HIF","T1","o metabolismo nao e so energia: o acido do microambiente desliga a celula efetora que chega ali")
json.dump(I,open("itens-b34.json","w"),ensure_ascii=False,indent=1);print(len(I))
