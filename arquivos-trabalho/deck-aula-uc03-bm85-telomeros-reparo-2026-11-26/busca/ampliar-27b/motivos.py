import json,re,sys
S=sys.argv[1]
sys.path.insert(0,S)
from entra import ENTRA
rows=json.load(open(S+'/tabela.json'))
REG=[
 (r"CRISPR|cloning|cDNA|PCR|Taq|plasmid", "22 DNA recombinante"),
 (r"drug|chemotherap|vaccine|cyclophosph|ifosfamide|platin|rituximab|vemurafenib|dabrafenib|panobinostat|vorinostat|NRTI|tenofovir|lamivud|efavirenz|zidovud|statin|IMAO|IBP|aciclovir|azitromic|alkylating|retino|BCG|isoniazid|hydralazine|lupus|anesthetic|xenon|remifentanil|dantrolene|dexameth|sunitinib|irinotecan|topotecan|dactinomycin|andexanet|fibrate|proteasome|OCP|contracep|anticoncep|fármaco|farmacolog|tratamento|profilaxia|agonist|antagonist|α1|α2|Beta receptors", "Farmacologia"),
 (r"spermat|oocyte|Follicular Development|LH|menstrual|Menstrual|Infertilidade|Ovariana", "24 Gametogênese e fertilização"),
 (r"osteocyte|osteoclast|fibroblast|neuron|Perikaryon|megakaryo|Platelet Formation|hepatocyte|Hepatocyte|desmosome|Desmosome|cilia|Ciliary|keratinocyte|Neutrophil|Myometrium|Granulosa|Cytotoxic T|Circulation and Activation|Lymphoid Nodules|Collagen|Procollagen", "Histologia"),
 (r"HIV|reverse transcriptase|transcriptase reversa", "58 Multiplicação viral e antivirais"),
 (r"HPV|EBV|Epstein|HHV|hepatitis B|HBV", "78 Carcinógenos biológicos"),
 (r"V\(D\)J|RAG|recombination in heavy|terminal deoxy", "18 Recombinação V(D)J"),
 (r"oncogene|tumor suppressor|\bRb\b|p53|Knudson|two-hit|BRAF|HER2|VHL|WT1|WAGR|Denys|PTEN|neurofibro|Merlin|BCR|myc|Li-Fraumeni|CDKN2A|retinoblastoma|both alleles|ALK|EGFR|Wilms|von Hippel|cyclin D1|BRCA", "76 Oncogenes e genes supressores de tumor"),
 (r"colorectal|colonic|colon|polyp|adenoma|APC|FAP|KRAS|serrated|MUTYH|SMAD|DCC|Lynch|Colorretal", "79 Carcinogênese sequencial"),
 (r"hallmark|tumor|cancer|câncer|neoplas|lymphoma|linfoma|carcinoma|dysplasia|metasta|angiogen|Warburg|leukemia|leucemia|melanoma|sarcoma|clonality|mama|mamá|Mama|Ovário|ovarian|endometri|Endométrio|leiomyom|Brenner|cystadenoma|uterine|Bethesda|tireoide|Tireoid|myeloma|Waldenstr|Trombocitemia|Oncohemat|Pâncreas|Pênis|Colo de Útero|Espinocelular|Ewing|breast|Pulmão|Próstata|prostate|Germinativas", "75 Biologia e crescimento dos tumores"),
 (r"apopto|necros|cell death|pyknosis|calcification|cellular injury|cell injury|free radical|atrophy|nucleus is|eosino|basophilic|psammoma|Fas|perforin", "09 Lesão celular, necrose e apoptose"),
 (r"trinucleotide|fragile x|huntington|deamination|depurination|frameshift|nonsense|missense|silent mutation|point mutation|endonuclease|exonuclease|mutation(s)? (in|of) DNA|Which type of DNA mutation|chromosomal mutation|nucleotide change|sickle|Phe508|Becker", "12 DNA mutação, lesão e reparo"),
 (r"replicat|polymerase|primer|Okazaki|helicase|topoisomerase|single[- ]strand|semiconservative|fidelity|3' hydroxyl|triphosphate bond", "21 Replicação"),
 (r"miRNA|micro RNA", "54 RNAs não codificadores"),
 (r"translation|ribosom|tRNA|codon|signal recognition|signal sequence|Golgi|glycosylation|A site|eEF|stop codon", "23 Tradução e código genético"),
 (r"transcri|promoter|splic|mRNA|cap|poly-?A|polyadenyl|silencer|lariat|imprint", "22 Transcrição"),
 (r"chromatin|histone|nucleosome|heterochromatin|euchromatin|Barr|lyonization|H1\b", "38 Núcleo interfásico"),
 (r"purine|pyrimidine|nucleotide|nucleoside|hydrogen bond|Chargaff|backbone|helix|5' end|3' end|nitrogenous|negatively charged|ATP\.|riboflavin|ribose", "20 Estrutura dos ácidos nucleicos"),
 (r"cell cycle|mitosis|meiosis|metaphase|anaphase|telophase|G 0|G0|G 1|G1|interphase|S phase|cyclin|CDK|nondisjunction|chromosome|chromatid|labile|stable|segregation|aneuploid|centriole|growth factors|mitogen", "40 Divisão celular"),
 (r"UV|radiation|melanin|carcinogen", "77 Carcinógenos físicos e químicos"),
 (r"T cell|T-cell|thymus|Thymocyte|thymic|NK|natural killer|MHC|immunoglobulin|IgA|antibod|B cell|B-cell|lymphocyte|Lymphocyt|Hassall|TECs|Imunoglob|Follicular Dendritic|plasma cells", "45 Ativação de linfócitos T"),
 (r"G6PD", "11 Via das pentoses e radicais livres"),
 (r"glycogen|glyco|glucose|ketogen|cetog|insulin|Diabet|metabol|oxidation|carnitine|electron transport|ETC|ATP synthase|citric|Cetoacidose|Hipercolesterol|cholesterol|Vmax|V max|enzyme|catalysis|nucleophile|hybridization|Hct", "27 Introdução ao metabolismo"),
 (r"membrane|BBB|barrier|ligands", "03 Membrana plasmática"),
 (r"lymph node|Lymph node|nodes|membrane$|Perineal|joint|canal|plicae|Basal nuclei|Hypothalamus|Integumentary|Endocrine system|Telencéfalo|Dermátomos|broad ligament|trochoid|Spine", "Anatomia"),
 (r"stress|Stress|cortisol|epinephrine|depression|anger|DASH|blood pressure|diet|Anorexia|Obesidade|bone|Peak bone|thyroid follicle|T3|Hipotireoid|Wilson|ceruloplasmin|Talassemia|Heinz|Vitamin|Vitamina|PaO|V/Q|O 2|pulse pressure|cardiomyopathy|Tryptase|anaphylaxis|weight|Mobilograma|Pré-Natal|Hemocromatose|Trombose|Trombofilia|CSF|Lab|heritability|Type I error|alleles|genetic drift|molecular clock|Demographic|linked|chromosome pairs|Esclerose|Scl-70|SA node|hyperkalemia|Cirrose|Tuberculose|Pneumocist|Mononucleose|Diálise|Lewy|Esofagite|Fissura|Nefropatia|Multimídia|Herpes|Cancroide|Violência|RN exposto|ADAMTS13|vWF|Factor X|Hemoglobin|Hematologic", "Fisiologia"),

]
dec=json.load(open(sys.argv[2]))['decisoes']
out={}; manual=[]
for r in rows:
    n=r['nid']; d=r['dec']
    if int(n) in ENTRA: out[n]='entra'; continue
    if d and not d.startswith('outra'): continue
    if d.startswith('outra') and r['sim']<0.78: continue   # decisão anterior que segue valendo
    t=r['frente']+' '+r['extra']
    f=r['flags']
    if 'C' in f and re.search(r"treat|tratamento|therap|screen|rastreio|Rastreio|paciente|Paciente|patients|present|diagnos|prognos|risk|risco|profilaxia|Multimídia|demographic|terapêutica", t):
        out[n]='clinica'; continue
    if 'O' in f:
        deck=next((dk for rx,dk in REG if re.search(rx,t)),None)
        if deck: out[n]='outra-aula:'+deck; continue
    if 'N' in f: out[n]='nao-relacionado'; continue
    if 'C' in f: out[n]='clinica'; continue
    manual.append(r)
MANUAL={'1716930664829':'21 Replicação','1713989536307':'22 Transcrição','1608071267743':'Farmacologia','1509219333804':'Farmacologia','1712801079621':'Farmacologia','1554010433135':'40 Divisão celular','1789584171380':'75 Biologia e crescimento dos tumores','1789584171153':'75 Biologia e crescimento dos tumores','1789584170377':'75 Biologia e crescimento dos tumores','1518215567480':'75 Biologia e crescimento dos tumores','1473733443878':'09 Lesão celular, necrose e apoptose','1484603739496':'76 Oncogenes e genes supressores de tumor','1478995519935':'12 DNA mutação, lesão e reparo','1487727719025':'51 Distúrbios do sistema imune','1467682438089':'21 Replicação','1559601756506':'40 Divisão celular'}
for r in list(manual):
    if r['nid'] in MANUAL: out[r['nid']]='outra-aula:'+MANUAL[r['nid']]; manual.remove(r)
json.dump(out,open(S+'/novas.json','w'),ensure_ascii=False,indent=0)
json.dump(out,open(S+'/novas.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(len(out),Counter(v.split(':')[0] for v in out.values()))
for r in manual: print('MANUAL',r['nid'],r['sim'],r['flags'],r['frente'][:120])
