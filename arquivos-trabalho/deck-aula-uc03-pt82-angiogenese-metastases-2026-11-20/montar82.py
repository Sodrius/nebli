import json
d=json.load(open("lista.json")); I=[]
for f in ("itens-b1.json","itens-b2.json","itens-b34.json","itens-b5.json","itens-b6.json"): I+=json.load(open(f))
d["itens"]=I; d["versao"]=2
d["o_que_a_aula_ensina"]=("Como a neoplasia, depois de reunir as mutações que garantem crescimento local, resolve os dois problemas seguintes: nutrir-se e sair do lugar. "
 "A angiogênese é obrigatória porque sem vaso o tumor não passa de 2 mm; ela usa a mesma maquinaria do reparo, e o que muda é o saldo entre fatores pró e "
 "antiangiogênicos, com o VEGF no evento inicial e o HIF-1 ligando hipóxia a VEGF. O excesso de pró gera um vaso imaturo, fenestrado e de revestimento incompleto, "
 "que nutre mal e, justamente por isso, facilita a intravasação — daí a terapia antiangiogênica buscar normalizar o vaso, não destruí-lo. A segunda metade percorre a "
 "cascata: soltar-se (E-caderina), degradar a membrana basal (metaloproteinases), migrar pela matriz, cair na circulação e sobreviver nela (anoikis, agregado com "
 "plaquetas) e instalar-se no órgão que o homing determina (integrinas por território vascular, CCR7 e CXCR4).")
d["onde_se_encaixa"]=("Fecha o eixo de oncologia da P4: depois de 75/76 (o que o tumor é e quais genes mudam), 79 (a ordem das mutações) e 81 (a relação com o sistema imune), "
 "aqui entram as duas últimas marcas do câncer — indução de angiogênese e ativação de invasão e metástase. Retoma a UC02 Histologia 05 (interação epitélio-conjuntivo e "
 "metástase), cujos cards entram associados a este deck, e as aulas de inflamação e reparo da UC03 P1 e P2.")
d["o_que_lembrar"]=("O limite de 2 mm e que o gargalo é nutriente, não oxigênio; que a angiogênese é o mesmo programa do reparo; o saldo entre pró e antiangiogênicos e os "
 "três modos de agir dos inibidores endógenos; VEGF no evento inicial e HIF-1 na hipóxia; por que o vaso tumoral é ruim e por que isso ajuda a metástase; normalização "
 "vascular e por que o antiangiogênico não vai sozinho; bevacizumabe contra o ligante e sorafenibe/sunitinibe contra o receptor; as quatro etapas da invasão com "
 "E-caderina e metaloproteinase; invasão × metástase; as três vias de disseminação; anoikis; e o homing com as integrinas de cada território e o CXCR4.")
d["clinica_e_tema"]=False; d["motivo_clinica"]=""
d["blocos"]=[
 {"id":"B1","laminas":[2,3,4,5],"papel":"principio","aprender":"Por que a angiogênese é obrigatória: o limite de 2 mm, o gargalo de nutriente, a mesma maquinaria do reparo e a diferença de arquitetura entre vaso normal e tumoral."},
 {"id":"B2","laminas":[6,7,8,9,10,11,12,25,26,27],"papel":"principio","aprender":"O equilíbrio de moduladores: pró e antiangiogênicos, os três modos de ação dos inibidores endógenos, o VEGF como evento inicial, HIF-1 na hipóxia e o gatilho angiogênico."},
 {"id":"B3","laminas":[21,22,23,24,40,41,42,43],"papel":"principio","aprender":"O vaso tumoral imaturo e o conceito de normalização vascular, com a razão de o antiangiogênico nunca ir sozinho."},
 {"id":"B4","laminas":[13,14,15,16,17,18,19,20],"papel":"exemplo","ilustra":"B2","aprender":"A terapia antiangiogênica: bevacizumabe contra o VEGF, sorafenibe e sunitinibe contra o receptor, e a necrose tumoral como efeito."},
 {"id":"B5","laminas":[28,30,31,32,33,34,35],"papel":"principio","aprender":"A invasão local em quatro etapas, com E-caderina na primeira e metaloproteinase na segunda, e a importância clínica da ressecabilidade."},
 {"id":"B6","laminas":[29,36,37,38,39],"papel":"principio","aprender":"A cascata metastática: ineficiência, sobrevivência na circulação, as três vias de disseminação e o homing que explica o organotropismo."}]
d["laminas_sem_conteudo"]={str(n):"lâmina só com figura, cuja leitura está na fala registrada nos itens da transcrição" for n in (5,10,11,12,13,16,17,18,19,21,22,23,25,26,30,31,37,38,39,40,41,42,43)}
d["laminas_sem_conteudo"]["1"]="capa com título e autor"
d["trechos"]={"F1":"1-43","F3":"1-87","F2":"1-2","F4":"1-2","F25":"590-599","F56":"14","F57":"3-4,10-12","F58":"7-8","F59":"5-6","F60":"8,11-14","F29":"trecho de angiogênese e metástase","F65":"capítulo de neoplasia"}
json.dump(d,open("lista.json","w"),ensure_ascii=False,indent=1); print(len(I),"itens")
