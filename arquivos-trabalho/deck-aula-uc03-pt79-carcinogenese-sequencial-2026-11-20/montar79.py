import json
d=json.load(open("lista.json"))
I=[]
for f in ("itens-b12.json","itens-b345.json","itens-prova.json"): I+=json.load(open(f))
d["itens"]=I; d["versao"]=2
d["o_que_a_aula_ensina"]=("Que a malignidade surge pelo acumulo ORDENADO de mutacoes, e nao por um evento unico: cada alteracao so se fixa sobre o clone "
 "que a anterior criou. O exemplo classico e o adenocarcinoma de colon, em que APC (com beta-catenina) poe a mucosa em risco e forma o adenoma, KRAS faz "
 "o adenoma crescer, p53 abre a passagem para o carcinoma e perda de SMAD e telomerase acompanham a metastase; as evidencias (idade, contiguidade, formas "
 "familiares, distribuicao, adenomas sincronicos) e os percentuais por estagio sustentam a ordem. Genes de reparo (MLH1, MSH2) e instabilidade de "
 "microssatelites aceleram todo o processo, e o pancreas mostra o mesmo modelo com outros genes.")
d["onde_se_encaixa"]=("Vem depois de 75 Biologia dos tumores e 76 Oncogenes e supressores (que dizem o que cada gene faz) e de 77/78 Carcinogenos (o que causa "
 "a mutacao): aqui entra a ORDEM. Abre 82 Angiogenese e metastases e 85 Telomeros e reparo, e e a base da pergunta de P4 sobre perfil molecular.")
d["o_que_lembrar"]=("A sequencia do colon com o gene de cada passo e o percentual que o sustenta; que p53 e o ponto de virada do adenoma para carcinoma; as "
 "evidencias de que a sequencia existe; que defeito de reparo e instabilidade de microssatelites aceleram o acumulo; a janela de 10 a 12 anos que permite "
 "rastreamento; e que o pancreas segue o mesmo modelo com KRAS, p16 e p53/BRCA2.")
d["clinica_e_tema"]=False; d["motivo_clinica"]=""
d["blocos"]=[
 {"id":"B1","laminas":[2],"papel":"principio","aprender":"O conceito de carcinogenese sequencial e os fatores envolvidos: reguladores do ciclo, genes de reparo e carcinogenos."},
 {"id":"B2","laminas":[3,4,5,6,7,9],"papel":"principio","aprender":"A progressao morfologica do colon: adenoma pediculado e sessil, graus de diferenciacao, displasia, adenoma unicriptal e displasia de alto grau ate o carcinoma invasor."},
 {"id":"B3","laminas":[8,15,16],"papel":"principio","aprender":"A sequencia molecular: APC, beta-catenina, KRAS, p53, SMAD e telomerase, com os percentuais por estagio, os genes por funcao e o papel do reparo e dos microssatelites."},
 {"id":"B4","laminas":[10,12,13],"papel":"principio","aprender":"As evidencias de que a sequencia existe: idade, contiguidade, formas familiares, distribuicao anatomica e adenomas sincronicos."},
 {"id":"B5","laminas":[14,17],"papel":"exemplo","ilustra":"B3","aprender":"A consequencia pratica (10 a 12 anos, rastreamento que reduz a incidencia) e o segundo exemplo, o pancreas com KRAS, p16 e p53/BRCA2."}]
d["laminas_sem_conteudo"]={"1":"capa com titulo e autor","11":"lamina sem texto (figura de transicao da sequencia)","18":"lamina final em branco"}
d["trechos"]={"F3":"2-36","F4":"1-2","F2":"1-2","F28":"67-68","F24":"570-573","F69":"329-330, 754","F48":"5","F49":"10-11","F58":"7-8","F59":"5-6","F60":"9-10","F14":"57"}
json.dump(d,open("lista.json","w"),ensure_ascii=False,indent=1); print(len(I))
