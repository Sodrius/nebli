"""Cura reproduzível dos fallbacks sem figura da Referência Kenhub, lote 006.

Lê somente o catálogo e os itens locais. Atualiza `written_cards` e o relatório
de fallbacks; não acessa Anki, rede ou mídia.
"""
from __future__ import annotations

import json
from pathlib import Path


ROOT = Path.home() / "NEBLI-privado/kenhub/referencia-externa/lote-006"
CATALOG = ROOT / "catalogo-50.json"
REPORT = ROOT / "catalogo-50.fallbacks.json"


# text/extra são deliberadamente curtos, relacionais e com uma única lacuna.
# source registra se a relação veio do texto local ou de anatomia canônica usada
# para os cortes, cujos `itens.json` não trazem texto explicativo.
SPECS = {
    ("hyoid-bone-anatomy", "body-of-hyoid"): (
        "A porção central do hioide, da qual se projetam os cornos maiores e menores, é o {{c1::corpo do hioide}}.",
        "Ele situa-se anteriormente à epiglote e superiormente à cartilagem tireóidea.", "cap:1162"),
    ("larynx-cartilage-muscles", "vocal-fold"): (
        "O ligamento vocal, o músculo vocal e a mucosa que os recobre formam a {{c1::prega vocal verdadeira}}.",
        "Ela delimita a rima da glote com a prega contralateral.", "cap:1778"),
    ("the-cervical-plexus", "posterior-rami-of-spinal-nerves-c1-c4"): (
        "Os ramos que seguem dorsalmente para a musculatura profunda e a pele posterior do pescoço são os {{c1::ramos posteriores de C1–C4}}.",
        "Eles não participam da formação do plexo cervical.", "resumo:Definition + relação anatômica canônica"),
    ("the-cervical-plexus", "anterior-rami-of-spinal-nerves-c1-c4"): (
        "O plexo cervical é formado pelos {{c1::ramos anteriores de C1–C4}}.",
        "Seus ramos incluem componentes cutâneos e musculares.", "resumo:Definition"),
    ("the-cervical-plexus", "accessory-nerve-branch-to-trapezius-muscle"): (
        "A contribuição proprioceptiva que acompanha o nervo acessório até o trapézio é o {{c1::ramo do plexo cervical para o trapézio}}.",
        "Esse ramo cervical acompanha o nervo acessório na face profunda do músculo.", "cap:1117"),
    ("the-cervical-plexus", "muscular-branches-of-cervical-plexus-longus-capitis-colli-muscles"): (
        "Os longos da cabeça e do pescoço recebem os {{c1::ramos musculares segmentares do plexo cervical}}.",
        "São ramos profundos destinados à musculatura pré-vertebral.", "resumo:Deep/muscular branches"),
    ("lymphatics-of-the-head-and-neck", "jugular-trunk"): (
        "A linfa dos linfonodos cervicais profundos converge para o {{c1::tronco jugular}} na base do pescoço.",
        "À direita ele alcança o ducto linfático direito; à esquerda, o ducto torácico.", "cap:3333 + resumo:Lymphatic trunk and ducts"),
    ("triangles-of-the-neck", "submandibular-triangle-2"): (
        "O espaço mediano entre os ventres anteriores dos digástricos e o hioide é o {{c1::trígono submentual}}.",
        "Seu assoalho é formado pelo músculo milo-hióideo.", "resumo:Submental triangle"),
    ("anatomy-neck-compartments", "superficial-cervical-fascia"): (
        "O tecido subcutâneo que contém o platisma superficialmente à fáscia cervical profunda é a {{c1::fáscia cervical superficial}}.",
        "Ela corresponde ao plano subcutâneo do pescoço.", "cap:3164 + anatomia canônica"),
    ("anatomy-neck-compartments", "superficial-layer-of-deep-cervical-fascia"): (
        "A lâmina que circunda o pescoço e envolve esternocleidomastóideo e trapézio é a {{c1::lâmina superficial da fáscia cervical profunda}}.",
        "Também é chamada de lâmina de revestimento.", "cap:3164"),
    ("anatomy-neck-compartments", "middle-layer-of-deep-cervical-fascia"): (
        "A lâmina dividida em porções infra-hióidea, pré-traqueal e bucofaríngea é a {{c1::lâmina média da fáscia cervical profunda}}.",
        "Ela participa da delimitação do compartimento visceral.", "cap:3164"),
    ("anatomy-neck-compartments", "carotid-sheath"): (
        "Carótida, jugular interna e nervo vago percorrem juntos a {{c1::bainha carotídea}}.",
        "A bainha estende-se da base do crânio à primeira costela.", "cap:3164"),
    ("anatomy-neck-compartments", "retropharyngeal-space"): (
        "Entre as fáscias bucofaríngea e alar situa-se o {{c1::espaço retrofaríngeo}}.",
        "Ele se estende da base do crânio à porção superior do mediastino posterior.", "resumo:Retropharyngeal space + cap:3164"),
    ("anatomy-neck-compartments", "prevertebral-space"): (
        "Entre as fáscias alar e pré-vertebral situa-se o {{c1::espaço de perigo}}.",
        "Ele pode conduzir processos da base do crânio ao diafragma pelo mediastino posterior.", "resumo:Danger space"),
    ("cross-sections-thalamus", "optic-radiation"): (
        "As fibras que seguem do corpo geniculado lateral ao córtex visual formam a {{c1::radiação óptica}}.",
        "Elas contornam o ventrículo lateral a caminho do lobo occipital.", "relação anatômica canônica; unidade sem texto"),
    ("cross-sections-sigmoid-sinus", "nasal-vestibule"): (
        "A porção cutânea logo após a narina, antes da cavidade nasal propriamente dita, é o {{c1::vestíbulo nasal}}.",
        "Esse segmento contém vibrissas e glândulas cutâneas.", "relação anatômica canônica; unidade sem texto"),
    ("cross-section-c4", "lingual-tonsil"): (
        "O tecido linfoide agregado na base da língua constitui a {{c1::tonsila lingual}}.",
        "Ela integra o anel linfático da faringe.", "relação anatômica canônica; unidade sem texto"),
    ("cross-section-carpometacarpal-joints", "base-of-the-second-metacarpal"): (
        "A extremidade proximal do segundo metacarpal, articulada principalmente com o trapezoide, é a {{c1::base do segundo metacarpal}}.",
        "Ela participa da articulação carpometacarpal do indicador.", "relação anatômica canônica; unidade sem texto"),
    ("cross-section-t4", "internal-intercostal-muscles"): (
        "As fibras intercostais que seguem inferoposteriormente e auxiliam a expiração forçada pertencem aos {{c1::músculos intercostais internos}}.",
        "Elas são profundas aos intercostais externos.", "relação anatômica canônica; unidade sem texto"),
    ("cross-section-l2", "duodenojejunal-flexure"): (
        "A transição suspensa pelo músculo de Treitz entre duodeno e jejuno é a {{c1::flexura duodenojejunal}}.",
        "Ela fica à esquerda da coluna, aproximadamente no nível de L2.", "relação anatômica canônica; unidade sem texto"),
}

