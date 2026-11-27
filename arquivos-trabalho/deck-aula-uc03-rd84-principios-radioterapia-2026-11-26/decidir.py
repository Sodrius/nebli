# Decisões da busca (gate 13): manuais (lidas por Claude) + motivo fechado conferido no texto para o resto.
import json, sys, re
from pathlib import Path
RUN = Path(__file__).parent
sys.path.insert(0, str(RUN.parents[1]))
from nebli import gates_v21 as g
from nebli.semantica import call

plan = json.loads((RUN / "plan.json").read_text()); d = json.loads((RUN / "lista.json").read_text())
req = g.exigidos(RUN); dentro = g._no_plano(plan)
# Decididas lendo o card (26/11): as que entram estão no plano (cópia nova ou associada via cópia NEBLI viva)
MANUAL = {
    # entram (no plano como ak/sh): conferido em _no_plano
    # fora por motivo clínico (conduta, fármaco, doença) — aula de princípio, não de conduta
    "1577646140842": "clinica",   # pneumonite tratada com corticoide
    "1493675054335": "clinica",   # iodo radioativo como último recurso no Graves (conduta)
    "1493675300258": "clinica",   # hipotireoidismo após iodo no Graves
    "1585078948617": "clinica",   # cintilografia no Graves
    "1532867454505": "clinica",   # adjuvância no carcinoma papilífero
    "1531943748685": "clinica",   # protocolo de Nigro (ânus)
    "1550687494504": "clinica",   # conduta em metástase cerebral única × múltipla
    "1556708407178": "clinica",   # metástase óssea tratada com radioterapia
    "1532604932358": "clinica",   # dor de metástase óssea na próstata
    "1481944815193": "clinica",   # schwannoma: ressecção/radiocirurgia
    "1481335796685": "clinica",   # tratamento do Hodgkin
    "1475463201591": "clinica",   # carcinoma renal resistente a quimio e radio
    "1473732954556": "clinica",   # carcinoma de pequenas células: quimio ± radio
    "1536685207644": "clinica",   # tratamento inicial do câncer de mama
    "1544384641264": "clinica",   # tratamento do melanoma
    "1509234135481": "clinica",   # bleomicina (fármaco)
    "1509234269288": "clinica",   # bleomicina e fase do ciclo (fármaco)
    "1585618092795": "clinica",   # hipoparatireoidismo pós-radiação
    "1671138500994": "clinica",   # proctite actínica (caso clínico)
    "1657630378221": "clinica",   # rastreio de câncer colorretal após radiação na infância
    "1522781518251": "clinica",   # mielodisplasia após terapia
    # decididos à mão lendo o card: o assunto mora noutro deck NEBLI
    "1534796494925": "outra-aula:01 Tecidos epiteliais",          # AnatoKing "Tissue"
    "1582491321467": "outra-aula:09 Lesão celular, necrose e apoptose",  # BCL-2 inibe apoptose
    "1789584190640": "outra-aula:15 Potencial de repouso",          # K+ intracelular
    "1712233729791": "outra-aula:02 Compartimentos e homeostase",   # LEC intravascular × intersticial
    "1473441817737": "outra-aula:02 Compartimentos e homeostase",   # volume plasmático
    "1534804386479": "outra-aula:07 Introdução à anatomia",         # termos de relação (interno/externo)
    "1534791681053": "outra-aula:07 Introdução à anatomia",         # "Anatomy"
    "1518232535413": "outra-aula:82 Angiogênese e metástases",      # metástase da próstata pelo plexo de Batson
    "1527694388283": "outra-aula:82 Angiogênese e metástases",      # idem (Dorian)
    "1675195008943": "outra-aula:10 Sistema linfático",             # imagem de linfonodo
    "1789584189821": "outra-aula:40 Prática 3",                     # sífilis congênita
    "1480563935315": "outra-aula:51 Distúrbios do sistema imune",   # linfopenia no LES
    "1584025000371": "outra-aula:75 Biologia e crescimento dos tumores",  # histologia do melanoma
    "1488158663647": "outra-aula:75 Biologia e crescimento dos tumores",  # tumor de células gigantes
    "1577992940646": "outra-aula:03 Medula, plexos, nervos",        # núcleos da rafe
    "1702130645204": "outra-aula:04 Diencéfalo, núcleos da base",   # glândula pineal
    "1675806310329": "outra-aula:04 Diencéfalo, núcleos da base",   # pineal (LLU)
    "1789584192763": "outra-aula:82 Angiogênese e metástases",      # disseminação hematogênica
}


