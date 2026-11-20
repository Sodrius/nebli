import json,glob
d=json.load(open("lista.json"))
I=[]
for f in ("itens-b1.json","itens-b2.json","itens-b3.json","itens-b4.json","itens-ex.json","itens-prova.json","itens-res.json"):
    I+=json.load(open(f))
d["itens"]=I
d["versao"]=2
d["o_que_a_aula_ensina"]=("Como uma celula normal vira maligna no nivel molecular: o cancer e um processo microevolutivo clonal em que se acumulam "
 "alteracoes geneticas e epigeneticas em duas classes de genes criticos. Proto-oncogenes, por ganho de funcao dominante (mutacao pontual, amplificacao "
 "ou rearranjo), viram oncogenes que mantem ligado o sinal de proliferar (Ras, Myc, EGFR, HER2, BRAF, BCR-ABL); genes supressores, por perda de funcao "
 "recessiva nos dois alelos (mutacao, delecao ou silenciamento epigenetico), deixam de frear o ciclo e de disparar reparo e apoptose (Rb segurando E2F, "
 "p53 acionando p21 e BAX, p16 inibindo CDK4/6). Conhecer o gene alterado permite trocar a quimioterapia inespecifica pela terapia molecularmente dirigida.")
d["onde_se_encaixa"]=("Fecha o eixo de oncologia da P4: depois de 74 Epidemiologia e 75 Biologia dos tumores (o que o tumor e) e 77/78 Carcinogenos (o que "
 "causa a mutacao), esta aula diz em quais genes a mutacao importa; abre 79 Carcinogenese sequencial, 82 Angiogenese e metastases, 83 Metabolismo tumoral "
 "e 85 Telomeros e reparo, e retoma ciclo celular e transducao de sinal da UC01.")
d["o_que_lembrar"]=("Oncogene e ganho de funcao dominante (one-hit) e supressor e perda de funcao recessiva (two-hits, com o primeiro hit herdado nas formas "
 "familiares); os tres modos de ativar proto-oncogene; Ras travado em GTP; Rb/E2F e p53/p21/BAX como freios; p53 como gene mais mutado; e por que a terapia "
 "dirigida (imatinibe, trastuzumabe, inibidor de BRAF) e mais especifica que a quimioterapia.")
d["clinica_e_tema"]=False
d["motivo_clinica"]=""
d["blocos"]=[
 {"id":"B1","laminas":[2,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21],"papel":"principio",
  "aprender":"O cancer como processo microevolutivo clonal: propriedades da celula tumoral, acumulo de mutacoes, origem monoclonal e incidencia pela idade."},
 {"id":"B2","laminas":[22,23,24,25,26,27,28,29,30,31],"papel":"principio",
  "aprender":"Proto-oncogene e oncogene: descoberta por virus tumorais, experimento de Weinberg com Ras, ganho de funcao dominante, os tres modos de ativacao e as classes de proteinas."},
 {"id":"B3","laminas":[32,33,34,35],"papel":"principio",
  "aprender":"Genes supressores de tumor: perda de funcao recessiva, two-hits e inativacao epigenetica; Rb e o ponto de restricao, p53 como guardiao do genoma."},
 {"id":"B4","laminas":[36,37,38,39,40,41,42],"papel":"exemplo","ilustra":"B2",
  "aprender":"Terapia dirigida contra o evento molecular: BCR-ABL e imatinibe, HER2 e trastuzumabe, BRAF e inibidor; cada caso ilustra o oncogene do qual o tumor depende."},
 {"id":"B5","laminas":[],"papel":"motivacao",
  "aprender":"Contexto historico da quimioterapia (gas mostarda), que situa por que a terapia tradicional e inespecifica."}]
d["laminas_sem_conteudo"]={"1":"capa com titulo e bibliografia","3":"objetivos da aula, sem conteudo proprio","12":"figura de transicao repetindo a pergunta da L13"}
d["trechos"]={"F73":"1127-1130, 1138-1152, 1166-1172","F14":"57","F24":"549-558","F28":"65","F62":"1-9","F2":"1-2","F60":"1-2","F47":"5,7,16-17","F48":"7-8","F54":"5","F55":"6-8,10,14","F56":"4,8-9,12-13","F57":"7,10-11","F58":"4-6,11","F59":"8-10,12,14-15,17-18"}
json.dump(d,open("lista.json","w"),ensure_ascii=False,indent=1)
print(len(I))
