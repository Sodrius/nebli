"""Coleta as aulas 26–50 da leva 002, serial e invisivelmente."""
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
BASE=Path.home()/"NEBLI-privado/kenhub/referencia-externa"; OUT=BASE/"lote-002"; OUT.mkdir(parents=True,exist_ok=True)
def u(slug,title,module,module_slug,module_order,section,section_order,unit_order,folder):
 return {"slug":slug,"title":title,"domain":"Anatomia","domain_order":1,"module":module,"module_slug":module_slug,
 "module_order":module_order,"section":section,"section_order":section_order,"unit_order":unit_order,
 "source_dir":str(BASE/"anatomia"/f"{module_order:02d}-{module_slug}"/folder)}
units=[
u("the-brachial-plexus","Plexo braquial","Membro superior","membro-superior",2,"Vasos e nervos",5,2,"19-plexo-braquial"),
u("nerves-of-the-arm-and-shoulder","Nervos do braço e do ombro","Membro superior","membro-superior",2,"Vasos e nervos",5,3,"20-nervos-braco-ombro"),
u("forearm-nerves-vessels","Vasos sanguíneos e nervos do cotovelo e antebraço","Membro superior","membro-superior",2,"Vasos e nervos",5,4,"21-vasos-nervos-cotovelo-antebraco"),
u("hand-nerves-vessels","Vasos sanguíneos e nervos da mão","Membro superior","membro-superior",2,"Vasos e nervos",5,5,"22-vasos-nervos-mao"),
u("regions-of-the-lower-limb","Regiões do membro inferior","Membro inferior","membro-inferior",3,"Visão geral",1,1,"01-regioes-membro-inferior"),
u("main-bones-found-on-lower-limb","Principais ossos dos membros inferiores","Membro inferior","membro-inferior",3,"Visão geral",1,2,"02-principais-ossos"),
u("main-muscles-of-lower-limb","Principais músculos dos membros inferiores","Membro inferior","membro-inferior",3,"Visão geral",1,3,"03-principais-musculos"),
u("main-arteries-found-in-lower-limb","Principais artérias do membro inferior","Membro inferior","membro-inferior",3,"Visão geral",1,4,"04-principais-arterias"),
u("main-veins-of-the-lower-limb","Principais veias dos membros inferiores","Membro inferior","membro-inferior",3,"Visão geral",1,5,"05-principais-veias"),
u("main-nerves-found-in-lower-limb","Principais nervos do membro inferior","Membro inferior","membro-inferior",3,"Visão geral",1,6,"06-principais-nervos"),
u("hip-bone","Osso do quadril","Membro inferior","membro-inferior",3,"Anca (quadril) e coxa",2,1,"07-osso-quadril"),
u("anatomy-bones-femur","Fêmur","Membro inferior","membro-inferior",3,"Anca (quadril) e coxa",2,2,"08-femur"),
u("anatomy-hip-joint","Articulação coxofemoral","Membro inferior","membro-inferior",3,"Anca (quadril) e coxa",2,3,"09-articulacao-coxofemoral"),
u("muscles-pelvis-hip-femur","Músculos do quadril e da coxa","Membro inferior","membro-inferior",3,"Anca (quadril) e coxa",2,4,"10-musculos-quadril-coxa"),
u("bones-knee-tibia-fibula","Tíbia e fíbula","Membro inferior","membro-inferior",3,"Joelho e perna",3,1,"11-tibia-fibula"),
u("anatomy-knee-joint","Articulação do joelho","Membro inferior","membro-inferior",3,"Joelho e perna",3,2,"12-articulacao-joelho"),
u("muscles-tibia-fibula","Músculos da perna","Membro inferior","membro-inferior",3,"Joelho e perna",3,3,"13-musculos-perna"),
u("foot-bones-and-ligaments","Ossos do pé","Membro inferior","membro-inferior",3,"Tornozelo e pé",4,1,"14-ossos-pe"),
u("the-talus","Tálus","Membro inferior","membro-inferior",3,"Tornozelo e pé",4,2,"15-talus"),
u("the-calcaneus","Calcâneo","Membro inferior","membro-inferior",3,"Tornozelo e pé",4,3,"16-calcaneo"),
u("anatomy-ankle-joint","Articulação do tornozelo","Membro inferior","membro-inferior",3,"Tornozelo e pé",4,4,"17-articulacao-tornozelo"),
u("ligaments-of-the-foot","Articulações e ligamentos do pé","Membro inferior","membro-inferior",3,"Tornozelo e pé",4,5,"18-ligamentos-pe"),
u("muscles-foot","Músculos do pé","Membro inferior","membro-inferior",3,"Tornozelo e pé",4,6,"19-musculos-pe"),
u("nerves-vessels-pelvis-thigh","Nervos e vasos do quadril e da coxa","Membro inferior","membro-inferior",3,"Vasos e nervos",5,1,"20-nervos-vasos-quadril-coxa"),
u("the-femoral-artery-and-its-branches","Artéria femoral e os seus ramos","Membro inferior","membro-inferior",3,"Vasos e nervos",5,2,"21-arteria-femoral"),
]
(OUT/"catalogo-b.json").write_text(json.dumps({"batch":2,"units":units},ensure_ascii=False,indent=2)+"\n")
for i,x in enumerate(units,26):
 p=Path(x["source_dir"]); rel=p.relative_to(Path.home()/"NEBLI-privado/kenhub")
 if not (p/"itens.json").exists():
  print(f"[{i:02d}/50] coletando {x['slug']}",flush=True)
  subprocess.run([sys.executable,"-m","nebli.kenhub.coleta",x["slug"],str(rel.parent),rel.name],check=True)
 subprocess.run([sys.executable,"-m","nebli.kenhub.coleta_texto",str(rel)],check=True)
print(OUT/"catalogo-b.json")
