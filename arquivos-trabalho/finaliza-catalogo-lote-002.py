"""Une as 50 aulas e cria fallback escrito para todo alvo sem figura."""
import json
from pathlib import Path
B=Path.home()/"NEBLI-privado/kenhub/referencia-externa/lote-002"
a=json.loads((B/"catalogo.json").read_text())["units"]
b=json.loads((B/"catalogo-b.json").read_text())["units"]
PT={
"organ-system-level-of-organization":"nível de organização em sistema de órgãos","nasal-vestibule":"vestíbulo nasal",
"lingual-tonsil":"tonsila lingual","oral-cavitis-propria":"cavidade oral propriamente dita",
"corpusculum-tactus":"corpúsculo tátil de Meissner","porus-sudoriferus":"poro sudoríparo","intramuscular-vein":"veia intramuscular",
"isthmus-of-uterus":"istmo do útero","anatomical-internal-orifice-of-uterus":"óstio interno do útero",
"frenulum-of-labia-minora":"frênulo dos lábios menores","fifth-finger":"dedo mínimo",
"middle-phalanges-of-the-hand":"falange média da mão","hypothenar-eminence":"músculos hipotenares",
"superior-glenohumeral-joint":"ligamento glenoumeral superior","coronoid-process":"processo coronoide da ulna",
"annular-ligament-of-the-radius":"ligamento anular do rádio","articular-cartilage-of-the-trochlea-and-trochlear-notch":"cartilagem articular do cotovelo",
"annular-ligaments":"ligamentos anulares dos dedos","trapeziotrapezoidal-interosseous-ligament":"ligamento interósseo trapeziotrapezoide",
"capitohamate-interosseous-ligament":"ligamento interósseo capitohamato","posterior-rami-of-spinal-nerves-c5-t2":"ramos posteriores dos nervos espinais C5–T2",
"ld":"nervo toracodorsal","muscular-branches-of-superficial-branch-of-radial-nerve":"ramos musculares do nervo radial",
"dorsal-radiocarpal-anastomosis":"anastomose radiocárpica dorsal","dorsal-carpal-arch-2":"arco carpal dorsal",
"femoral-trigone":"trígono femoral","gluteal-sulcus":"sulco glúteo","dorsum-of-foot":"dorso do pé","3rd-toe-2":"quarto dedo do pé",
"arteria-iliaca-externa":"artéria ilíaca externa","popliteal-vein":"veia poplítea",
"dorsal-metatarsal-veins-of-foot":"veias metatarsais dorsais","dorsal-digital-veins-of-foot-2":"veias digitais dorsais do pé",
"auricular-surface":"face auricular do ílio","iliac-tuberosity":"tuberosidade ilíaca","ischial-spine":"espinha isquiática",
"posterior-inferior-iliac-spine":"espinha ilíaca posteroinferior","lesser-trochanter":"trocânter menor do fêmur",
"acetabular-lip":"lábio acetabular","ligament-of-head-of-femur":"ligamento da cabeça do fêmur",
"gerdy-s-tubercle":"tubérculo de Gerdy","anterior-border-of-the-tibia":"borda anterior da tíbia",
"anterior-border-of-the-fibula":"borda anterior da fíbula","fibular-collateral-ligament":"ligamento colateral fibular",
"anterolateral-ligament":"ligamento anterolateral do joelho","suprapatellar-fat-pad":"coxim adiposo suprapatelar",
"anterior-articular-surface-for-calcaneus":"faceta anterior do tálus para o calcâneo",
"anterior-talar-articular-surface-of-calcaneus":"face articular talar anterior do calcâneo",
"cuboidal-articular-surface-of-calcaneus":"face articular cuboidea do calcâneo","body-of-calcaneus":"corpo do calcâneo",
"calcaneal-sulcus":"sulco do calcâneo",
}
for u in a+b:
 d=json.loads((Path(u["source_dir"])/"itens.json").read_text()); specs=[]
 for x in d["itens"]:
  if not x.get("sem_figura"): continue
  pt=PT.get(x["slug"],x["nome_en"])
  spec={"structure":x["slug"],"text":f"Entre as estruturas de {u['title'].lower()}, encontra-se {{{{c1::{pt}}}}}.",
        "extra":x["nome_en"]}
  old={"organ-system-level-of-organization":"khref-text:arteries-and-veins-of-cardiovascular-system:organ-system-level-of-organization",
       "femoral-trigone":"khref-text:body-surface-anatomy-of-female:femoral-trigone",
       "gluteal-sulcus":"khref-text:body-surface-anatomy-of-female:gluteal-sulcus",
       "superior-glenohumeral-joint":"khref-text:upper-arm-bones-and-ligaments:superior-glenohumeral-joint"}
  if x["slug"] in old: spec["reuse_id"]=old[x["slug"]]
  specs.append(spec)
 u["written_cards"]=specs
(B/"catalogo-50.json").write_text(json.dumps({"batch":2,"units":a+b},ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"units":len(a+b),"written":sum(len(x['written_cards']) for x in a+b)},ensure_ascii=False))
