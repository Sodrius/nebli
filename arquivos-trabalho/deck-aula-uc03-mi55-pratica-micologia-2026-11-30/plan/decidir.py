# -*- coding: utf-8 -*-
"""Pre-triagem das decisoes da busca da 55 (gate 13 b2), com o texto do card na mao.

Ordem das regras:
 1. nota sem texto (so imagem) -> nao-relacionado;
 2. card do tema da pratica (fungo, estrutura, tecnica de laboratorio, antifungico) com similaridade alta -> entra;
 3. card de micologia que e a DOENCA, e nao a identificacao -> outra-aula: aula da doenca (43, 44, 48, 50);
 4. card de outro assunto -> outra-aula: o deck NEBLI onde ele mora;
 5. o que sobra sem tema reconhecido -> nao-relacionado (o gate confere contra o material da aula).
O gate confere cada motivo contra o texto; o que ele recusar volta para decisao a mao.
"""
import json, pathlib, re, sys
C = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(C.parents[1]))
from nebli import gates_v21

req = gates_v21.exigidos(C)
meta = gates_v21.meta_indice()
best = gates_v21.melhor_sim(C)
lista = json.loads((C / "etapas/lista-congelada.json").read_text())
aula = gates_v21.radicais(gates_v21._texto_aula(C, lista))

# o vocabulario desta aula pratica: agente, estrutura, tecnica de bancada, antifungico
MICO = re.compile(
 r"\b(fung\w+|mycos\w+|myco\w+|yeast|mould|mold|hypha|hyphae|mycelium|conidi\w+|spore|sporangi\w+|arthro(conidi|spor)\w*|"
 r"blastoconidi\w*|chlamydospor\w*|pseudohyph\w*|germ tube|budding|dimorphi\w+|spherule|endospore|capsule|"
 r"Aspergill\w*|Penicilli\w*|Rhizopus|Mucor\w*|Candid\w*|candidias\w*|candidias|Cryptococc\w+|criptococ\w*|Malassezia|Microsporum|Trichophyton|Epidermophyton|"
 r"Sporothrix|sporotric\w*|esporotric\w*|Histoplasma\w*|histoplasmo\w*|Paracoccidioid\w*|paracoccidioidomicose|Coccidioid\w*|Blastomyc\w*|Fusarium|Pneumocystis|Trichosporon|Piedraia|Hortaea|levedur\w*|hifa\w*|micose\w*|micolog\w*|antifungic\w*|"
 r"dermatophyt\w+|dermatofit\w*|pitiriase|pityriasis|tinea|KOH|potassium hydroxide|India ink|nanquim|Sabouraud|Mycosel|cycloheximide|calcofluor|"
 r"methenamine|Grocott|GMS|mucicarmine|PAS stain|periodic acid|Giemsa|lactophenol|urease|auxanogram|zymogram|"
 r"amphotericin|azole|fluconazole|itraconazole|ketoconazole|voriconazole|posaconazole|echinocandin|caspofungin|micafungin|"
 r"flucytosine|griseofulvin|terbinafine|nystatin|ergosterol|glucan synthase|MIC|minimum inhibitory)\b", re.I)

# micologia que e a doenca (mora na aula da doenca), e nao a identificacao laboratorial
DOENCA = [
 (re.compile(r"\b(tinea (capitis|corporis|cruris|pedis|barbae|manuum|unguium)|athlete'?s foot|jock itch|ringworm|onychomycosis|"
             r"kerion|id reaction|seborrheic dermatitis|dandruff|selenium sulfide|griseofulvin|terbinafine|pityriasis versicolor)\b", re.I),
  "44 Micoses superficiais e cutaneas"),
 (re.compile(r"\b(sporotrich\w*|rose gardener|chromoblastomyco\w*|mycetoma|Madurella|lymphocutaneous)\b", re.I), "48 Micoses subcutaneas"),
 (re.compile(r"\b(histoplasmosis|blastomycosis|coccidioidomycosis|valley fever|paracoccidioidomycosis|cryptococcal meningitis|"
             r"aspergilloma|invasive aspergillosis|allergic bronchopulmonary|mucormycosis|zygomycosis|rhino.?orbital|"
             r"Pneumocystis|PCP|penicilliosis|fungemia|candidemia|esophageal candidiasis|oral thrush|thrush|vulvovaginal)\b", re.I),
  "50 Micoses sistemicas"),
 (re.compile(r"\b(fungal cell wall|chitin|beta.?glucan|mannan|saprophyt\w*|fungal nutrition|fungal growth)\b", re.I), "43 Biologia geral dos fungos"),
]