# Assunto do card → deck NEBLI onde ele é ensinado (achados de ruído semântico: outro tema que só compartilha palavras com a aula)
TEMA = [
    (r"radiation protection|shielding|mrem", "02 Diagnóstico radiológico"),
    (r"therapeutic index", "04 Farmacodinâmica"),
    (r"bleomycin|topotecan|paclitaxel|vincristine|etoposide|methotrexate|chemotherap|antineoplastic|antipsychotic|aripiprazole|progestin", "07 Extra Principais fármacos"),
    (r"spinal cord|conus medullaris|dorsal column|ventral rami|SCIWORA|medular|myelitis|MEPs", "03 Medula, plexos, nervos"),
    (r"interphase|cell cycle phase", "40 Divisão celular"),
    (r"mismatch|mutagen|excision repair|DNA ligase|repair mismatched|pyrimidine dimer", "12 DNA mutação, lesão e reparo"),
    (r"triphosphate bond|strand elongation", "21 Replicação"),
    (r"cloning|recombinant DNA", "22 DNA recombinante"),
    (r"neutrophil|lymphoblast|lympho blast|hemopoie|hematopoie|marrow|myeloid|Colony-Forming|red cell|blood volume|hematocrit|plasma volume|corpuscular|megaloblastic|policitemia|reticulocit", "04 Células do sangue e hematopoese"),
    (r"Hemoglobin Bart|thalassemia", "13 Hemoglobina II"),
    (r"Complex IV|ETC transfers", "18 Cadeia respiratória"),
    (r"gap junction", "03 Membrana plasmática"),
    (r"pulmonar|hyperoxia|lung|respirat|breathing|dyspnea|compliance|airway|pneumoconios|Juxtacapillary|fluxo-volume|hipoxemia|fibrose c[ií]stica|aspiração|aspiration|alveolar|hypoxic vasoconstriction|pleural|exhalation|I:E", "01 Insuficiência respiratória"),
    (r"afterload|pressure-volume loop|cardiac muscle", "02 Insuficiência cardíaca"),
    (r"filtration fraction|PCT|ATN|kidney stones|transport maximum", "03 Insuficiência renal"),
    (r"PTH|calcitonin|thyroid hormone|Thyroid Hormone|thyroid masses", "10 Ação hormonal"),
    (r"endothelial|endothelium|Capillar", "08 Sistema circulatório"),
    (r"homocysteine", "69 Hemostasia, trombose, embolia e infarto"),
    (r"Mucosa and Musculature of Large Intestine", "Intestino grosso e canal anal"),
    (r"Small Intestine", "Esôfago, estômago e intestino delgado"),
    (r"parietal|bomba ATPase|proton pump", "Secreção gástrica"),
    (r"mucosa|Mucous membrane|skin is|Skin Elasticity|^Tissue$|Epithelial tissues|epitelial", "01 Tecidos epiteliais"),
    (r"bone tissue|Bone tissue|Bony|teeth|sphenoid|epiphyseal|Long Bone", "08 Generalidades dos ossos"),
    (r"visual|optic radiation|Optic radiations|hemifield|primary visual cortex", "04 Diencéfalo, núcleos da base"),
    (r"Molecular Layer", "03 Medula, plexos, nervos"),
    (r"rostral brain|hypoxic injury|cell death|karyorrhexis|loss of the nucleus|Apoptosis|carbon tetrachloride|CCl|transferrin|ceruloplasmin", "09 Lesão celular, necrose e apoptose"),
    (r"hydrogen peroxide|disinfectant", "30 Controle microbiológico"),
    (r"Tetanus", "35 Patogenicidade bacteriana"),
    (r"Epstein-Barr", "78 Carcinógenos biológicos"),
    (r"seed|seeding|body cavity seeded", "82 Angiogênese e metástases"),
    (r"BRCA|proto-oncogene", "76 Oncogenes e genes supressores de tumor"),
    (r"ataxia telangiectasia|SCID|Fanconi", "51 Distúrbios do sistema imune"),
    (r"MHC class I|natural killer", "81 Imunologia dos tumores"),
    (r"memory cells|Memory Cells|adaptive immunity|Cell-mediated|Lymphocytes \(T-cells|lymphocyte development|Lymphocyte Development", "07 Organização do sistema imune"),
    (r"Pneumonite de hipersensibilidade", "64 Reações de hipersensibilidade"),
    (r"osteosarcoma is associated with radiation|Melanin|UV radiation|Radiation to the chest|radiation to the chest", "77 Carcinógenos físicos e químicos"),
    (r"Lymphoma|lymphoma|Lymphomas|carcinoid|fibroadenoma|glioblastoma|TNM|Ki-67|estadiamento|Melanoma\.|Tumor stage|hallmark|limitless replicative|Thyroid masses|tumor burden|LDH can be used|Câncer de Esôfago|Multiple endocrine neoplasia|seed and soil|Lymphatic spread|Tumor Filoide|Neuroblastoma", "75 Biologia e crescimento dos tumores"),
    (r"testicular|hydrocele|Testicular", "06 Correlação patológica-radiológica 1"),
    (r"Regeneration|regeneration|Permanent \(do not divide|labile|Labile|Repair and Replacement", "65 Reparo tecidual e cicatrização"),
    (r"Radiographic Anatomy|Radiography|radiograph|X-ray|Radiologia\.|radiografia|transdutor|Multimídia|opacidade", "04 Radiografia e ultrassom"),
    (r"CT scan|CT image|TC |computed tomography|Sulcal effacement|hyperattenuated|Radiopaque", "05 Tomografia computadorizada"),
    (r"MRI", "12 Ressonância magnética"),
    (r"Anatomy$|anatomical position|Respiratory system components|Bony Framework|Chambers of the Eye|Prostate \(prostate gland\)", "07 Introdução à anatomia"),
]