ALIASES = {
    ("cross-section-optic-chiasm", "optic-radiation"): ("cross-sections-thalamus", "optic-radiation"),
    ("cross-section-t5", "internal-intercostal-muscles"): ("cross-section-t4", "internal-intercostal-muscles"),
    ("cross-section-pulmonary-veins", "internal-intercostal-muscles"): ("cross-section-t4", "internal-intercostal-muscles"),
    ("cross-sections-t7", "internal-intercostal-muscles"): ("cross-section-t4", "internal-intercostal-muscles"),
    ("cross-section-t8", "internal-intercostal-muscles"): ("cross-section-t4", "internal-intercostal-muscles"),
    ("cross-section-t9", "internal-intercostal-muscles"): ("cross-section-t4", "internal-intercostal-muscles"),
    ("cross-section-t10", "internal-intercostal-muscles"): ("cross-section-t4", "internal-intercostal-muscles"),
    ("t11-level", "internal-intercostal-muscles"): ("cross-section-t4", "internal-intercostal-muscles"),
    ("cross-section-l1", "internal-intercostal-muscles"): ("cross-section-t4", "internal-intercostal-muscles"),
}

# O primeiro alvo de intercostais deste lote já deduplica para este card vivo de
# lote anterior. Os aliases seguintes devem apontar diretamente ao canônico,
# nunca formar uma cadeia por meio do alvo intermediário de T4.
DIRECT_CANONICAL = {
    key: "khref-text:muscles-of-the-thoracic-wall:internal-intercostal-muscles"
    for key in ALIASES if key[1] == "internal-intercostal-muscles"
}


def stable_id(unit: str, structure: str) -> str:
    return f"khref-text:{unit}:{structure}"


def main() -> None:
    catalog = json.loads(CATALOG.read_text())
    report = json.loads(REPORT.read_text())
    expected = set(SPECS) | set(ALIASES)
    present = {(r["unit"], r["slug"]) for r in report["resultados"] if (r["unit"], r["slug"]) in expected}
    if present != expected:
        raise SystemExit(f"alvos divergentes: faltam {expected - present}")

    units = {u["slug"]: u for u in catalog["units"]}
    for key, (text, extra, _source) in SPECS.items():
        unit, structure = key
        cards = [c for c in units[unit].get("written_cards", []) if c["structure"] != structure]
        cards.append({"structure": structure, "text": text, "extra": extra})
        units[unit]["written_cards"] = cards
    for (unit, structure), (origin_unit, origin_structure) in ALIASES.items():
        text, extra, _source = SPECS[(origin_unit, origin_structure)]
        cards = [c for c in units[unit].get("written_cards", []) if c["structure"] != structure]
        cards.append({"structure": structure, "text": text, "extra": extra,
                      "reuse_id": DIRECT_CANONICAL.get((unit, structure), stable_id(origin_unit, origin_structure))})
        units[unit]["written_cards"] = cards

    for row in report["resultados"]:
        key = (row["unit"], row["slug"])
        if key in SPECS:
            row.update(status="resolvido", metodo="curadoria_local", fonte=SPECS[key][2], erro="")
        elif key in ALIASES:
            origin = ALIASES[key]
            row.update(status="resolvido", metodo="reuso_leva",
                       fonte=DIRECT_CANONICAL.get(key, stable_id(*origin)), erro="")
    report["resolvidos"] = sum(r["status"] == "resolvido" for r in report["resultados"])
    report["pendentes"] = sum(r["status"] == "pendente" for r in report["resultados"])
    report["curadoria_lote_006"] = {
        "ocorrencias_curadas": len(expected), "slugs_unicos": len({slug for _, slug in expected}),
        "novos": len(SPECS), "reusos_na_leva": len(ALIASES),
        "ambiguidades": [
            "submandibular-triangle-2 tem nome inglês Submental triangle; curado como trígono submentual",
            "prevertebral-space tem nome inglês Danger space; curado como espaço de perigo",
            "unidades de cortes não trazem texto explicativo; relações canônicas estão identificadas na fonte",
        ],
    }
    CATALOG.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(report["curadoria_lote_006"], ensure_ascii=False))


if __name__ == "__main__":
    main()