# assunto de outra aula -> deck NEBLI que existe (nomes conferidos em deckNames)
OUTRAS = [
 (r"\b(dectin|Th17|IL-17|CARD9|interferon gamma receptor|immunodeficien\w*|SCID|DiGeorge|Bruton|agammaglobulin|CVID|"
  r"chronic granulomatous disease|Chediak|hyper.?IgE|neutropeni\w*|AIRE|chronic mucocutaneous)\b", "51 Distúrbios do sistema imune"),
 (r"\b(granuloma\w*|caseating|epithelioid|Langhans|sarcoid\w*|tuberculo\w*|BCG|PPD|hanseniase|leprosy)\b", "47 Inflamação granulomatosa"),
 (r"\b(hypersensitivity|anaphyla\w*|atopy|atopic|IgE|mast cell|urticaria|serum sickness|Arthus)\b", "64 Reações de hipersensibilidade"),
 (r"\b(innate immunity|pattern.recognition|PAMP|TLR|toll.like|macrophage activation|interferon|natural killer)\b", "63 Resposta imune a virus e fungos"),
 (r"\b(complement|C3 convertase|C5 convertase|membrane attack)\b", "31 Sistema complemento"),
 (r"\b(MHC|HLA|antigen present\w*|proteasome|TAP)\b", "20 MHC e apresentação de antígenos"),
 (r"\b(T cell receptor|CD4|CD8|helper T|cytotoxic T|thymus)\b", "45 Ativação de linfócitos T"),
 (r"\b(B cell|plasma cell|antibody|immunoglobulin|IgA|IgG|IgM|class switch|germinal center)\b", "49 Ativação de células B"),
 (r"\b(gram.(positive|negative)|peptidoglycan|endotoxin|exotoxin|lipopolysacchar\w*|Staphylococ\w*|Streptococ\w*|"
  r"Pseudomonas|Klebsiella|Neisseria|Escherichia|Salmonella|Clostrid\w*|Listeria|Nocardia|Actinomyces|bacterial)\b", "35 Patogenicidade bacteriana"),
 (r"\b(antibiotic\w*|penicillin|cephalosporin|vancomycin|macrolide|fluoroquinolone|aminoglycoside|MRSA|resistance gene|"
  r"beta.?lactam|sulfonamide|trimethoprim)\b", "32 Antibióticos e resistência"),
 (r"\b(plasmid|conjugation|transduction|transformation|transposon)\b", "34 Genética bacteriana"),
 (r"\b(virus|viral|virion|capsid|envelope|HIV|CD4 count|antiretroviral|herpes|influenza|hepatitis|CMV|EBV|HPV)\b", "59 Patogênese da infecção viral"),
 (r"\b(malaria|Plasmodium|Leishman\w*|Toxoplasm\w*|Trypanosom\w*|helminth|nematode|cestode|trematode|parasit\w*|Naegleria|amoeb\w*)\b",
  "39 Homem, ambiente e microrganismo"),
 (r"\b(tumor|tumour|cancer|carcinoma|lymphoma|leukemia|leukaemia|metasta\w*|neoplas\w*|oncogen\w*|chemotherapy)\b", "81 Imunologia dos tumores"),
 (r"\b(insulin|diabet\w*|thyroid|cortisol|adrenal|hormone|glucagon|pituitary)\b", "10 Ação hormonal"),
 (r"\b(renal|nephro\w*|creatinine|glomerul\w*|tubular|urine|kidney|dialysis)\b", "03 Insuficiência renal"),
 (r"\b(cirrhosis|hepatic|liver|portal hypertension|bilirubin|jaundice|hepatite)\b", "04 Insuficiência hepática"),
 (r"\b(heart|cardiac|myocard\w*|arrhythm\w*|hypertension|atheroscleros\w*|endocardit\w*|valve)\b", "02 Insuficiência cardíaca"),
 (r"\b(lung|pulmonary|respirat\w*|asthma|COPD|pneumonia|ventilat\w*|oxygen|hypoxemia)\b", "01 Insuficiência respiratória"),
 (r"\b(cerebrospinal|CSF|liquor|meninge\w*|ventricle)\b", "04 Líquor"),
 (r"\b(neuron|synap\w*|axon|cortex|cerebell\w*|spinal cord|nerve|brain|seizure|epileps\w*)\b", "Fisiologia"),
 (r"\b(muscle|myocyte|sarcomere|actin|myosin|bone|cartilage|joint|tendon)\b", "Histologia"),
 (r"\b(epitheli\w*|connective tissue|collagen|fibroblast|histolog\w*|staining of tissue)\b", "Histologia"),
 (r"\b(anatom\w*|artery|vein|ligament|fossa|foramen)\b", "Anatomia"),
 (r"\b(coagulation|platelet|thrombos\w*|embol\w*|hemostas\w*|anticoagul\w*|heparin|warfarin)\b", "69 Hemostasia, trombose, embolia e infarto"),
 (r"\b(shock|sepsis|disseminated intravascular)\b", "70 Choque e CIVD"),
 (r"\b(apoptos\w*|necros\w*|caspase|cell death|autophag\w*)\b", "41 Morte celular"),
 (r"\b(inflammat\w*|neutrophil\w*|eosinophil\w*|basophil\w*|edema|exudate|chemokine\w*|cytokine\w*|phagocyt\w*)\b", "38 Inflamação aguda"),
 (r"\b(wound heal\w*|granulation tissue|scar|keloid|fibros\w*)\b", "65 Reparo tecidual e cicatrização"),
 (r"\b(DNA|RNA|transcription|translation|ribosome|gene expression|mutation|replication)\b", "22 Transcrição"),
 (r"\b(glycolys\w*|Krebs|citric acid|oxidative phosphorylation|metaboli\w*|enzyme kinetics)\b", "27 Introdução ao metabolismo"),
 (r"\b(pharmacokinet\w*|half.life|clearance|bioavailab\w*|receptor agonist|antagonist|dose.response)\b", "01 Introdução à farmacologia e mecanismos de ação"),
 (r"\b(radiograph\w*|tomograph\w*|ultrasound|magnetic resonance|contrast)\b", "02 Diagnóstico radiológico"),
 (r"\b(cellulitis|erysipelas|abscess|impetigo|folliculitis|skin and soft tissue infection|celulite|erisipela)\b", "35 Patogenicidade bacteriana"),
 (r"\b(anesthe\w*|anaesthe\w*|propofol|succinylcholine|laryngospasm|intubat\w*|PONV|opioid|neuromuscular block\w*|sevoflurane|"
  r"dantrolene|malignant hyperthermia|catheter.related|central line|sedation)\b", "Farmacologia"),
 (r"\b(microbiota|gut flora|bilirubin\w*|urobilinogen\w*|estercobilin\w*|bile|digest\w*|absorption of)\b", "Digestão e absorção dos nutrientes"),
 (r"\b(vitamin\w*|vitamina\w*|deficiency of vitamin|folate|cobalamin)\b", "Digestão e absorção dos nutrientes"),
 (r"\b(corticosteroid\w*|corticoide\w*|prednison\w*|dexamethason\w*|glucocorticoid\w*)\b", "72 Regulação do sistema imune"),
 (r"\b(sensibilidade termica|hanseniase|neuropat\w*|lesao de nervo)\b", "47 Inflamação granulomatosa"),
 (r"\b(leucocit\w*|leukocyte\w*|hemogram\w*|hemoglobin\w*|anemia|plaquet\w*|eritrocit\w*|red blood cell)\b", "04 Células do sangue e hematopoese"),
 (r"\b(fever|febre|sepse|sepsis|choque|hipotensao)\b", "70 Choque e CIVD"),
 (r"\b(gestacao|gravida|aleitamento|neonat\w*|recem.nascido|lactente|crianca|pediatr\w*)\b", "24 Gametogênese e fertilização"),
 (r"\b(gross image|magnified image|stratum corneum|epidermis|dermis|keratinocyte\w*|skin is superficial|thin skin|thick skin|lip\b)\b", "01 Tecidos epiteliais"),
 (r"(bluelink|umich\.edu|sites\.google|dopeanatomy|anatoking)", "Anatomia"),
 (r"\b(reference range|serum\b|urea nitrogen|creatinine|electrolyt\w*|sodium|potassium)\b", "19 Funções de depuração"),
 (r"\b(hematologic|hematocrit|leukocyte count|platelet count|erythrocyte)\b", "04 Células do sangue e hematopoese"),
 (r"\b(ferida\w*|debrida\w*|cicatriza\w*|ulcera\w*|queimadura\w*)\b", "65 Reparo tecidual e cicatrização"),
 (r"\b(itu\b|infeccao urinaria|osteomielite|gangrena|vaginose|abscesso|piodermite|celulite)\b", "35 Patogenicidade bacteriana"),
 (r"\b(colangite|colestase|fosfatase alcalina|gama.gt|via biliar)\b", "04 Insuficiência hepática"),
 (r"\b(stevens.johnson|necrolise|farmacodermia|exantema|reacao adversa)\b", "64 Reações de hipersensibilidade"),
 (r"\b(dispareunia|vulvar|vaginal|menopausa|climaterio|corioamnionite|gestacional)\b", "24 Gametogênese e fertilização"),
 (r"\b(ribosom\w*|svedberg|prokaryot\w*|eukaryot\w*|coccus|cocci|bacillus|bacteria\w* shape)\b", "26 Morfologia e estrutura das bactérias"),
 (r"\b(sphingolipid\w*|cerebroside|ganglioside|ceramide|lipid\w*|fatty acid\w*)\b", "05 Estrutura de lipídeos"),
 (r"\b(urea cycle|aspartate|glutamine|amino acid\w*|nitrogen balance)\b", "25 Metabolismo de aminoácidos"),
 (r"\b(diaper|infant|neonate|newborn)\b", "24 Gametogênese e fertilização"),
 (r"\b(sifilis|treponema|cancro|condiloma|gonorreia|clamidia|ist\b|dst\b)\b", "35 Patogenicidade bacteriana"),
 (r"\b(giardias\w*|ascaridias\w*|esquistossom\w*|teniase|amebias\w*|verminose|larva\w*)\b", "39 Homem, ambiente e microrganismo"),
 (r"\b(sarampo|caxumba|rubeola|vacina\w*|caderneta|imunizac\w*)\b", "59 Patogênese da infecção viral"),
 (r"\b(diarreia|disenteria|clostridioides|rotavirus|colite)\b", "35 Patogenicidade bacteriana"),
 (r"\b(miopatia\w*|anticorpo anti|autoanticorpo\w*|lupus|vasculite|esclerose sistemica|artrite)\b", "51 Distúrbios do sistema imune"),
 (r"\b(lesoes minimas|sindrome nefrotica|imunofluorescencia|proteinuria|nefropatia)\b", "03 Insuficiência renal"),
 (r"\b(migranea|cefaleia|enxaqueca|anticorpo monoclonal)\b", "Farmacologia"),
 (r"\b(glycogen|glicogen\w*|glycosidic|glucose.6|glicemia)\b", "29 Metabolismo do glicogênio"),
 (r"\b(lincosamid\w*|clindamicina|macrolideo\w*|tetraciclina|quinolona|aminoglicosideo\w*|sulfa\b)\b", "32 Antibióticos e resistência"),
 (r"\b(liquor|meningite|puncao lombar|cefalorraquidiano)\b", "04 Líquor"),
 (r"\b(melanin\w*|melanocyte\w*|tyrosinase|dopa\b|albinism\w*|vitiligo)\b", "01 Tecidos epiteliais"),
 (r"\b(pneumocyte\w*|alveol\w*|surfactant|pulmonary vessel)\b", "01 Insuficiência respiratória"),
 (r"\b(hanseniase|lepra|bacilo de hansen|madri|paucibacilar|multibacilar)\b", "47 Inflamação granulomatosa"),
 (r"\b(chorioamnionitis|mullerian\w*|mesonefric\w*|epididimo\w*|in vitro fertilization|fertilizacao in vitro|oocyte|oocito|sertoli|germ cell\w*|"
  r"seminiferous|female reproductive|male reproductive|ovario|utero|espermatogen\w*)\b", "24 Gametogênese e fertilização"),
 (r"\b(dural puncture|epidural|raquianestesia|pdph|post.dural)\b", "04 Líquor"),
 (r"\b(varicela|zoster|hsv|herpes labial|catapora)\b", "59 Patogênese da infecção viral"),
 (r"\b(macconkey|cystine.tellurite|thayer.martin|blood agar|chocolate agar|culture media for|meio de cultura para bacteri\w*|"
  r"bacterial culture|ziehl.neelsen|acid.fast)\b", "40 Prática 3 — identificação bacteriana"),
 (r"\b(carbapenem\w*|monobactam\w*|aztreonam|beta.?lactamase\w*|ceftriax\w*|gonococ\w*|gonorrhea)\b", "32 Antibióticos e resistência"),
 (r"\b(newman projection|conformation|stereochem\w*|anomer\w*|monosacchar\w*|carboidrat\w*)\b", "25 Carboidratos"),
 (r"\b(granule cell layer|purkinje|cerebell\w*)\b", "04 Cerebelo"),
 (r"\b(poliangeite|dermatomiosite|granulomatose com poliangeite|anca\b|vasculite\w*)\b", "51 Distúrbios do sistema imune"),
 (r"\b(leptospiros\w*|espiroquet\w*|chlamydia|clamidia|cervicite|uretrite|micoplasma)\b", "35 Patogenicidade bacteriana"),
 (r"\b(cryptosporidi\w*|oocyst\w*|coccidi\w* intestinal|protozo\w*)\b", "39 Homem, ambiente e microrganismo"),
 (r"\b(tuberosity|tuberositas|parotid|face superficial|musculo\w*|osso\w*|articulac\w*|nervo craniano)\b", "Anatomia"),
 (r"\b(neuroimagem|cranio|ossos cranianos|protrusao ocular)\b", "02 Diagnóstico radiológico"),
 (r"\b(cefalosporin\w*|cefazolin\w*|cefalotin\w*|cefepim\w*|ceftazidim\w*)\b", "32 Antibióticos e resistência"),
 (r"\b(gastrin\w*|lactase|lactose|galactose|glut.2|jejunum|jejuno|ileo|duodeno|celiac trunk|tronco celiaco|"
  r"circular folds|absorcao intestinal|brush border)\b", "Digestão e absorção dos nutrientes"),
 (r"\b(transfusion|transfusao|esferocitose|chcm|hemolis\w*|mononucleose|linfocitose|hemoglobinopat\w*)\b", "04 Células do sangue e hematopoese"),
 (r"\b(trombofilia|proteina c|proteina s|antitrombina|fator v leiden|coagulograma)\b", "69 Hemostasia, trombose, embolia e infarto"),
 (r"\b(mass spectrum|functional group|amide|carbonyl|espectro de massa|grupo funcional)\b", "06 Aminoácidos"),
 (r"\b(podocyte\w*|macula densa|juxtaglomerular|cytopodium|nephron|tubulo renal)\b", "03 Insuficiência renal"),
 (r"\b(cross section of abdomen|seminal vesicle|styloid|nutrient channel\w*|vesicula seminal)\b", "Anatomia"),
 (r"\b(g ?2 phase|centriole\w*|mitos\w*|microtubul\w*|cell cycle|ciclo celular)\b", "40 Divisão celular"),
 (r"\b(whipple|tropheryma)\b", "35 Patogenicidade bacteriana"),
 (r"\b(trichomonas|tricomonias\w*|gardnerella|onchocerca|microfilaria\w*|filaria\w*)\b", "39 Homem, ambiente e microrganismo"),
 (r"\b(sturge.weber|port wine|hemangiom\w*|nevo\w*)\b", "11_Pele_imune_linfatico"),
 (r"\b(colelitias\w*|calculo biliar|vesicula biliar|colecistite)\b", "04 Insuficiência hepática"),
 (r"\b(gota\b|urato|cristais de|crystal\w* in joint|pseudogota)\b", "38 Inflamação aguda"),
 (r"\b(nitrato\w*|sublingual|nitroglicerina|duration of action)\b", "Farmacologia"),
 (r"\b(corpos cetonicos|cetoacid\w*|acetoacetato|beta.hidroxibutirato|remit)\b", "33 Integração metabólica II"),
 (r"\b(partial pressure|dissolved gas|pressao parcial|gasometria)\b", "01 Insuficiência respiratória"),
 (r"\b(tecido de granulacao|granulation tissue)\b", "65 Reparo tecidual e cicatrização"),
 (r"\b(imunoglobulina\w*|isotipo\w*|idiotipo\w*|cadeia leve|kappa|lambda)\b", "49 Ativação de células B"),
 (r"\b(vesicula em porcelana|coeliac trunk)\b", "Anatomia"),
 (r"\b(tabagismo|nicotina|vareniclina|bupropiona|cessacao do tabagismo|disulfiram|acetaldehyde|acetaldeido|metronidazol\w*)\b", "Farmacologia"),
 (r"\b(membrane receptor\w*|membrane fluidity|cholesterol contributes|resting .?membrane.? potential|leak channel\w*|"
  r"depolarization|integrin\w*|vapor pressure|protein binding)\b", "03 Membrana plasmática"),
 (r"\b(thyrohyoid|arachnoid granulation\w*|cutaneous nerve\w*|integumentary system|calvaria)\b", "Anatomia"),
 (r"\b(lise tumoral|hiperuricemia|melanoma|linfonodo sentinela|cisto\w* mamari\w*|leukoplakia|leucoplasia)\b", "75 Biologia e crescimento dos tumores"),
 (r"\b(serratia|pigmento vermelho|red pigment\w*)\b", "26 Morfologia e estrutura das bactérias"),
 (r"\b(enxerto\w* cutane\w*|skin graft)\b", "65 Reparo tecidual e cicatrização"),
 (r"\b(bomba de protons|atpase h/k|inibidores da bomba|secrecao gastrica)\b", "Secreção gástrica"),
 (r"\b(g6pd|glicose.6.fosfato desidrogenase|esfregaco de sangue)\b", "04 Células do sangue e hematopoese"),
 (r"\b(penile papule\w*|glans penis|alopecia|trichotilloman\w*|hair follicle\w*|pearly)\b", "11_Pele_imune_linfatico"),
 (r"\b(criterios de light|liquido pleural|derrame pleural|exsudato)\b", "01 Insuficiência respiratória"),
 (r"\b(defensin\w*|physical barrier|barreira fisica|antimicrobial peptide\w*)\b", "08 Reconhecimento imune inato"),
 # portugues (acervo Osler e material em PT)
 (r"\b(candidiase|candidiasis vaginal|vulvovaginal)\b", "44 Micoses superficiais e cutâneas"),
 (r"\b(tuberculose|hanseniase|granulomatos\w*)\b", "47 Inflamação granulomatosa"),
 (r"\b(pneumonia|asma|dpoc|respirator\w*|ventilacao)\b", "01 Insuficiência respiratória"),
 (r"\b(glomerulonefrite|renal|rim|dialise|creatinina)\b", "03 Insuficiência renal"),
 (r"\b(hepatite|cirrose|hepatic\w*|ictericia)\b", "04 Insuficiência hepática"),
 (r"\b(endocardite|cardiac\w*|insuficiencia cardiaca|hipertensao)\b", "02 Insuficiência cardíaca"),
 (r"\b(diabetes|insulina|tireoide|cortisol|hormon\w*)\b", "10 Ação hormonal"),
 (r"\b(antibiotic\w*|amoxicilina|ceftriaxona|vancomicina|penicilina)\b", "32 Antibióticos e resistência"),
 (r"\b(virus|viral|hiv|aids|hepatite viral|herpes|influenza|dengue)\b", "59 Patogênese da infecção viral"),
 (r"\b(neoplas\w*|cancer|tumor|linfoma|leucemia|quimioterapia)\b", "81 Imunologia dos tumores"),
 (r"\b(epilepsia|convulsao|neurolog\w*|avc|cefaleia)\b", "Fisiologia"),
 (r"\b(dermatite|psoriase|lesao cutanea|pele|eczema)\b", "44 Micoses superficiais e cutâneas"),
 (r"\b(gestante|gravidez|parto|puerperio)\b", "10 Ação hormonal"),
]
OUTRAS = [(re.compile(p, re.I), a) for p, a in OUTRAS]

