"""Localiza rótulos específicos no catálogo da NLM para referências genéricas."""
from concurrent.futures import ThreadPoolExecutor
import json
from urllib.parse import urlencode
from urllib.request import urlopen

from publicar import folder, read, write

by_id = {}
def add(pair, *ids):
    for cid in ids:
        by_id.setdefault(str(cid), []).append({"titulo": pair[0], "url": pair[1]})

nci = ("NCI · Checkpoints PD-1 e PD-L1", "https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/checkpoint-inhibitors")
who = ("OMS · Histórico e versões da nomenclatura INN", "https://www.who.int/teams/health-product-and-policy-standards/inn/inn-schemas")
rtk = ("Alberts et al. · Receptores ligados a enzimas", "https://www.ncbi.nlm.nih.gov/books/NBK26822/")
add(("NCI · Conjugado anticorpo-fármaco", "https://www.cancer.gov/publications/dictionaries/cancer-terms/def/antibody-drug-conjugate"), 1795221302950)
add(("Farmacocinética de anticorpos monoclonais", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6226118/"), 1795221303197, 1795221303775, 1795221304627)
add(who, 1795221304024, 1795221304627, 1795221304873, 1795221305545)
add(nci, 1795221310974, 1795221311746, 1795221311747, 1795221312321, 1795221312768)
add(rtk, 1795221313138, 1795221313545, 1795221313919, 1795221313920)
add(("OpenStax · Mecanismo dos antibacterianos", "https://openstax.org/books/microbiology/pages/14-3-mechanisms-of-antibacterial-drugs"), 1795239235182)
add(("Alberts et al. · Óxido nítrico e GMP cíclico", "https://www.ncbi.nlm.nih.gov/books/NBK26813/"), 1795239235735)
add(("Blockade dependente do estado do canal de sódio", "https://pubmed.ncbi.nlm.nih.gov/6326044/"), 1795239237182, 1795239237758)
add(("Roth et al. · Acetilação da ciclo-oxigenase", "https://pubmed.ncbi.nlm.nih.gov/810797/"), 1795239246733)

brands = {
    "KADCYLA": [1795221302950],
    "RITUXAN": [1795221303197],
    "KEYTRUDA": [1795221310974],
    "OPDIVO": [1795221312321],
    "TECENTRIQ": [1795221312768],
    "HERCEPTIN": [1795221313919, 1795221313920],
    "TARCEVA": [1795221318322],
    "GLEEVEC": [1795221319646],
    "TUBOCURARINE": [1795239235479],
    "VIAGRA": [1795239235735, 1795239235987, 1795239235988, 1795239236336],
    "CIALIS": [1795239235987, 1795239235988, 1795239236336],
    "LEVITRA": [1795239235987, 1795239235988, 1795239236336],
    "THEOPHYLLINE": [1795239236583, 1795239236584, 1795239236934],
    "LIDOCAINE HYDROCHLORIDE": [1795239237182],
    "DILANTIN": [1795239237520],
    "VERAPAMIL HYDROCHLORIDE": [1795239238008, 1795239238009, 1795239248060],
    "HEPARIN SODIUM": [1795239238360, 1795239238612],
    "LANOXIN": [1795239238863, 1795239239111],
    "ZOLOFT": [1795239239430],
    "LOPERAMIDE HYDROCHLORIDE": [1795239239684],
    "MORPHINE SULFATE": [1795239239933],
    "BUPRENORPHINE": [1795239239933],
    "OLINVYK": [1795239239934],
    "LORATADINE": [1795239239934, 1795239240284],
    "JANTOVEN": [1795239241358],
    "ISOPROTERENOL HYDROCHLORIDE": [1795239244061],
    "PROGRAF": [1795239246035, 1795239246036],
    "NEORAL": [1795239246035, 1795239246036],
    "RIFADIN": [1795239246384, 1795239246385],
    "REMICADE": [1795239246986],
    "DIMERCAPROL": [1795239246986],
    "SODIUM POLYSTYRENE SULFONATE": [1795239247234],
    "AMITRIPTYLINE HYDROCHLORIDE": [1795239247558],
    "ADDERALL": [1795239247809],
    "NORVASC": [1795239248310, 1795239248311],
    "NEURONTIN": [1795239248659, 1795239248660],
    "TRIAMTERENE": [1795239249007, 1795239249008, 1795239249009],
    "AMILORIDE HYDROCHLORIDE": [1795239249007, 1795239249008, 1795239249009],
}
api = "https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?"
labels = read(folder / "bulas-encontradas.json")
def fetch(name):
    if name in labels:
        return name, labels[name]
    try:
        with urlopen(api + urlencode({"drug_name": name, "pagesize": 30}), timeout=10) as f:
            records = json.load(f)["data"]
    except (OSError, ValueError) as error:
        return name, {"error": str(error)}
    eligible = [r for r in records if r["title"].startswith(name + " ") or r["title"] == name]
    if name == "LIDOCAINE HYDROCHLORIDE":
        eligible = [r for r in eligible if "INJECTION" in r["title"]]
    if not eligible:
        return name, {"error": "sem resultado cujo título corresponda ao fármaco"}
    return name, eligible[0]

with ThreadPoolExecutor(max_workers=9) as pool:
    for name, entry in pool.map(fetch, brands):
        labels[name] = entry
        if "setid" in entry:
            url = "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=" + entry["setid"]
            add(("DailyMed · " + name.title(), url), *brands[name])
write("bulas-encontradas.json", labels)
write("referencias-refino.json", by_id)
print(len(by_id), "cards com referência mais específica;", [name for name, value in labels.items() if "error" in value])
