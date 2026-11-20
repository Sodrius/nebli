import json
d=json.load(open("lista.json"))
def it(id_,ref,saber,tipo,porque,paginas):
    d["itens"].append({"id":id_,"fonte":"livro","ref":ref,"bloco":"B1","saber":saber,"tipo":tipo,"porque":porque,"fora":"","arquivo":"F73","paginas":paginas})
it("AB1127","Alberts cap. 20, p. 1127","Cancer se define por duas propriedades herdaveis: proliferar contra os controles normais e invadir e colonizar territorios de outras celulas","T1","proliferar sem invadir ainda e tumor benigno e cura com retirada local; a invasao e o que abre vasos e metastase, e a metastase e o que mata",[1127])
it("AB1128","Alberts cap. 20, p. 1128-1129","Na LMC o ponto exato de quebra da translocacao e identico em todas as celulas leucemicas de um paciente e diferente entre pacientes","T1","so um acidente unico numa unica celula explica o mesmo ponto de quebra em todas as celulas do clone, o que prova a origem monoclonal",[1128,1129])
it("AB1130","Alberts cap. 20, p. 1130","O cancer aparece decadas depois da exposicao (tabagismo, bombas atomicas, carcinogeno ocupacional)","T1","o agente da apenas o primeiro passo; as mutacoes seguintes sao raras e precisam ser selecionadas ao longo de muitas divisoes",[1130])
it("AB1138","Alberts cap. 20, p. 1138","Atributos do cancer no Alberts: cresce e divide quando nao deve, invade e metastatiza, sobrevive ao estresse, e instavel genetica e epigeneticamente e escapa da senescencia replicativa","T4","sao os controles mantidos pelos genes criticos, e por isso o deck ensina cada gene pelo controle que ele perde",[1138])
json.dump(d,open("lista.json","w"),ensure_ascii=False,indent=1)
print(len(d["itens"]))
