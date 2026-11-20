import json,re,glob,os
SEC=["_Pathoma_03_Neoplasia_02_Carcinogenesis_2_Oncogenes","_Pathoma_03_Neoplasia_02_Carcinogenesis_3_Tumor_Suppressor_Genes",
 "_FirstAid_04_Pathology_03_Neoplasia_08_Oncogenes","_FirstAid_04_Pathology_03_Neoplasia_09_Tumor_suppressor_genes",
 "_Bootcamp_Pathology_02_Cellular_Injury_Neoplasia_08_Cell_Growth_Regulation","_Bootcamp_Pathology_02_Cellular_Injury_Neoplasia_09_Oncogenes_and_Tumor_Suppressor_Genes",
 "_OME_02_The_Cell_03_Inflammation_Neoplasia_07_Biology_of_Cancer","_OME_06_Inflammation_Neoplasia_05_Cell_Cycle",
 "_B_B_18_Pathology_01_General_11_Neoplasia"]
hy={}
tags=[]
for l in open("busca/secoes.jsonl"):
    d=json.loads(l); arq=os.path.basename(d["arquivo"])[:-4]
    if not any(arq.startswith(s) for s in SEC): continue
    tags.append(d["tag"])
    for ln in open(d["arquivo"]).read().splitlines()[1:]:
        m=re.match(r"(\d{10,}) (\S+) (.*)",ln)
        if not m: continue
        nid,yi,txt=m.groups()
        if yi.startswith(("1-","2-","3-")): hy[nid]=(yi,txt[:150])
print(len(tags),"secoes;",len(hy),"HY 1-3 unicos")
json.dump({"secoes":sorted(set(tags)),"hy":hy},open("hy-pool.json","w"),ensure_ascii=False,indent=1)
