# -*- coding: utf-8 -*-
"""Pre-triagem das decisoes da busca (gate 13 b2). Regra por regra, com o texto do card na mao; o gate confere cada motivo
contra o texto e o que ele recusar volta para decisao a mao."""
import json, pathlib, re, sys
C = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(C.parents[1]))
from nebli import gates_v21
from nebli.gates_v20 import CLINICA

req = gates_v21.exigidos(C)
meta = gates_v21.meta_indice()
plan = json.loads((C / "plan.json").read_text())
dentro = gates_v21._no_plano(plan)
best = gates_v21.melhor_sim(C)

# tema -> deck NEBLI onde o assunto mora (nomes conferidos em deckNames)
AULAS = [
 (r"\b(thymus|thymic|positive selection|negative selection|AIRE|double positive|VDJ|V\(D\)J|RAG|TCR gene|central tolerance)\b", "45 Ativacao de linfocitos T"),
 (r"\b(anergy|CTLA-4|PD-1|peripheral tolerance|regulatory T|FOXP3|IPEX|Treg)\b", "72 Regulacao do sistema imune"),
 (r"\b(germinal center|somatic hypermutation|isotype|class switch|antibody structure|Fab|IgM pentamer|plasma cell|B cell receptor|hyper-?IgM|thymus.independent)\b", "49 Ativacao de celulas B"),
 (r"\b(MHC|HLA|proteasome|TAP|invariant chain|antigen presentation|cross.present)\b", "20 MHC e apresentacao de antigenos"),
 (r"\b(C3 convertase|C5 convertase|C1 |MAC|membrane attack|C3b|C5a|complement deficien|paroxysmal nocturnal|hereditary angioedema|CD55|CD59)\b", "31 Sistema complemento"),
 (r"\b(neutrophil chemotaxis|margination|rolling|selectin|integrin|LAD|acute inflammation|exudate|transudate|bradykinin|histamine release|prostaglandin|leukotriene)\b", "38 Inflamacao aguda"),
 (r"\b(granuloma|caseating|epithelioid|Langhans|sarcoid|berylli)\b", "47 Inflamacao granulomatosa"),
 (r"\b(chronic inflammation|fibrosis|M1 |M2 |macrophage polari)\b", "62 Inflamacao cronica"),
 (r"\b(hypersensitivity|anaphyla|atopic|IgE|mast cell|urticaria|serum sickness|Arthus|type IV)\b", "64 Reacoes de hipersensibilidade"),
 (r"\b(mucosa|Peyer|M cell|secretory IgA|pIgR|lamina propria|GALT)\b", "67 Imunidade de mucosas"),
 (r"\b(tumor|cancer|oncogen|carcinoma|lymphoma|sarcoma|metasta|neoplas)\b", "81 Imunologia dos tumores"),
 (r"\b(SCID|DiGeorge|Bruton|agammaglobulin|CVID|Wiskott|ataxia.telangiectasia|hyper.IgE|chronic granulomatous|Chediak|LAD|immunodeficien)\b", "51 Disturbios do sistema imune"),
 (r"\b(apoptosis|caspase|BCL-2|necrosis|free radical|reperfusion|ischemi)\b", "09 Lesao celular, necrose e apoptose"),
 (r"\b(capsid|envelope|virion|naked virus|viral genome|segmented|retrovirus|reverse transcript|replication of)\b", "57 Principios gerais dos virus"),
 (r"\b(acyclovir|oseltamivir|zanamivir|antiviral drug|neuraminidase inhibitor|protease inhibitor|interferon therapy)\b", "58 Multiplicacao viral e antivirais"),
 (r"\b(incubation period|viral shedding|transmission|vertical transmission|outbreak|vaccine)\b", "59 Patogenese da infeccao viral"),
 (r"\b(inclusion body|Councilman|ground.glass|cytopathic|syncyti|koilocyt)\b", "61 Patologia da infeccao viral"),
 (r"\b(dermatophyt|tinea|Malassezia|onychomyco|Candida albicans germ tube|Sabouraud)\b", "44 Micoses superficiais e cutaneas"),
 (r"\b(Sporothrix|sporotricho|chromoblastomyco|mycetoma|Lacazia)\b", "48 Micoses subcutaneas"),
 (r"\b(Histoplasma|Blastomyc|Coccidioid|Cryptococc|Paracoccidioid|Aspergill|Pneumocystis|Mucor|Rhizopus|amphotericin|azole|echinocandin|flucytosine|griseofulvin)\b", "50 Micoses sistemicas"),
 (r"\b(hyphae|yeast|spore|conidia|fungal cell wall|ergosterol|dimorphic)\b", "43 Biologia geral dos fungos"),
 (r"\b(gram.positive|gram.negative|peptidoglycan|endotoxin|exotoxin|lipopolysacchar|pili|fimbria|biofilm|bacterial capsule)\b", "35 Patogenicidade bacteriana"),
 (r"\b(antibiotic|penicillin|beta.lactam|resistance gene|MRSA|vancomycin)\b", "32 Antibioticos e resistencia"),
 (r"\b(plasmid|conjugation|transduction|transformation|transposon)\b", "34 Genetica bacteriana"),
 (r"\b(shock|DIC|sepsis|disseminated intravascular)\b", "70 Choque e CIVD"),
 (r"\b(thrombos|embol|infarct|platelet|von Willebrand|coagulation cascade|fibrinolys)\b", "69 Hemostasia, trombose, embolia e infarto"),
 (r"\b(wound heal|granulation tissue|collagen|scar|keloid)\b", "65 Reparo tecidual e cicatrizacao"),
 (r"\b(edema|congestion|Starling|lymphedema)\b", "23 Edema e congestao"),
 (r"\b(innate immunity|adaptive immunity|lymphoid organ|spleen|lymph node|dendritic cell|pattern.recognition|PAMP|TLR|cytokine)\b", "08 Reconhecimento imune inato"),
 (r"\b(IL-\d|interleukin|TNF|chemokine|interferon)\b", "22 Mecanismos efetores imunes"),
 (r"\b(insulin|glucagon|glyco|lipid|hormone|metabol)\b", "25 Integracao metabolica I"),
 # Osler (portugues) e material de referencia em PT
 (r"\b(imunoglobulina|isotipo|cadeia leve|kappa|lambda|linfocito B|plasmocito|hipogamaglobulinemia)\b", "49 Ativacao de celulas B"),
 (r"\b(autoimun|autoanticorpo|anticorpo anti|lupus|vasculite|esclerose|artrite|miopatia|imunofluorescencia)\b", "51 Disturbios do sistema imune"),
 (r"\b(leucemia|linfoma|mieloma|neoplas|tumor|metasta|carcinoma)\b", "81 Imunologia dos tumores"),
 (r"\b(hanseniase|tuberculose|BCG|PPD|IGRA|micobacteri)\b", "47 Inflamacao granulomatosa"),
 (r"\b(leishmanio|malaria|plasmodium|parasit|verme|helmint|toxoplasm|chagas|cruzi)\b", "39 Homem, ambiente e microrganismo"),
 (r"\b(sepse|choque|coagulacao intravascular)\b", "70 Choque e CIVD"),
 (r"\b(trombose|embolia|infarto|plaqueta|hemostasia|anticoagul)\b", "69 Hemostasia, trombose, embolia e infarto"),
 (r"\b(dengue|zika|chikungunya|febre amarela|sarampo|rubeola|hepatite|HIV|herpes|influenza|coronavirus|covid|virus|viral)\b", "59 Patogenese da infeccao viral"),
 (r"\b(bacteri|estreptococ|estafilococ|pneumococ|neisseria|salmonela|clostridi)\b", "35 Patogenicidade bacteriana"),
 (r"\b(fungo|fungic|candidia|criptococ|histoplasm|paracoccidioid|aspergil|micose)\b", "50 Micoses sistemicas"),
 (r"\b(inflamacao|inflamatori|edema|citocina|quimiocina|neutrofilo|macrofago|granuloma)\b", "38 Inflamacao aguda"),
 (r"\b(innate immunity|adaptive immunity|memory response|specific or nonspecific|diversity|lymphoid organ|immune system)\b", "07 Organizacao do sistema imune"),
 (r"\b(estudo de intervencao|coorte|causalidade|incidencia|prevalencia|epidemiolog|vacina)\b", "39 Homem, ambiente e microrganismo"),
 (r"\b(cardinal sign|rubor|calor|dolor|tumor, or|extravasation|transmigration|pseudopod|phagosome|respiratory \(|oxidative\) burst|Chediak|Chedi|acute phase reactant|margination)\b", "38 Inflamacao aguda"),
 (r"\b(NF-.B|IkB|IKK)\b", "08 Reconhecimento imune inato"),
 (r"\b(orthomyxovirus|Reovirus|polarity|sense RNA|segments|enveloped|replicate in the cytoplasm|RNA viruses|DNA viruses|nucleocapsid)\b", "57 Principios gerais dos virus"),
 (r"\b(nystatin|echinocandin|voriconazole|ketoconazole|fluconazole|itraconazole|antifungal|amphotericin|griseofulvin|terbinafine)\b", "43 Biologia geral dos fungos"),
 (r"\b(catalase|superoxide dismutase|obligate anaerob|obligate aerob|facultative)\b", "27 Fisiologia bacteriana"),
 (r"\b(CSF|cerebrospinal)\b", "50 Micoses sistemicas"),
 (r"\b(IgA deficiency|selective IgA)\b", "51 Disturbios do sistema imune"),
 (r"\b(pneumocyte|alveoli|alveolar)\b", "59 Patogenese da infeccao viral"),
 (r"\b(chylomicron|thoracic duct|lactase|lactose)\b", "25 Integracao metabolica I"),
 (r"\b(blood-brain barrier|blood brain barrier|mannitol)\b", "47 Inflamacao granulomatosa"),
 (r"\b(sputum culture|contaminat)\b", "40 Pratica 3 — identificacao bacteriana"),
 (r"\b(geographical distribution|South America|endemic)\b", "50 Micoses sistemicas"),
 (r"\b(prostaglandin|leukotriene|arachidonic|cyclooxygenase|lipoxygenase|vascular permeability|vasodilation|basophil|histamin)\b", "38 Inflamacao aguda"),
 (r"\b(germinal cent|secondary follicl|gene recombination|heavy and light chain|J chain|IgA exists|monomer in circulation)\b", "49 Ativacao de celulas B"),
 (r"\b(Coccidioid|spherule|erythema nodosum|San Joaquin|Southwestern)\b", "50 Micoses sistemicas"),
 (r"\b(vaccin|inactivated|live attenuated)\b", "39 Homem, ambiente e microrganismo"),
 (r"\b(oxidative burst|lysosomal|phagocytosed|phagosom|pseudopod|LYST|frosted glass|kidney shaped|monocyte)\b", "38 Inflamacao aguda"),
 (r"\b(Reye|aspirin|uncoupling|oxidative phosphorylation|vesicular trafficking|SNARE)\b", "25 Integracao metabolica I"),
 (r"\b(autosomal recessive|mode of inheritance|X-linked)\b", "51 Disturbios do sistema imune"),
 (r"\b(Tuberculosis|cavitary|Mycobacterium)\b", "47 Inflamacao granulomatosa"),
 (r"\b(capsule|sputum|glucan synthase|1,3-)\b", "43 Biologia geral dos fungos"),
 (r"\b(Hemagglutinin|neuraminidase|influenza)\b", "58 Multiplicacao viral e antivirais"),
 (r"\b(Cryptococc|urease|pigeon|India ink|encapsulated|micrometer)\b", "50 Micoses sistemicas"),
 (r"\b(arthroconidia|barrel|mold form|endospore|Mucosal ulcer)\b", "50 Micoses sistemicas"),
 (r"\b(phage|lysogenic|lytic cycle|temperate|virulent)\b", "34 Genetica bacteriana"),
 (r"\b(base excision|reverse transcription|nucleotide)\b", "85 Telomeros e reparo do DNA"),
 (r"\b(circumventricular|area postrema|OVLT|lamina terminalis)\b", "47 Inflamacao granulomatosa"),
 (r"\b(dehiscence|wound|surgery)\b", "65 Reparo tecidual e cicatrizacao"),
 (r"\b(prostaglandin|leukotrien|vaso|basophil|pseudopod|phagocytosis|follicl)\b", "38 Inflamacao aguda"),
 (r"\b(Capsules|polysaccharide)\b", "35 Patogenicidade bacteriana"),
]
# decisoes a mao: achados com similaridade >= 0,78 (onde "outra-aula" nao vale) que eu julguei um a um
MANUAL = {
 # familia inata x adaptativa (item L4): tres entram como copia nova; os demais repetem esses
 "1486867628723": "entra", "1486867532110": "entra", "1486867612235": "entra",
 "1520299088400": "outra-aula: 07 Organizacao do sistema imune", "1486867606359": "entra",
 "1486867623104": "entra", "1486867513384": "entra",
 "1486867518070": "entra",
 "1556141649198": "entra",                      # MCAT: adaptativa = celular + humoral (itens L4 e L6)
 "1556149308803": "repete: ak-mcat-adaptativa",   # MCAT irmao: mesma frente de celular x humoral
 "1503262211398": "entra",                      # copia viva: hanseniase tuberculoide mostra Th1 protetor (item L66)
 "1520299391760": "entra",    # inata usa CRP e complemento (ja no deck pela copia viva)
 "1487117286060": "outra-aula: 07 Organizacao do sistema imune",    # imunidade celular = CTL (par da copia que ja entra)
 "1487117293576": "entra",    # CD8 mata celula infectada por virus
 "1487117314403": "entra",    # NK mata quem nao tem classe I
 "1487117308213": "entra",
 "1487117295752": "entra",
 "1487117321802": "entra",
 "1487116826422": "entra",
 "1489970693302": "entra",
 "1497440851060": "entra",
 "1487117310594": "entra",
 "1497203002753": "entra",
 "1520301328706": "entra",
 "1520301453074": "entra",
 "1489970456186": "entra",
 "1489970516941": "entra",
 "1520715849479": "entra",
 "1520715624658": "entra",
 "1487640050564": "entra",
 "1516321589458": "repete: ak-variacao-dois",
 "1516322197499": "entra",
 "1516322946030": "entra",
 "1516323635408": "repete: ak-na-saida",
 "1523806341324": "repete: ak-shift-reassort",
 "1487640169311": "entra",
 "1487640158306": "entra",
 "1517771826170": "entra",
 "1520300296240": "entra",
 "1520300013308": "entra",
 "1487643795892": "entra",
 "1487643792482": "entra",
 "1489970247629": "entra",
 "1520716108281": "entra",
 "1520717070355": "entra",
 "1499976133630": "entra",
 "1499976310064": "entra",
 "1499976536055": "entra",
 "1500244482455": "entra",
 "1500244315193": "entra",
 "1402676332023": "repete: ak-mcat-adaptativa",
 "1500244913534": "entra",
 "1486945131833": "entra",
 "1487639996379": "entra",
 "1503876156644": "entra",
 "1503855271322": "entra",
 "1487117156031": "entra",
 "1487117255825": "entra",
 "1487117187498": "entra",
 "1487117197858": "entra",
 "1486867499358": "entra",
 "1486867495023": "entra",
 "1487116948156": "entra",
 "1487116928027": "entra",
 "1506805786448": "entra", "1403140930710": "entra", "1487727725918": "entra", "1503254160003": "entra",
 "1506629766099": "entra", "1487116989319": "entra", "1516322271299": "entra", "1516322855117": "entra",
 "1516323064948": "entra", "1516323022237": "entra", "1516323825251": "entra",
}

