import json
d=json.load(open("lista.json")); I=[]
for f in ("itens-b1.json","itens-b2.json","itens-b34.json","itens-b56.json","itens-prova.json"): I+=json.load(open(f))
d["itens"]=I; d["versao"]=2
d["o_que_a_aula_ensina"]=("Por que o sistema imune, que reconhece tumores e molda o fenotipo deles, falha no paciente com cancer. A aula recapitula que resposta e "
 "tolerancia dependem do estado do tecido, revisa a hipotese da vigilancia (Burnet), a duvida (Prehn) e a prova experimental (Schreiber, Galon), e entao percorre "
 "os mecanismos de escape em dois grupos: os intrinsecos da celula tumoral (inativadores de complemento, perda de classe I pela beta-2-microglobulina, resistencia "
 "a apoptose, efeito Warburg que acidifica o meio) e os do microambiente (dendritica inibida, bloqueio da expansao clonal, recirculacao perturbada por VEGF e "
 "PD-L1, infiltrado de Treg, MDSC e macrofagos M2, IDO). Termina na virada terapeutica: mirar a imunorregulacao, e nao o tumor (Nobel de 2018).")
d["onde_se_encaixa"]=("Fecha o eixo de oncologia da P4 pela imunologia: depois de 75/76 (o que o tumor e e quais genes mudam) e de 79 (a ordem das mutacoes), aqui entra "
 "a relacao com o hospedeiro. Retoma a UC03 45 e 72 (ativacao de linfocitos T, CTLA-4 e Treg) e e a base da pergunta de P4 sobre microambiente e checkpoint.")
d["o_que_lembrar"]=("Que resposta ou tolerancia dependem do tecido e que as duas deixam memoria; o sneaking through; o paralelismo entre progressao e escape; a divisao "
 "entre escape intrinseco e do microambiente, com a perda de classe I pela beta-2-microglobulina e o resgate pelas NK; o infiltrado supressor (Treg, MDSC, M2, IDO); "
 "e por que bloquear CTLA-4 ou PD-1/PD-L1 libera o linfocito que ja estava la.")
d["clinica_e_tema"]=False; d["motivo_clinica"]=""
d["blocos"]=[
 {"id":"B1","laminas":[2,3,4],"papel":"motivacao","aprender":"Recapitulacao: resposta x tolerancia, o papel do estado do tecido e as ferramentas efetoras que o sistema teria contra o tumor."},
 {"id":"B2","laminas":[6,7,9,10,11,12,13],"papel":"principio","aprender":"A vigilancia imunologica: hipotese de Burnet, a duvida de Prehn, a prova de Schreiber (IFN-gama e linfocitos) e de Galon (infiltrado prediz evolucao), e as tres conclusoes."},
 {"id":"B3","laminas":[14,15,16],"papel":"principio","aprender":"Por que o sistema falha: crescer sem romper a homeostase (sneaking through), o paralelismo entre progressao e escape e a divisao dos mecanismos."},
 {"id":"B4","laminas":[17,18],"papel":"principio","aprender":"Escape intrinseco da celula tumoral: inativadores de complemento, perda de HLA de classe I, resistencia a apoptose e efeito Warburg."},
 {"id":"B5","laminas":[19,20,21,22,23],"papel":"principio","aprender":"Escape pelo microambiente: dendritica inibida, bloqueio da expansao clonal, recirculacao perturbada e infiltrado supressor com IDO."},
 {"id":"B6","laminas":[24,25,26,27,28],"papel":"exemplo","ilustra":"B5","aprender":"A virada terapeutica: mirar a imunorregulacao, o balanco de sinais entre APC e linfocito T e o que se tenta contra cada nivel do escape."}]
d["laminas_sem_conteudo"]={"1":"capa com titulo e autor","5":"divisoria 'O sistema imune lida com o cancer'","8":"recorte de artigo (Schwartz, 1975) sem conteudo proprio alem do debate ja coberto por L7","29":"lamina final sem texto"}
d["trechos"]={"F2":"2-58","F3":"1-2","F4":"1-2","F56":"4-5,8,10,14","F59":"5-6","F60":"8,10-14","F57":"11","F50":"10,16","F48":"7","F49":"12","F71":"1"}
json.dump(d,open("lista.json","w"),ensure_ascii=False,indent=1); print(len(I),"itens")
