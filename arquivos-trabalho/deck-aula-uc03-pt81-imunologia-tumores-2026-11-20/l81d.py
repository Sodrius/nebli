import json
I=[]
def it(id_,fonte,ref,bloco,saber,tipo,porque="",arquivo=None,paginas=None,fora=""):
    d={"id":id_,"fonte":fonte,"ref":ref,"bloco":bloco,"saber":saber,"tipo":tipo,"porque":porque,"fora":fora}
    if arquivo: d["arquivo"]=arquivo
    if paginas: d["paginas"]=paginas
    I.append(d)
# B5 - modulacao pelo tumor e pelo microambiente (laminas 19-23)
it("L19","lamina","19","B5","Falha na apresentacao de antigenos: as celulas dendriticas de pacientes com cancer de mama ficam inibidas e induzem Treg (CD4 CD25 Foxp3) em vez de resposta efetora","T1","se a celula que inicia a resposta passa a induzir regulacao, o tumor nunca chega a ser atacado")
it("L20","lamina","20","B5","Nos orgaos linfoides o tumor bloqueia a expansao clonal de linfocitos T naive, por exemplo secretando CD83 soluvel, que compete com o CD83 da celula apresentadora","T1","sem o segundo sinal e com o CD83 soluvel sequestrando o ligante, o clone especifico nao expande")
it("L21","lamina","21","B5","O tumor perturba a recirculacao linfocitaria: VEGF e a alteracao vascular reduzem ICAM-1 e VCAM-1 no endotelio e o PD-L1 encontra PD-1 no linfocito efetor que chega","T1","sem molecula de adesao o linfocito nao entra, e o que entra encontra sinal inibitorio na porta")
it("L22","lamina","22","B5","O tumor provoca infiltrado supressor: Treg, MDSC, macrofagos M2 e mastocitos, com CTLA-4, PD-L1, IL-10, TGF-beta e VEGF bloqueando a resposta efetora local","T4","o bloqueio nao vem de uma molecula so: o conjunto de celulas e citocinas forma um ambiente que desliga o efetor")
it("L23","lamina","23","B5","Exemplo das celulas supressoras: o mastocito intratumoral com PD-1 induz a dendritica a expressar IDO, que ativa Treg, degrada triptofano e reduz a proliferacao de linfocitos T","T2","a IDO e o elo: o mastocito nao mata o linfocito, ele muda a dendritica que decide a resposta")
it("F2p44","transcricao","Transcrição, p. 44-46","B5","O professor liga o infiltrado supressor ao prognostico: nao e a quantidade de leucocitos, e o tipo e a posicao deles no tumor","T1","um infiltrado rico em Treg e M2 acompanha pior evolucao, enquanto CTL na margem acompanha melhor",arquivo="F2",paginas=[44,46])
# B6 - a virada terapeutica
it("L24","lamina","24","B6","Se o tumor escapa a eliminacao inicial, a estimulacao cronica e a imunorregulacao tornam a evasao uma caracteristica do cancer","T1","a resposta cronica sem eliminacao e justamente o terreno que seleciona os mecanismos reguladores")
it("L25","lamina","25","B6","A mudanca de paradigma: em vez de mirar o tumor, mirar os mecanismos imunorreguladores (Nobel de 2018, Allison e Honjo)","T1","o alvo deixa de ser a celula tumoral e passa a ser o freio que impede o linfocito de agir")
it("L26","lamina","26","B6","O balanco de sinais entre APC e linfocito T: ativacao por CD28, ICOS, 4-1BB, GITR e OX-40; inibicao por CTLA-4, PD-1, LAG-3, TIGIT, TIM-3 e VISTA","T4","o conjunto dos sinais, e nao um deles, determina se o linfocito age ou desliga")
it("F2p52","transcricao","Transcrição, p. 52","B6","Os anticorpos anti-CTLA-4 e anti-PD-1/PD-L1 mudaram a historia natural de varios tumores, com o cancer de pulmao como exemplo; o limite e o custo","T1","bloquear a interacao inibitoria libera o linfocito efetor que ja estava ali, o que explica a resposta rapida",arquivo="F2",paginas=[52])
it("L27","lamina","27","B6","Niveis do escape e o que se tenta contra cada um: no inicio da resposta (dificulta apresentacao) vacinas, agonistas de TLR e citocinas; na expansao clonal (co-inibidores altos, co-estimuladores baixos) anticorpos monoclonais","T4","cada nivel do escape tem um ponto de ataque proprio, e e por isso que a aula organiza a terapia pelos niveis")
it("L28","lamina","28","B6","Na recirculacao linfocitaria o tumor se esconde por alteracoes vasculares, e as estrategias sao anti-VEGF, quimiocinas, bloqueio de enzimas, depleção de celulas reguladoras e CAR-T ou NK","T4","se o problema e o linfocito nao chegar, a solucao e abrir o vaso ou levar a celula efetora pronta")
json.dump(I,open("itens-b56.json","w"),ensure_ascii=False,indent=1);print(len(I))