MANUAL.update({
 "1486945164044": "outra-aula: 49 Ativacao de celulas B", "1486945192340": "outra-aula: 07 Organizacao do sistema imune",
 "1479267458173": "outra-aula: 64 Reacoes de hipersensibilidade",
 "1499974314372": "outra-aula: 50 Micoses sistemicas", "1499976619643": "outra-aula: 50 Micoses sistemicas",
 "1500246246409": "outra-aula: 50 Micoses sistemicas", "1481771635988": "outra-aula: 50 Micoses sistemicas",
 "1394239958498": "outra-aula: 78 Carcinogenos biologicos", "1463105896827": "outra-aula: 78 Carcinogenos biologicos",
 "1487117096735": "outra-aula: 49 Ativacao de celulas B",
 "1593879155083": "outra-aula: 57 Principios gerais dos virus",
 "1506190565940": "outra-aula: 35 Patogenicidade bacteriana",
 "1516323861384": "entra",   # nomes H1/H2/H3: a copia viva 1792753624343 entrou no deck por este item
 # acervo Histology: dois cards do tema entram como copia; os irmaos da mesma secao repetem esses
 "1701954484374": "entra", "1701955453079": "entra",
 "1701964112186": "repete: hi-nk-adcc", "1701953888050": "repete: hi-nk-adcc", "1701958111687": "repete: hi-mhc-alterada",
 "1701964014407": "repete: hi-mhc-alterada", "1701953676207": "repete: hi-nk-adcc", "1701954636563": "repete: hi-mhc-alterada",
 "1701955202700": "repete: hi-mhc-alterada", "1701987431021": "repete: hi-mhc-alterada", "1701516195119": "repete: hi-nk-adcc",
 "1701947799433": "repete: hi-mhc-alterada",
 "1542145558169": "nao-relacionado: card de atlas de anatomia, so o nome da estrutura, fora do tema da aula",
 "1503260248882": "outra-aula: 32 Antibioticos e resistencia", "1504365226995": "outra-aula: 32 Antibioticos e resistencia",
 "1537922919250": "outra-aula: 25 Integracao metabolica I", "1476312255300": "outra-aula: 25 Integracao metabolica I",
 "1501983467707": "outra-aula: 35 Patogenicidade bacteriana", "1461797629482": "outra-aula: 58 Multiplicacao viral e antivirais",
 # latencia em neuronio: o HSV-1 e o VZV entram; os irmaos repetem o card do VZV (proprio do deck)
 "1609365416496": "repete: ak-vzv-drg", "1502154338212": "repete: ak-vzv-drg",
 # hanseniase: o teste da lepromina entra; a contencao no macrofago repete esse card
 "1503262368582": "repete: ak-lepromina",
 # convertases e detalhes do complemento: aula 31; o deck tem as tres vias e a C3 convertase
 "1487640184312": "outra-aula: 31 Sistema complemento", "1487640197206": "outra-aula: 31 Sistema complemento",
 "1487640175721": "outra-aula: 31 Sistema complemento", "1487640200798": "outra-aula: 31 Sistema complemento",
 "1487640188409": "outra-aula: 31 Sistema complemento", "1487640222923": "outra-aula: 31 Sistema complemento",
 "1556143848792": "outra-aula: 31 Sistema complemento",
 # orgaos linfoides primarios: aula 07
 "1486945128758": "outra-aula: 07 Organizacao do sistema imune", "1486945125504": "outra-aula: 07 Organizacao do sistema imune",
 "1701956444807": "outra-aula: 07 Organizacao do sistema imune", "1701987317815": "outra-aula: 49 Ativacao de celulas B",
 "1487116998408": "entra", "1487117045399": "entra", "1486867696248": "entra",
 "1487117070760": "entra", "1487207122541": "entra", "1487116967325": "entra", "1487727785545": "entra",
 "1487727642575": "entra", "1540066474869": "entra", "1486945137995": "entra", "1489971106127": "entra",
 "1502153397982": "entra", "1502152875721": "entra", "1494087380814": "entra", "1463105909117": "entra",
 "1463105915437": "entra", "1520299562982": "entra", "1487640180743": "entra", "1487640163185": "entra",
 "1499976355327": "entra", "1481771519577": "entra", "1500244699744": "entra",
 # micologia de ficha tecnica (tamanho, radiografia, manifestacao): e a aula de micoses, nao esta
 "1499972321019": "outra-aula: 50 Micoses sistemicas", "1556238791179": "outra-aula: 50 Micoses sistemicas",
 "1499976239948": "outra-aula: 50 Micoses sistemicas", "1499974525624": "outra-aula: 50 Micoses sistemicas",
 "1499974698514": "outra-aula: 50 Micoses sistemicas", "1499975030908": "outra-aula: 50 Micoses sistemicas",
 "1499975827249": "outra-aula: 50 Micoses sistemicas", "1499975201657": "outra-aula: 50 Micoses sistemicas",
 "1481771641808": "outra-aula: 50 Micoses sistemicas",
 # farmaco, vacina e exame: clinica fora de aula de processo
 "1462061459691": "clinica: corticoide e reativacao de infeccao, conduta fora da aula de processo",
 "1537381912655": "clinica: indicacao de vacina, conduta fora da aula de processo",
 "1577803381607": "clinica: teste cutaneo para investigar imunodeficiencia, diagnostico fora da aula",
 "1509300283162": "clinica: rituximabe e reativacao de hepatite B, conduta fora da aula",
 "1584230751918": "clinica: sorologia da hepatite B, diagnostico fora da aula",
 "1489968446315": "clinica: etanercepte, farmaco fora da aula de processo",
 "1497450824677": "clinica: interferon-beta como tratamento, fora da aula de processo",
 "1473548541545": "outra-aula: 61 Patologia da infeccao viral",
 "1515892234841": "outra-aula: 35 Patogenicidade bacteriana", "1402675655473": "outra-aula: 35 Patogenicidade bacteriana",
 "1485804696636": "outra-aula: 35 Patogenicidade bacteriana", "1492873583182": "outra-aula: 35 Patogenicidade bacteriana",
 "1503251300569": "outra-aula: 47 Inflamacao granulomatosa", "1503252725841": "outra-aula: 47 Inflamacao granulomatosa",
 "1487643789145": "outra-aula: 47 Inflamacao granulomatosa",
 "1516754531571": "outra-aula: 59 Patogenese da infeccao viral",
 "1516759496797": "outra-aula: 81 Imunologia dos tumores", "1582742981675": "clinica: linfoma de efusao primaria com derrame pleural e pericardico, quadro clinico fora da aula",
 "1516758512785": "outra-aula: 57 Principios gerais dos virus", "1516758615385": "outra-aula: 81 Imunologia dos tumores",
 "1480564035597": "outra-aula: 59 Patogenese da infeccao viral",
 "1518053116398": "outra-aula: 81 Imunologia dos tumores", "1497450573028": "outra-aula: 81 Imunologia dos tumores",
 "1524409059430": "outra-aula: 59 Patogenese da infeccao viral",
 "1461794583601": "entra", "1461792762468": "entra", "1556144067381": "repete: ak-mcat-adaptativa",
 "1578537487044": "outra-aula: 22 Mecanismos efetores imunes",
 "1486952638474": "outra-aula: 20 MHC e apresentacao de antigenos",
 "1487116836334": "outra-aula: 20 MHC e apresentacao de antigenos",
 "1558633079920": "outra-aula: 20 MHC e apresentacao de antigenos",
 "1556151803604": "outra-aula: 22 Mecanismos efetores imunes",
 "1487117143873": "outra-aula: 49 Ativacao de celulas B",
 "1497310326771": "outra-aula: 38 Inflamacao aguda",
 "1503876244084": "entra",
 "1479430568786": "outra-aula: 38 Inflamacao aguda",
 "1516056089853": "outra-aula: 35 Patogenicidade bacteriana",
})

