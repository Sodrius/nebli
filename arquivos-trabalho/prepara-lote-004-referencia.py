"""Acrescenta fallbacks escritos relacionais ao catálogo do lote 004."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path.home() / "NEBLI-privado/kenhub/referencia-externa/lote-004"
SRC = ROOT / "catalogo-descoberto.json"
DST = ROOT / "catalogo-50.json"

TEXT = {
    "middle-colic-vein": "A veia que acompanha a artéria cólica média e drena ao sistema mesentérico superior é a {{c1::veia cólica média}}.",
    "gastrocolic-ligament": "A porção do omento maior entre estômago e cólon transverso é o {{c1::ligamento gastrocólico}}.",
    "diaphragmatic-surface-of-liver": "A face hepática convexa em contato com o diafragma é a {{c1::face diafragmática do fígado}}.",
    "medial-umbilical-fold": "A prega peritoneal que recobre a artéria umbilical obliterada é a {{c1::prega umbilical medial}}.",
    "median-umbilical-fold": "A prega peritoneal que recobre o úraco é a {{c1::prega umbilical mediana}}.",
    "circular-layer-of-muscular-coat-of-stomach": "A camada muscular gástrica que espessa no piloro é a {{c1::camada circular}}.",
    "canalis-gastricus": "O sulco temporário ao longo da curvatura menor que conduz líquidos é o {{c1::canal gástrico}}.",
    "musculus-sphincter-pylori": "O espessamento circular que regula o esvaziamento para o duodeno é o {{c1::esfíncter pilórico}}.",
    "ostium-pyloricum": "A abertura entre o estômago e o duodeno é o {{c1::óstio pilórico}}.",
    "longitudinal-layer-of-muscular-coat-of-stomach": "A camada mais externa da túnica muscular gástrica é a {{c1::camada longitudinal}}.",
    "trabecular-veins": "As veias esplênicas que percorrem as trabéculas do baço são as {{c1::veias trabeculares}}.",
    "splenic-vein": "A veia que acompanha a artéria esplênica e se une à mesentérica superior é a {{c1::veia esplênica}}.",
    "duodenojejunal-flexure": "A transição sustentada pelo músculo suspensor do duodeno é a {{c1::flexura duodenojejunal}}.",
    "coronary-ligament-of-liver": "A reflexão peritoneal que delimita a área nua do fígado é o {{c1::ligamento coronário}}.",
    "ligament-of-vena-cava": "A ponte fibrosa posterior ao fígado sobre a veia cava inferior é o {{c1::ligamento da veia cava}}.",
    "colic-impression-on-liver": "A depressão hepática relacionada à flexura cólica direita é a {{c1::impressão cólica}}.",
    "left-and-middle-hepatic-veins": "As veias que drenam os territórios esquerdo e intermediário do fígado são as {{c1::veias hepáticas esquerda e média}}.",
    "groove-of-vena-cava": "O sulco posterior do fígado que aloja a veia cava inferior é o {{c1::sulco da veia cava}}.",
    "left-colic-vein": "A veia que acompanha a artéria cólica esquerda e drena à mesentérica inferior é a {{c1::veia cólica esquerda}}.",
    "minor-duodenal-papilla": "A elevação duodenal onde geralmente desemboca o ducto pancreático acessório é a {{c1::papila duodenal menor}}.",
    "circular-layer-of-muscular-coat-of-duodenum": "A camada interna da túnica muscular do duodeno é a {{c1::camada circular}}.",
    "longitudinal-layer-of-muscular-coat-of-duodenum": "A camada externa da túnica muscular do duodeno é a {{c1::camada longitudinal}}.",
    "anterior-cecal-artery": "O ramo da artéria ileocólica que irriga a face anterior do ceco é a {{c1::artéria cecal anterior}}.",
    "hepatic-branch-of-anterior-vagal-trunk": "O ramo vagal anterior destinado ao fígado e vias biliares é o {{c1::ramo hepático}}.",
    "pyloric-branch-of-anterior-vagal-trunk": "O ramo vagal anterior destinado ao piloro é o {{c1::ramo pilórico}}.",
    "haustra": "As saculações do cólon produzidas pelo tônus das tênias são as {{c1::haustrações}}.",
    "paraproctium": "O tecido conjuntivo que envolve e sustenta o reto é o {{c1::paraprocto}}.",
    "arteria-iliaca-externa": "A artéria que continua como femoral após o ligamento inguinal é a {{c1::artéria ilíaca externa}}.",
    "ascending-branch-of-left-colic-artery": "O ramo da artéria cólica esquerda que sobe à flexura esquerda é o {{c1::ramo ascendente}}.",
    "straight-arteries-of-colon": "Os ramos terminais das artérias cólicas que alcançam diretamente o cólon são as {{c1::artérias retas}}.",
    "ascending-branch-of-right-colic-artery": "O ramo da artéria cólica direita que sobe à flexura direita é o {{c1::ramo ascendente}}.",
    "anterior-superior-segmental-artery": "A artéria renal segmentar que irriga o segmento anterossuperior é a {{c1::artéria segmentar anterossuperior}}.",
    "branch-of-renal-pelvis": "Os ramos da artéria renal destinados à pelve renal são os {{c1::ramos pélvicos}}.",
    "branch-from-t12-for-iliohypogastric-and-ilioinguinal-nerves-png": "A contribuição superior aos nervos ilio-hipogástrico e ilioinguinal vem do {{c1::nervo espinal T12}}.",
    "anastamosis-between-superior-mesenteric-artery-and-inferior-pancreatic-artery": "A conexão arterial entre territórios mesentérico superior e pancreático inferior é uma {{c1::anastomose pancreática}}.",
    "anterior-inferior-pancreaticoduodenal-artery": "O ramo anterior da artéria pancreaticoduodenal inferior é a {{c1::artéria pancreaticoduodenal inferior anterior}}.",
    "duodenal-branches-of-pancreaticoduodenal-arteries": "Os ramos das artérias pancreaticoduodenais destinados ao duodeno são os {{c1::ramos duodenais}}.",
    "pancreatic-branches-of-splenic-artery": "Os ramos da artéria esplênica destinados ao pâncreas são os {{c1::ramos pancreáticos}}.",
    "gastric-veins": "As veias que drenam as curvaturas gástricas ao sistema porta são as {{c1::veias gástricas}}.",
    "masticatory-muscles-2": "Temporal, masseter e pterigóideos formam os {{c1::músculos da mastigação}}.",
    "external-acoustic-meatus": "A abertura lateral do osso temporal que conduz à membrana timpânica é o {{c1::meato acústico externo}}.",
    "highest-nuchal-line": "A linha occipital superior à linha nucal superior é a {{c1::linha nucal suprema}}.",
    "inferior-nuchal-line": "A linha occipital que parte da crista externa abaixo da linha superior é a {{c1::linha nucal inferior}}.",
    "groove-for-superior-sagittal-sinus": "O sulco mediano da calvária que aloja o seio sagital superior é o {{c1::sulco do seio sagital superior}}.",
    "arterial-grooves": "As impressões ramificadas na calvária para artérias meníngeas são os {{c1::sulcos arteriais}}.",
    "median-palatine-suture": "A sutura na linha média entre os processos palatinos é a {{c1::sutura palatina mediana}}.",
    "prechiasmatic-groove": "O sulco do esfenoide anterior à sela turca e ao quiasma óptico é o {{c1::sulco pré-quiasmático}}.",
    "anterior-clinoid-process": "A projeção da asa menor do esfenoide que limita lateralmente o sulco quiasmático é o {{c1::processo clinoide anterior}}.",
    "carotid-sulcus": "O sulco ao lado da sela turca que acomoda a carótida interna é o {{c1::sulco carotídeo}}.",
    "groove-for-sigmoid-sinus": "O sulco craniano em forma de S que aloja o seio sigmoide é o {{c1::sulco do seio sigmoide}}.",
    "basilar-part-of-occipital-bone": "A porção do occipital anterior ao forame magno é a {{c1::parte basilar do osso occipital}}.",
    "groove-for-transverse-sinus": "O sulco occipital que aloja o seio transverso é o {{c1::sulco do seio transverso}}.",
    "ethmoidal-infundibulum": "O canal do meato nasal médio que recebe o seio frontal é o {{c1::infundíbulo etmoidal}}.",
    "posterior-clinoid-process": "A projeção do dorso da sela que limita posteriormente a fossa hipofisária é o {{c1::processo clinoide posterior}}.",
    "body-of-sphenoid-bone": "A parte central do esfenoide que contém os seios esfenoidais é o {{c1::corpo do esfenoide}}.",
    "cerebral-surface-of-greater-wing-of-sphenoid-bone": "A face da asa maior voltada à fossa craniana média é a {{c1::face cerebral}}.",
    "sulcus-for-auditory-tube": "O sulco do esfenoide relacionado à tuba auditiva é o {{c1::sulco da tuba auditiva}}.",
    "groove-for-middle-temporal-artery": "O sulco temporal que aloja a artéria temporal média é o {{c1::sulco da artéria temporal média}}.",
    "arcuate-eminence": "A elevação na face petrosa causada pelo canal semicircular anterior é a {{c1::eminência arqueada}}.",
    "groove-for-middle-meningeal-artery": "O sulco na face interna do temporal para a artéria meníngea média é o {{c1::sulco da artéria meníngea média}}.",
    "auricularis-posterior-muscle": "O músculo facial que retrai discretamente a aurícula é o {{c1::músculo auricular posterior}}.",
    "angular-artery": "A continuação terminal da artéria facial junto ao ângulo medial do olho é a {{c1::artéria angular}}.",
    "middle-temporal-branch-of-middle-cerebral-artery": "O ramo da artéria temporal superficial que irriga o músculo temporal é a {{c1::artéria temporal média}}.",
}

data = json.loads(SRC.read_text())
missing = set()
count = 0
for unit in data["units"]:
    payload = json.loads((Path(unit["source_dir"]) / "itens.json").read_text())
    written = []
    for item in payload["itens"]:
        if item.get("sem_figura"):
            slug = item["slug"]
            if slug not in TEXT:
                missing.add(slug)
                continue
            written.append({"structure": slug, "text": TEXT[slug], "extra": item.get("nome_en", slug)})
            count += 1
    if written:
        unit["written_cards"] = written

if missing:
    raise SystemExit(f"faltam formulações: {sorted(missing)}")
if count != 82:
    raise SystemExit(f"G46: esperados 82 fallbacks, obtidos {count}")
DST.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print(f"{DST}: {len(data['units'])} aulas, {count} fallbacks escritos")
