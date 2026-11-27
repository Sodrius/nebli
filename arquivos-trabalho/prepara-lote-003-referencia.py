"""Acrescenta fallbacks escritos relacionais ao catálogo coletado do lote 003."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path.home() / "NEBLI-privado/kenhub/referencia-externa/lote-003"
SRC = ROOT / "catalogo-descoberto.json"
DST = ROOT / "catalogo-50.json"

# Formulações curtas, anatômicas e autocontidas. O nome em inglês fica apenas no Extra.
TEXT = {
    "popliteal-vein": "A veia formada pela união das veias tibiais no joelho é a {{c1::veia poplítea}}.",
    "apical-ligament-of-dens": "O ligamento que une o ápice do dente do áxis à margem anterior do forame magno é o {{c1::ligamento apical do dente}}.",
    "mamillary-process": "O processo lombar que dá inserção ao multífido é o {{c1::processo mamilar}}.",
    "anterior-atlantooccipital-membrane": "A continuação superior do ligamento longitudinal anterior entre atlas e occipital é a {{c1::membrana atlanto-occipital anterior}}.",
    "basilar-part-of-occipital-bone": "A porção do occipital anterior ao forame magno é a {{c1::parte basilar do osso occipital}}.",
    "ligamentum-atlantooccipitalis-posterior": "A estrutura entre o arco posterior do atlas e o forame magno é a {{c1::membrana atlanto-occipital posterior}}.",
    "dorsal-branch-of-the-posterior-intercostal-artery": "O ramo da artéria intercostal posterior que irriga o dorso é o {{c1::ramo dorsal}}.",
    "arteria-iliaca-externa": "A artéria que continua como femoral após o ligamento inguinal é a {{c1::artéria ilíaca externa}}.",
    "levatores-costarum-muscles": "Os músculos que ligam processos transversos às costelas inferiores são os {{c1::levantadores das costelas}}.",
    "lateral-cutaneous-branches-of-the-intercostal-nerves": "O ramo intercostal que perfura a parede torácica lateral é o {{c1::ramo cutâneo lateral}}.",
    "costal-tubercle": "A parte da costela que se articula com o processo transverso é o {{c1::tubérculo da costela}}.",
    "internal-intercostal-muscles": "A camada intercostal que auxilia sobretudo a expiração forçada é a dos {{c1::músculos intercostais internos}}.",
    "lateral-cutaneous-branch": "O ramo cutâneo dorsal mais lateral da artéria intercostal posterior é o {{c1::ramo cutâneo lateral}}.",
    "medial-cutaneous-branch": "O ramo cutâneo dorsal próximo à linha mediana é o {{c1::ramo cutâneo medial}}.",
    "lateral-muscular-ramus": "O ramo posterior do nervo espinal dirigido aos músculos dorsais laterais é o {{c1::ramo lateral}}.",
    "medial-muscular-ramus": "O ramo posterior do nervo espinal dirigido aos músculos dorsais mediais é o {{c1::ramo medial}}.",
    "central-tendon-of-diaphragm": "A aponeurose trilobada onde convergem as fibras do diafragma é o {{c1::centro tendíneo}}.",
    "left-costomediastinal-recess": "O recesso pleural entre as partes costal e mediastinal à esquerda é o {{c1::recesso costomediastinal esquerdo}}.",
    "lateral-mammary-branches-of-lateral-thoracic-artery": "Os ramos da artéria torácica lateral que irrigam a mama são os {{c1::ramos mamários laterais}}.",
    "intercostal-muscles": "Os músculos que ocupam os espaços entre costelas são os {{c1::músculos intercostais}}.",
    "medial-mammary-branches": "Os ramos perfurantes da artéria torácica interna que irrigam a mama são os {{c1::ramos mamários mediais}}.",
    "apical-axillary-lymph-nodes": "O grupo axilar que recebe linfa dos demais grupos axilares é o dos {{c1::linfonodos apicais}}.",
    "interpectoral-axillary-lymph-nodes": "Os linfonodos entre os músculos peitorais maior e menor são os {{c1::linfonodos interpeitorais}}.",
    "esophageal-plexus": "A rede vagal que circunda o esôfago torácico é o {{c1::plexo esofágico}}.",
    "esophageal-hiatus": "A abertura diafragmática em T10 atravessada pelo esôfago é o {{c1::hiato esofágico}}.",
    "membranous-wall-of-trachea": "A parede posterior flexível que completa os anéis traqueais é a {{c1::parede membranácea da traqueia}}.",
    "vertebral-surface-of-left-lung": "A face pulmonar voltada à coluna torácica é a {{c1::face vertebral}}.",
    "inferior-border-of-left-lung": "A margem que separa as faces diafragmática, costal e mediastinal é a {{c1::margem inferior do pulmão}}.",
    "costal-surface-of-left-lung": "A face pulmonar convexa em contato com costelas e intercostais é a {{c1::face costal}}.",
    "mediastinal-surface-of-right-lung": "A face pulmonar que contém o hilo e se relaciona ao mediastino é a {{c1::face mediastinal}}.",
    "bronchopulmonary-lymph-nodes-of-right-lung": "Os linfonodos situados no hilo pulmonar são os {{c1::linfonodos broncopulmonares}}.",
    "cardiac-impression-of-left-lung": "A depressão da face mediastinal esquerda moldada pelo coração é a {{c1::impressão cardíaca}}.",
    "apex-of-left-lung": "A porção pulmonar que ultrapassa a primeira costela é o {{c1::ápice do pulmão}}.",
    "auricula-dextra": "A projeção muscular do átrio direito que aumenta sua capacidade é a {{c1::aurícula direita}}.",
    "anterior-interventricular-sulcus": "O sulco externo que separa anteriormente os ventrículos é o {{c1::sulco interventricular anterior}}.",
    "musculi-pectinati": "As cristas musculares da aurícula e parede anterior do átrio direito são os {{c1::músculos pectíneos}}.",
    "tendinous-cords-of-right-atrioventricular-valve": "As fibras que unem cúspides tricúspides a músculos papilares são as {{c1::cordas tendíneas}}.",
    "trabeculae-carneae-of-right-ventricle": "As saliências musculares irregulares da parede ventricular são as {{c1::trabéculas cárneas}}.",
    "superior-papillary-muscle-of-left-ventricle": "O músculo papilar do ventrículo esquerdo situado anterolateralmente é o {{c1::músculo papilar anterior}}.",
    "inferior-papillary-muscle-of-left-ventricle": "O músculo papilar do ventrículo esquerdo situado posteromedialmente é o {{c1::músculo papilar posterior}}.",
    "coronary-sinus": "O principal coletor venoso cardíaco que desemboca no átrio direito é o {{c1::seio coronário}}.",
    "trabeculae-carneae-of-left-ventricle": "As saliências musculares irregulares da parede ventricular esquerda são as {{c1::trabéculas cárneas}}.",
    "posterior-vein-of-left-ventricle": "A veia da face inferior do ventrículo esquerdo que drena ao seio coronário é a {{c1::veia posterior do ventrículo esquerdo}}.",
    "hiatus-of-vena-cava": "A abertura no centro tendíneo em T8 para a veia cava inferior é o {{c1::forame da veia cava}}.",
    "bulbospongiosus-muscle-male": "O músculo superficial do períneo que recobre o bulbo do pênis é o {{c1::músculo bulboesponjoso}}.",
    "external-urethral-sphincter-male": "O músculo estriado voluntário que circunda a uretra membranosa é o {{c1::esfíncter externo da uretra}}.",
    "splenic-vein": "A veia que acompanha a artéria esplênica e se une à mesentérica superior é a {{c1::veia esplênica}}.",
    "medial-umbilical-fold": "A prega peritoneal que recobre a artéria umbilical obliterada é a {{c1::prega umbilical medial}}.",
    "median-umbilical-fold": "A prega peritoneal que recobre o úraco é a {{c1::prega umbilical mediana}}.",
}

data = json.loads(SRC.read_text())
missing = set()
count = 0
for unit in data["units"]:
    source = Path(unit["source_dir"])
    payload = json.loads((source / "itens.json").read_text())
    written = []
    for item in payload["itens"]:
        if item.get("sem_figura") or not any(item.get(k) for k in ("image_url", "imagem_url", "url_imagem", "imageUrl", "fullscreenUrl")):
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
if count != 64:
    raise SystemExit(f"G46: esperados 64 fallbacks, obtidos {count}")
DST.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print(f"{DST}: {len(data['units'])} aulas, {count} fallbacks escritos")
