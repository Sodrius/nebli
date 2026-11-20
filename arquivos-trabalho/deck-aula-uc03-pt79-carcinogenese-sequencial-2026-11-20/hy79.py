import json,re,os
SEC=["_FirstAid_09_Gastrointestinal_04_Pathology_30_","_Bootcamp_Gastroenterology_09_Large_Intestine_14_",
     "_Pathoma_10_GI_09_Colorectal_Carcinoma","_FirstAid_09_Gastrointestinal_04_Pathology_27_Polyposis",
     "_FirstAid_01_Biochem_01_Molecular_07_DNA_repair_02_Single_strand_Mismatch_Repair",
     "_SketchyPath_05_GI_03_Colorectal_Anal_Disorders_03_Colorectal_Polyps_Cancer"]
hy={};tags=[]
for l in open("busca/secoes.jsonl"):
    d=json.loads(l);arq=os.path.basename(d["arquivo"])[:-4]
    if not any(arq.startswith(s) for s in SEC): continue
    tags.append(d["tag"])
    for ln in open(d["arquivo"]).read().splitlines()[1:]:
        m=re.match(r"(\d{10,}) (\S+) (.*)",ln)
        if m and m.group(2).startswith(("1-","2-","3-")): hy[m.group(1)]=(m.group(2),m.group(3)[:140])
E=[("adenoma-carcinoma sequence","é a sequência que a aula ensina, item L8 e F3p16"),
 ("APC","APC é o primeiro gene da sequência (lâmina 8 e cruzadas)"),
 ("KRAS mutations lead to polyp","KRAS faz o adenoma crescer, passo 3 da sequência"),
 ("p53 gene or loss of heterozygosity","p53 e perda de SMAD são o passo do carcinoma (lâmina 16)"),
 ("chromosomal instability pathway","a via do APC é a que a aula descreve no cólon"),
 ("microsatellite instability pathway","instabilidade de microssatélites é a via alternativa que a transcrição p. 32 explica"),
 ("Microsatellites are repeating","definição que o item F3p32 pede"),
 ("mismatch repair","genes de reparo MLH1/MSH2, cobrados em prova (P3 2015 2.2 e P4 2024)"),
 ("MSH2","MSH2 e MLH1 são os genes de reparo que a lâmina 15 nomeia"),
 ("Lynch syndrome","HNPCC é a forma familiar que a lâmina 12 cita como evidência"),
 ("Familial adenomatous polyposis","PAF é a outra forma familiar citada na lâmina 12"),
 ("two-hit hypothesis","o two-hit explica a forma familiar da sequência"),
 ("Adenomatous colonic polyps","adenoma como lesão precursora, eixo do bloco morfológico"),
 ("β-catenina","beta-catenina faz par com APC no passo inicial"),
 ("β-catenin","beta-catenina faz par com APC no passo inicial"),
 ("negative regulator of β-catenin","mecanismo do APC na via Wnt, que a aula cita como par"),
 ("Colonic polyps are grossly","pediculado x séssil, item L3 da aula"),
 ("CpG island hypermethylation","via serrilhada com hipermetilação e BRAF, variante do mesmo acúmulo"),
 ]
F=[("Left -sided","fora: apresentação clínica do colorretal por lado, assunto de gastroenterologia"),
 ("Right -sided","fora: apresentação clínica do colorretal por lado, assunto de gastroenterologia"),
 ("TNM","fora: estadiamento é da aula 74"),("CEA","fora: marcador tumoral, assunto da aula 74"),
 ("Screening","fora: conduta de rastreamento por idade; a aula só usa o princípio da janela de 10-12 anos"),
 ("Screen patients","fora: conduta de rastreamento, assunto clínico"),
 ("Risk factors","fora: fatores de risco epidemiológicos, assunto da aula 74"),
 ("peak incidence","fora: epidemiologia, aula 74"),("3rd most common","fora: epidemiologia, aula 74"),
 ("iron deficiency","fora: quadro clínico do colorretal"),("napkin-ring","fora: achado macroscópico clínico"),
 ("apple core","fora: achado radiológico, assunto de radiologia"),
 ("metastasizes to the liver","fora: metástase é da aula 82"),
 ("NSAIDs","fora: conduta/quimioprevenção, fora de aula de processo"),
 ("COX-2","fora: alvo de quimioprevenção, conduta fora da aula"),
 ("Gardner","fora: síndrome específica, não citada na aula"),("Turcot","fora: síndrome específica, não citada na aula"),
 ("Peutz","fora: síndrome específica, não citada na aula"),("Juvenile polyposis","fora: síndrome específica, não citada na aula"),
 ("MUTYH","fora: síndrome específica, não citada na aula"),
 ("Hyperplastic","fora: pólipo não neoplásico, assunto de gastroenterologia"),
 ("V/Q","fora: falso positivo de 'mismatch' (ventilação-perfusão)"),
 ("ventilation","fora: falso positivo de 'mismatch'"),("dead space","fora: falso positivo de 'mismatch'"),
 ("endometrial","fora: espectro de tumores da Lynch, detalhe clínico"),
 ("rectosigmoid","fora: localização mais comum, detalhe clínico"),
 ("always involves the rectum","fora: detalhe clínico da PAF"),
 ("proximal colon","fora: detalhe clínico da Lynch"),
 ("80% of patients","fora: risco clínico da Lynch, detalhe de conduta"),
 ("family history","fora: epidemiologia e risco familiar, aula 74"),
 ]
dec={}
for nid,(y,t) in hy.items():
    tl=t.lower()
    for k,m in F:
        if k.lower() in tl: dec[nid]=m;break
    else:
        for k,m in E:
            if k.lower() in tl: dec[nid]="entra";break
        else: dec[nid]="fora: não toca item da lista desta aula"
ent=[n for n,v in dec.items() if v=="entra"]
json.dump({"secoes":sorted(set(tags)),"decisoes":dec,"motivos_entra":{n:hy[n][1] for n in ent}},open("busca/varredura-anking.json","w"),ensure_ascii=False,indent=1)
json.dump({n:hy[n] for n in hy},open("hy-pool.json","w"),ensure_ascii=False,indent=1)
print("HY:",len(hy),"| entram:",len(ent))
for n in ent: print(" ",n,hy[n][1][:100])