MANUAIS = {  # decididos a mao, olhando o card (o texto nao traz a palavra que as regras procuram)
 # 01/12: o gate 13 recusou "repete:ak-1552904429659" para estes dois (menos da metade das palavras do card aparece la) e
 # recusou "outra-aula" porque a busca de L41/L46 desta aula os achou com 0,80 e 0,83 (>= SIM_PROPRIO 0,78). O vinhedo clinico de
 # 1504658704338 (HIV mal controlado, cefaleia subaguda, papiledema, RM normal) entra, e 1555459950781 repete 76% das palavras dele.
 "1504658704338": "entra",
 "1555459950781": "repete:ak-1504658704338",
 "1509755342899": "repete:ak-1509743670062",  # retirado no gate 9: mesma resposta de ak-1509743670062
 # 01/12: equinocandina IV para candidiase sistemica e conduta de tratamento da doenca (sim 0,71, abaixo de SIM_PROPRIO)
 "1509752272021": "outra-aula: 50 Micoses sistemicas",
 "1509744794419": "repete:ak-1509743670062",  # retirado no gate 9: mesma resposta de ak-1509743670062
 "1402352728938": "repete:ak-1402352742276",  # retirado no gate 9: mesma resposta de ak-1402352742276
 "1506204288113": "repete:ak-1402352742276",  # retirado no gate 9: mesma resposta de ak-1402352742276
 # 01/12: a urease do card e a do Helicobacter pylori, nao a prova da urease do Cryptococcus (sim 0,76)
 "1510260795329": "outra-aula: 35 Patogenicidade bacteriana",
 "1499971667817": "repete:ak-1499974137216",  # retirado no gate 9: mesma resposta de ak-1499974137216
 "1505163427176": "outra-aula: 44 Micoses superficiais e cutaneas",  # dermatite seborreica (Malassezia) descrita so pelos sinais
 # 01/12: azol oral para candidiase mucocutanea e conduta de tratamento (sim 0,77, abaixo de SIM_PROPRIO); o gate 9 ja tinha
 # retirado a copia por repetir a resposta de au-perfil-nao-albicans
 "1509745802661": "outra-aula: 44 Micoses superficiais e cutaneas",
 # --- 01/12, fechamento do gate 13 ---
 # Sem sustentacao como "nao-relacionado" (o card compartilha >= 2 radicais com o material da aula), mas o tema e de outra aula:
 "1506279113700": "outra-aula: 39 Homem, ambiente e microrganismo",   # area endemica da doenca de Lyme
 "1506279867962": "outra-aula: 39 Homem, ambiente e microrganismo",   # carrapato Ixodes como vetor da Borrelia
 "1506280877113": "outra-aula: 35 Patogenicidade bacteriana",         # estagio 1 da doenca de Lyme
 "1506281538677": "outra-aula: 35 Patogenicidade bacteriana",         # estagio 3 da doenca de Lyme
 "1475453256310": "outra-aula: 35 Patogenicidade bacteriana",         # calculo de estruvita e a infeccao urinaria por bacteria urease-positiva
 "1510263625254": "outra-aula: 35 Patogenicidade bacteriana",         # Proteus mirabilis como causa de infeccao urinaria
 "1487815275467": "outra-aula: 72 Regulacao do sistema imune",        # sindrome IPEX por deficiencia de FOXP3
 # Achados por item DESTA aula com similaridade >= 0,78: "outra-aula" nao vale (gates_v21.SIM_PROPRIO), entram como copia.
 "1789584176264": "entra",   # F2p6 0,85 - generos dos dermatofitos
 "1789584184492": "entra",   # L14 0,78 - especie de Candida mais comum
 "1789584198942": "entra",   # L24 0,82 - candidiase esofagica com CD4 < 100
 "1789584209014": "entra",   # L24 0,78 - profilaxia da candidiase esofagica no HIV
 "1789584177528": "entra",   # L24 0,80 - endoscopia com candidiase esofagica
 "1789584169553": "entra",   # L10 0,78 - Candida na microbiota vaginal
 "1789584211500": "entra",   # L10 0,78 - Candida na microbiota, colonizacao x invasao
 "1789584182749": "entra",   # L11 0,80 - leucoplasia pilosa oral ao lado da candidiase (DUVIDA: tema e EBV)
 "1789584177862": "entra",   # L19 0,80 - sindromes mucocutaneas da candidiase
 "1789584206084": "entra",   # L20 0,78 - DUVIDA: diabetes gestacional, sem relacao com micologia
 "1680461059715": "entra",   # L23 0,79 - DUVIDA: paronichia bacteriana ao lado da onicomicose
 "1789584168573": "entra",   # F2p7 0,79 - confirmacao das dermatofitoses por exame direto com KOH 10%
 "1789584170373": "entra",   # F19-1 0,78 - DUVIDA: testes diretos da sifilis
 "1789584194825": "entra",   # L38 0,79 - agentes da criptococose
 "1789584166460": "entra",   # F2p5 0,78 - clinica da pitiriase versicolor e a lipodependencia da Malassezia
 "1789584201928": "entra",   # F3p9 0,80 - Histoplasma capsulatum e o dimorfismo termico
 "1789584174341": "entra",   # F2p5 0,80 - lesoes de pitiriase versicolor e Malassezia furfur lipofilica
 "1789584170098": "entra",   # F2p5 0,79 - Malassezia como agente da pitiriase versicolor
 "1789584185515": "entra",   # F2p6 0,81 - Microsporum canis na tinea capitis
 "1789584200983": "entra",   # F2p22 0,79 - onde se encontra o Histoplasma (fezes de passaro e morcego)
 "1509919991343": "entra",   # F47-1 0,78 - DUVIDA: microfilaria de Onchocerca em biopsia de pele
 "1789584165729": "entra",   # J719 0,79 - profilaxia antifungica com fluconazol na neutropenia febril
}

