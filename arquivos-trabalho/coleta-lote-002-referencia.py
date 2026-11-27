"""Coleta serial e invisível das próximas 25 aulas oficiais da Referência Kenhub."""
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path

BASE=Path.home()/"NEBLI-privado/kenhub/referencia-externa"
OUT=BASE/"lote-002"; OUT.mkdir(parents=True,exist_ok=True)

def u(slug,title,module,module_slug,module_order,section,section_order,unit_order,folder):
 return {"slug":slug,"title":title,"domain":"Anatomia","domain_order":1,"module":module,
  "module_slug":module_slug,"module_order":module_order,"section":section,"section_order":section_order,
  "unit_order":unit_order,"source_dir":str(BASE/"anatomia"/f"{module_order:02d}-{module_slug}"/folder)}

units=[
u("anatomy-of-nervous-system","Sistema nervoso","Conceitos básicos","conceitos-basicos",1,"Introdução aos outros sistemas",3,2,"11-sistema-nervoso"),
u("anatomy-of-respiratory-system","Sistema respiratório","Conceitos básicos","conceitos-basicos",1,"Introdução aos outros sistemas",3,3,"12-sistema-respiratorio"),
u("anatomy-of-digestive-system","Sistema digestório","Conceitos básicos","conceitos-basicos",1,"Introdução aos outros sistemas",3,4,"13-sistema-digestorio"),
u("anatomy-urinary-system","Sistema urinário","Conceitos básicos","conceitos-basicos",1,"Introdução aos outros sistemas",3,5,"14-sistema-urinario"),
u("organs-endocrine-system","Sistema endócrino","Conceitos básicos","conceitos-basicos",1,"Introdução aos outros sistemas",3,6,"15-sistema-endocrino"),
u("anatomy-of-integumentary-system","Sistema tegumentar","Conceitos básicos","conceitos-basicos",1,"Introdução aos outros sistemas",3,7,"16-sistema-tegumentar"),
u("lymphatic-system","Sistema linfático","Conceitos básicos","conceitos-basicos",1,"Introdução aos outros sistemas",3,8,"17-sistema-linfatico"),
u("anatomy-femalereproductive-system","Sistema reprodutor feminino","Conceitos básicos","conceitos-basicos",1,"Introdução aos outros sistemas",3,9,"18-sistema-reprodutor-feminino"),
u("anatomy-malereproductive-system","Sistema reprodutor masculino","Conceitos básicos","conceitos-basicos",1,"Introdução aos outros sistemas",3,10,"19-sistema-reprodutor-masculino"),
u("regions-of-the-upper-limb","Regiões do membro superior","Membro superior","membro-superior",2,"Visão geral",1,1,"01-regioes-membro-superior"),
u("main-bones-of-found-on-upper-extremity","Principais ossos do membro superior","Membro superior","membro-superior",2,"Visão geral",1,2,"02-principais-ossos"),
u("main-muscles-of-upper-limb","Principais músculos do membro superior","Membro superior","membro-superior",2,"Visão geral",1,3,"03-principais-musculos"),
u("major-veins-of-upper-and-lower-limbs","Principais veias do membro superior","Membro superior","membro-superior",2,"Visão geral",1,5,"05-principais-veias"),
u("main-nerves-found-in-upper-limb","Principais nervos do membro superior","Membro superior","membro-superior",2,"Visão geral",1,6,"06-principais-nervos"),
u("the-clavicle","Clavícula","Membro superior","membro-superior",2,"Ombro e braço",2,1,"07-clavicula"),
u("anatomy-glenohumeral-joint","Articulação do ombro (glenoumeral)","Membro superior","membro-superior",2,"Ombro e braço",2,3,"09-articulacao-ombro"),
u("upper-arm-muscles","Músculos do braço e do ombro","Membro superior","membro-superior",2,"Ombro e braço",2,4,"10-musculos-braco-ombro"),
u("forearm-bones-and-ligaments","Rádio e ulna","Membro superior","membro-superior",2,"Cotovelo e antebraço",3,1,"11-radio-ulna"),
u("anatomy-elbow-joint","Articulação do cotovelo","Membro superior","membro-superior",2,"Cotovelo e antebraço",3,2,"12-articulacao-cotovelo"),
u("forearm-flexor-muscles","Compartimento anterior do antebraço","Membro superior","membro-superior",2,"Cotovelo e antebraço",3,3,"13-flexores-antebraco"),
u("forearm-extensor-muscles","Compartimento posterior do antebraço","Membro superior","membro-superior",2,"Cotovelo e antebraço",3,4,"14-extensores-antebraco"),
u("hand-bones-and-ligaments","Ossos do punho e da mão","Membro superior","membro-superior",2,"Punho e mão",4,1,"15-ossos-punho-mao"),
u("carpal-bones","Ligamentos do punho e da mão","Membro superior","membro-superior",2,"Punho e mão",4,2,"16-ligamentos-punho-mao"),
u("hand-muscles","Músculos da mão","Membro superior","membro-superior",2,"Punho e mão",4,3,"17-musculos-mao"),
u("upper-arm-nerves-vessels","Vasos sanguíneos do braço e do ombro","Membro superior","membro-superior",2,"Vasos e nervos",5,1,"18-vasos-braco-ombro"),
]
catalog={"batch":2,"units":units}
(OUT/"catalogo.json").write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+"\n")
for i,x in enumerate(units,1):
 p=Path(x["source_dir"])
 if not (p/"itens.json").exists():
  rel=p.relative_to(Path.home()/"NEBLI-privado/kenhub")
  print(f"[{i:02d}/25] coletando {x['slug']}",flush=True)
  subprocess.run([sys.executable,"-m","nebli.kenhub.coleta",x["slug"],str(rel.parent),rel.name],check=True)
 rel=p.relative_to(Path.home()/"NEBLI-privado/kenhub")
 subprocess.run([sys.executable,"-m","nebli.kenhub.coleta_texto",str(rel)],check=True)
print(OUT/"catalogo.json")
