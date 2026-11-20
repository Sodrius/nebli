import json
d=json.load(open("lista.json"))
I=d["itens"]
# 1) laminas em par: criar item irmao para a segunda pagina
def clone(src,novo_id,ref,saber=None):
    base=[x for x in I if x["id"]==src][0]
    n=dict(base); n["id"]=novo_id; n["ref"]=ref
    if saber: n["saber"]=saber
    I.append(n)
clone("L23","L24","24","A descoberta de Rous: o virus do sarcoma de galinha e suficiente para induzir tumor em outra ave")
clone("L37","L38","38","Na LMC 90 por cento dos portadores tem o cromossomo Philadelphia e produzem a proteina anormal BCR-ABL")
clone("L40","L41","41","HER2 superexpresso em 20 a 30 por cento dos canceres de mama e tambem em ovario; tratamento com trastuzumabe e com inibidores de tirosina quinase (lapatinibe, canertinibe)")
for x in I:
    if x["id"]=="L23": x["ref"]="23"
    if x["id"]=="L37": x["ref"]="37"
    if x["id"]=="L40": x["ref"]="40"
# 2) paginas sem conteudo novo
F3rep={**{n:"repete a lamina II correspondente (mesmo conteudo, versao I do slide)" for n in
      [1,2,3,4,5,6,7,8,9,10,11,12,13,17,18,19,20,21,22,33,36,37,38,39,40,41,43,48]}}
F3rep[1]="capa com autor e contato"; F3rep[48]="bibliografia da aula (Lodish cap. 24 e Alberts cap. 20), ja registrada em fontes.json"
F73rep={n:"pagina de figura, legenda ou continuidade do texto ja coberto pelos itens do capitulo" for n in
       [1131,1132,1133,1134,1135,1136,1137,1145,1146,1147,1148,1153,1154,1155,1156,1157,1158,1159,1160,1161,1162,1163,1164,1165,1167,1168]}
F73rep.update({n:"secao lida e coberta por outro item do mesmo trecho" for n in [1139,1140,1141,1142,1143,1144,1149,1150,1151,1152,1166]})
F24rep={549:"objetivos e introducao, cobertos por L4 e L6",550:"acumulo gradual de mutacoes, coberto por L14 e L16",
 551:"benigno x maligno, coberto por L11",552:"6-7 eventos em 20-40 anos, coberto por L16",
 554:"experimento de Rous e Bishop/Varmus, coberto por L23 e L25",556:"classes de proteinas de oncogenes, coberto por L30"}
F62rep={n:"secao de ensaios clinicos e linhas de tratamento do HER2, fora do recorte da aula (mecanismo)" for n in [3,4,7,8]}
F62rep[9]="lista de referencias bibliograficas"
provrep={"F47":{7:"comentario sobre vimentina e marcadores, assunto da aula 75"},
 "F55":{8:"questoes de estadiamento e de terapias, assunto das aulas 74 e 81",10:"mecanismos diretos e indiretos de virus, assunto da aula 78"},
 "F57":{10:"testes de microbiologia sobre virus oncogenicos, assunto da aula 78",11:"continuacao dos testes de virus oncogenicos (aula 78)"},
 "F58":{6:"defeitos de reparo e imunobiologicos, assuntos das aulas 85 e 81",11:"testes de carcinogenos biologicos, assunto da aula 78"},
 "F59":{8:"descricao tomografica e perfil molecular do caso, assunto de radiologia e da aula 79",12:"alteracoes metabolicas e caquexia, assunto da aula 83",
        17:"hepatite B e carcinogenese hepatica, assunto da aula 78",18:"criterios de correcao da questao de carcinogenos biologicos (aula 78)"}}
sem={"F3":{str(k):v for k,v in F3rep.items()},"F73":{str(k):v for k,v in F73rep.items()},
     "F24":{str(k):v for k,v in F24rep.items()},"F62":{str(k):v for k,v in F62rep.items()}}
for fid,m in provrep.items(): sem[fid]={str(k):v for k,v in m.items()}
d["paginas_sem_conteudo"]=sem
d["itens"]=I
json.dump(d,open("lista.json","w"),ensure_ascii=False,indent=1)
print(len(I))