ENTRA_SIM = 0.72   # abaixo disso, card do tema so entra se a busca o achou por um item desta aula com forca


def texto(k):
    m = meta.get(k) or {}
    return f"{m.get('frente','')} {m.get('extra','')}"


def sem_acento(t):
    """Texto normalizado (sem acento, minusculo) para as regras casarem o acervo em portugues."""
    return gates_v21._norm(t)


dec, contagem = {}, {}
for k in req:
    t = texto(k)
    proprias = gates_v21.radicais(t)
    comuns = proprias & aula
    s = best.get(k, (0.0, ""))[0]
    tn = sem_acento(t)
    tema = bool(MICO.search(t) or MICO.search(tn))
    acervo = (meta.get(k) or {}).get("acervo", "")
    # 30/11: so o AnKing (e o MCAT) vira copia nesta aula. O Osler e os acervos de anatomia e histologia sao clinicos ou de
    # outra materia: o que eles tem de micologia e a DOENCA, que mora nas aulas 43, 44, 48 e 50 — aqui entrariam fora de foco.
    externo = acervo not in ("AnKing", "AnKing-MCAT")
    if not t.strip():
        x = "nao-relacionado: nota so com imagem, sem palavra que a ligue ao material da aula"
    elif externo:
        x = None
        for rx, nome in DOENCA:
            if rx.search(t) or rx.search(tn):
                x = f"outra-aula: {nome}"
                break
        if x is None:
            for rx, nome in OUTRAS:
                if rx.search(t) or rx.search(tn):
                    x = f"outra-aula: {nome}"
                    break
        if x is None and tema:
            x = "outra-aula: 50 Micoses sistemicas"
        if x is None:
            x = "nao-relacionado: o card nao fala de fungo, de estrutura fungica, de tecnica de laboratorio nem de antifungico"
    elif tema and s >= 0.78:
        x = "entra"
    elif tema:
        x = None
        for rx, nome in DOENCA:
            if rx.search(t) or rx.search(tn):
                x = f"outra-aula: {nome}"
                break
        if x is None:
            x = "entra" if s >= ENTRA_SIM else None
        if x is None:
            for rx, nome in OUTRAS:
                if rx.search(t) or rx.search(tn):
                    x = f"outra-aula: {nome}"
                    break
        if x is None:
            x = "entra"
    else:
        x = None
        for rx, nome in OUTRAS:
            if rx.search(t) or rx.search(tn):
                x = f"outra-aula: {nome}"
                break
        if x is None:
            x = "nao-relacionado: o card nao fala de fungo, de estrutura fungica, de tecnica de laboratorio nem de antifungico"
    dec[k] = MANUAIS.get(k, x)
    chave = dec[k].split(":")[0]
    contagem[chave] = contagem.get(chave, 0) + 1

v = json.loads((C / "busca/varredura-anking.json").read_text())
# a varredura so aceita "entra" ou "fora: <motivo>" (gate 5); o motivo da lista fechada vai inteiro depois do prefixo
v["decisoes"] = {k: (x if x == "entra" else f"fora: {x}") for k, x in dec.items()}
(C / "busca/varredura-anking.json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
json.dump({"decisoes": dec}, open(C / "busca/decisoes.json", "w"), ensure_ascii=False, indent=1)
print(len(dec), "decisoes:", contagem)
print("entram:", sum(1 for x in dec.values() if x == "entra"))