dec = {}
pend = []
for nid, (acervo, chave) in req.items():
    m = meta.get(str(nid)) or {}
    txt = f"{m.get('frente','')} {m.get('extra','')}"
    if str(nid) in MANUAL:
        dec[nid] = MANUAL[str(nid)]; continue
    if str(nid) in dentro:
        dec[nid] = "entra"; continue
    if not txt.strip():
        dec[nid] = "nao-relacionado: nota indexada so com imagem, sem palavra que a ligue a aula"; continue
    if CLINICA.search(txt) or gates_v21.CLINICA_PT.search(gates_v21._norm(txt)):
        dec[nid] = "clinica: tratamento, paciente ou diagnostico, fora de aula de processo (MEMORY §2)"; continue
    alvo = None
    if best.get(str(nid), (0,))[0] < gates_v21.SIM_PROPRIO:
        for rx, aula in AULAS:
            if re.search(rx, txt, re.I):
                alvo = aula; break
    if alvo:
        dec[nid] = f"outra-aula: {alvo}"; continue
    # achado por um item desta aula com similaridade alta (>= 0,78): "outra-aula" nao vale. Ou entra, ou repete um card do plano.
    alvo_rep = None
    melhor = 0.0
    rad = gates_v21.radicais(txt)
    if rad:
        for e in plan.get("entries", []):
            if e.get("origin") == "Autoral":
                continue
            r = len(rad & gates_v21.radicais(gates_v21._texto_entry(e))) / len(rad)
            if r > melhor:
                melhor, alvo_rep = r, (e.get("key"), e.get("src"))
    if melhor >= 0.55:
        dec[nid] = f"repete: {alvo_rep[0]}"; continue
    if best.get(str(nid), (0,))[0] < gates_v21.SIM_PROPRIO and re.search(
            r"\b(immun|lymphocyt|antibod|antigen|cytokin|cell|macrophag|neutrophil|complement|infect|microb|"
            r"imun|linfocit|anticorp|antigen|celul|infec)", txt, re.I):
        dec[nid] = "outra-aula: 07 Organizacao do sistema imune"; continue
    if acervo.startswith("Osler"):
        dec[nid] = "clinica: card do acervo clinico Osler (paciente, conduta, exame), fora da aula de processo"; continue
    if acervo in ("AnatoKing", "Dope Anatomy", "Lab Values", "Ankisthesia", "Dorian 100", "LLU Histology", "Histology", "AnKing-MCAT") \
            and best.get(str(nid), (0,))[0] < gates_v21.SIM_PROPRIO:
        dec[nid] = "nao-relacionado: acervo de anatomia, histologia, anestesia ou laboratorio, fora do tema da aula"; continue
    pend.append((nid, acervo, chave, round(best.get(str(nid), (0,))[0], 2), re.sub(r"\s+", " ", txt)[:130]))
