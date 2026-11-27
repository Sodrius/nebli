"""Cura local e reprodutível dos fallbacks sem figura do lote 007."""
from __future__ import annotations

import json
from pathlib import Path

from nebli.kenhub.fallbacks_locais import validar

ROOT=Path.home()/"NEBLI-privado/kenhub/referencia-externa/lote-007"
CAT=ROOT/"catalogo-50.json"; REPORT=ROOT/"catalogo-50.fallbacks.json"

TEXT={
"arteria-iliaca-externa":"A artéria que continua como femoral após atravessar o ligamento inguinal é a {{c1::artéria ilíaca externa}}.",
"lesser-trochanter":"A projeção posteromedial do fêmur que recebe a inserção do iliopsoas é o {{c1::trocânter menor}}.",
"popliteal-vein":"A veia que acompanha a artéria poplítea e continua como femoral após o hiato do adutor é a {{c1::veia poplítea}}.",
"flexor-retinaculum-of-the-foot":"A faixa fibrosa entre o maléolo medial e o calcâneo que forma o teto do túnel do tarso é o {{c1::retináculo dos flexores do pé}}.",
"biventer-lobule":"O lóbulo da face inferior do cerebelo situado lateralmente à tonsila cerebelar é o {{c1::lóbulo biventre}}.",
"body-of-hyoid":"A porção central do hioide que une os cornos direitos aos esquerdos é o {{c1::corpo do hioide}}.",
"isthmus-of-uterus":"A porção estreita do útero situada entre o corpo e o colo é o {{c1::istmo do útero}}.",
"intertubercular-sulcus":"O sulco do úmero que aloja o tendão da cabeça longa do bíceps braquial é o {{c1::sulco intertubercular}}.",
"urethral-gland":"A glândula exócrina da parede uretral que secreta muco no lúmen é a {{c1::glândula uretral}}.",
"collagn-fibril":"As unidades colágenas que se agregam para formar fibras colágenas são as {{c1::fibrilas de colágeno}}.",
"chondrogenic-layer-of-perichondrium":"A camada interna do pericôndrio que origina condroblastos é a {{c1::camada condrogênica}}.",
"sharpey-s-fibers":"Os feixes colágenos que ancoram o periósteo ao osso são as {{c1::fibras de Sharpey}}.",
"mixed-spicule-of-bone-and-cartilage-matrix":"A trabécula da ossificação endocondral que contém cartilagem calcificada recoberta por osso é a {{c1::espícula mista de matriz óssea e cartilaginosa}}.",
"resorption-bay-of-howship":"A depressão da superfície óssea que aloja osteoclastos durante a reabsorção é a {{c1::lacuna de Howship}}.",
"perineurial-cell":"A célula que forma as lamelas do perineuro ao redor de um fascículo nervoso é a {{c1::célula perineural}}.",
"central-canal-of-the-brainstem":"O canal que continua o canal central da medula espinal na porção fechada do bulbo é o {{c1::canal central do bulbo}}.",
"inferior-vestibular-nucleus":"O núcleo vestibular que se estende caudalmente pelo bulbo e recebe aferências do nervo vestibular é o {{c1::núcleo vestibular inferior}}.",
}
REUSE={
"arteria-iliaca-externa":"khref-text:main-arteries-found-in-lower-limb:arteria-iliaca-externa",
"popliteal-vein":"khref-text:main-veins-of-the-lower-limb:popliteal-vein",
"isthmus-of-uterus":"khref-text:anatomy-femalereproductive-system:isthmus-of-uterus",
}

data=json.loads(CAT.read_text()); rep=json.loads(REPORT.read_text())
data["canonical_updates"]=[
    {"stable_id":REUSE[slug],"text":TEXT[slug],"extra":slug.replace("-"," ").title()}
    for slug in ("arteria-iliaca-externa","popliteal-vein","isthmus-of-uterus")
]
pending={(x["unit"],x["slug"]) for x in rep["resultados"] if x["status"]=="pendente"}
done=set(); reuses=0
for unit in data["units"]:
    payload=json.loads((Path(unit["source_dir"])/"itens.json").read_text())
    current={x["structure"]:x for x in unit.get("written_cards",[])}
    for item in payload["itens"]:
        key=(unit["slug"],item["slug"])
        if key not in pending: continue
        slug=item["slug"]
        if slug not in TEXT: raise SystemExit(f"sem formulação: {key}")
        if errs:=validar(TEXT[slug]): raise SystemExit(f"G48 {slug}: {errs}")
        spec={"structure":slug,"text":TEXT[slug],"extra":item.get("nome_en",slug)}
        if slug in REUSE: spec["reuse_id"]=REUSE[slug]; reuses+=1
        current[slug]=spec; done.add(key)
    if current:unit["written_cards"]=list(current.values())
if done != pending:raise SystemExit(f"G48 cobertura: {sorted(pending-done)}")
CAT.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
for x in rep["resultados"]:
    if x["status"]=="pendente":x.update(status="resolvido",metodo="reuso_slug_curado" if x["slug"] in REUSE else "curadoria_relacional",erro="")
rep["resolvidos"]=len(rep["resultados"]);rep["pendentes"]=0
rep["curadoria_manual"]={"ocorrencias":len(pending),"reusos_anteriores":reuses,"novos":len(pending)-reuses,"pendentes":0}
REPORT.write_text(json.dumps(rep,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(rep["curadoria_manual"],ensure_ascii=False))