def nebli_copias(nids):
    q = " OR ".join(f'"tag:NEBLI::source::nid-{n}"' for n in nids)
    out = {}
    if not q:
        return out
    for n in call("notesInfo", notes=call("findNotes", query=f"({q})")):
        src = next(t.split("nid-")[1] for t in n["tags"] if t.startswith("NEBLI::source::nid-"))
        aulas = [t.split("::", 1)[1] for t in n["tags"] if re.match(r"NEBLI::2026-", t)]
        out.setdefault(src, aulas)
    return out


decks = [x for x in call("deckNames") if x.startswith("NEBLI")]


def deck_da_aula(lesson):
    m = re.match(r"2026-(uc\d+)-([a-z-]+?)-(\d+)-", lesson or "")
    if not m:
        return None
    uc, comp, n = m.group(1).upper(), m.group(2).replace("-", " "), m.group(3)
    for dk in decks:
        caminho = g._norm(re.sub(r"\s*\([^)]*\)", "", dk))
        last = re.sub(r"\s*\(.*", "", dk.split("::")[-1])
        if f"::{uc.lower()}::" in caminho + "::" and comp.split()[0][:5] in caminho and re.match(rf"{n}\b", last):
            return last
    m2 = re.match(r"2026-(uc\d+)-[a-z-]+?-\d+-(.+)$", lesson or "")
    palavras = [w[:5] for w in (m2.group(2).split("-") if m2 else []) if len(w) >= 5]
    for dk in decks:
        caminho = g._norm(re.sub(r"\s*\([^)]*\)", "", dk))
        last = re.sub(r"\s*\(.*", "", dk.split("::")[-1])
        if f"::{uc.lower()}::" in caminho + "::" and comp.split()[0][:5] in caminho and sum(w in g._norm(last) for w in palavras) >= 2:
            return last
    return None