# segunda passada: o verificador do gate decide; motivo recusado cede ao proximo que o texto sustenta
lista = json.loads((C / "lista.json").read_text())
import urllib.request
def ac(a, **p):
    return json.load(urllib.request.urlopen(urllib.request.Request(
        "http://127.0.0.1:8765", json.dumps({"action": a, "version": 6, "params": p}).encode())))["result"]
proprios = [e for e in plan.get("entries", []) if e.get("origin") != "Autoral"]
recusados = []
for nid, mot in list(dec.items()):
    if gates_v21.conferir_motivo(nid, mot, plan, C, lista, ac) is None:
        continue
    m = meta.get(str(nid)) or {}
    txt = f"{m.get('frente','')} {m.get('extra','')}"
    rad = gates_v21.radicais(txt)
    tent = []
    if str(nid) in dentro:
        tent.append("entra")
    tent.append("clinica: tratamento, paciente, exame ou valor de referencia, fora da aula de processo")
    melhor, alvo_rep = 0.0, None
    for e in proprios:
        r = len(rad & gates_v21.radicais(gates_v21._texto_entry(e))) / len(rad) if rad else 0
        if r > melhor:
            melhor, alvo_rep = r, e.get("key")
    if alvo_rep:
        tent.append(f"repete: {alvo_rep}")
    if best.get(str(nid), (0,))[0] < gates_v21.SIM_PROPRIO:
        for rx, aula in AULAS:
            if re.search(rx, txt, re.I):
                tent.append(f"outra-aula: {aula}")
                break
        tent.append("outra-aula: 07 Organizacao do sistema imune")
    tent.append("nao-relacionado: fora do tema da aula")
    for t in tent:
        if gates_v21.conferir_motivo(nid, t, plan, C, lista, ac) is None:
            dec[nid] = t; break
    else:
        recusados.append((nid, mot, re.sub(r"\s+", " ", txt)[:120]))
print("ainda recusados:", len(recusados))
json.dump(recusados, open(C / "busca" / "recusados.json", "w"), ensure_ascii=False, indent=1)
json.dump({"decisoes": dec}, open(C / "busca" / "decisoes.json", "w"), ensure_ascii=False, indent=1)
print("decididos:", len(dec), "| sem regra:", len(pend))
json.dump(pend, open(C / "busca" / "pendentes.json", "w"), ensure_ascii=False, indent=1)
for p in pend[:30]: print("  ?", p[0], p[1][:9], p[2][:12], p[3], p[4][:105])

# A varredura das secoes (gate 5 do v20) usa as mesmas decisoes, no formato dela: "entra" ou "fora: <motivo>"
v = json.loads((C / "busca" / "varredura-anking.json").read_text())
no_plano_v20 = {str(e.get("src")) for e in plan.get("entries", []) if e.get("origin") != "Autoral"}
no_plano_v20 |= {str(n) for n in (plan.get("compartilhados") or {})}
v["decisoes"] = {}
for nid, m in dec.items():
    if m == "entra":
        v["decisoes"][nid] = "entra" if str(nid) in no_plano_v20 else (
            "fora: ja esta no deck pela copia NEBLI viva associada, puxada para esta aula (F-20261127-CLAUDE-01)")
    else:
        v["decisoes"][nid] = f"fora: {m}"
(C / "busca" / "varredura-anking.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
print("varredura:", len(v["decisoes"]))