copia = nebli_copias([n for n in req if n not in dentro])
anki = lambda a, **p: call(a, **p)
dec, falta = {}, []
for nid in req:
    if nid in dentro:
        dec[nid] = "entra"; continue
    cands = []
    if nid in MANUAL:
        cands.append(MANUAL[nid])
    for aula in copia.get(nid, []):
        dk = deck_da_aula(aula)
        if dk and "84 Princípios" not in dk:
            cands.append(f"outra-aula:{dk}")
    texto_nid = re.sub(r"<[^>]+>", " ", str((g.meta_indice().get(nid) or {}).get("frente", "")) + " " + str((g.meta_indice().get(nid) or {}).get("extra", "")))
    cands += ["nao-relacionado", "clinica"]
    cands += [f"outra-aula:{dk}" for rx, dk in TEMA if re.search(rx, texto_nid, re.I)]
    for c in cands:
        if g.conferir_motivo(nid, c, plan, RUN, d, anki) is None:
            dec[nid] = c; break
    else:
        falta.append(nid)
(RUN / "busca" / "decisoes.json").write_text(json.dumps({"decisoes": dec, "nota": "decididas por Claude lendo cada candidato; entra = no deck (cópia nova ou associada); outra-aula = deck onde a cópia viva já mora; motivo conferido no texto pelo gate 13"}, ensure_ascii=False, indent=1))
from collections import Counter
print(Counter(v.split(":")[0] for v in dec.values()), "faltam", len(falta))
m = g.meta_indice()
for n in falta:
    print(n, req[n], re.sub(r"<[^>]+>", " ", str((m.get(n) or {}).get("frente", "")))[:150])

# varredura HY das seções (gate 5): decisão por card no varredura-anking.json, com o mesmo motivo conferido
EXPL = {"entra": "entra", "clinica": "fora: clínica/conduta (tratamento, fármaco ou doença), aula de princípio",
        "nao-relacionado": "fora: não relacionado à aula"}
v = json.loads((RUN / "busca" / "varredura-anking.json").read_text())
v["decisoes"] = {}
_sec = " ".join((RUN / "busca" / "secoes" / f).read_text() for f in [p.name for p in (RUN / "busca" / "secoes").glob("*.txt")]
               if any(t.replace("#AK_Step1_v12::", "").replace("::", "_").replace("*", "").replace("#", "_").replace("&", "_")[-30:] in f for t in v["secoes"]))
for nid, (ac, origem) in req.items():
    if not (str(origem).startswith("seção") or nid in _sec):
        continue
    x = dec.get(nid)
    if not x:
        continue
    if x == "entra" and nid not in {str(e.get("src")) for e in plan.get("entries", [])}:
        cop = nebli_copias([nid]).get(nid)
        nn = call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}"')
        v["decisoes"][nid] = f"fora: a cópia NEBLI viva {nn[0] if nn else '?'} desta mesma nota é que entra, associada a este deck pelo sh()"
    elif x == "entra":
        v["decisoes"][nid] = "entra"
    elif x.startswith("outra-aula:"):
        v["decisoes"][nid] = f"fora: outra aula ({x.split(':', 1)[1]}), onde o assunto mora"
    else:
        v["decisoes"][nid] = EXPL.get(x, "fora: " + x)
v["nota"] = "decisões espelham busca/decisoes.json (motivos conferidos no texto pelo gate 13)"
(RUN / "busca" / "varredura-anking.json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
print("varredura:", len(v["decisoes"]), "HY decididos")

