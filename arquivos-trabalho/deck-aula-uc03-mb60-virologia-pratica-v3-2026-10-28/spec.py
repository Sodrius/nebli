# Especificação curada — 60 Virologia prática (UC03 P3, Microbiologia; Prof. Enrique Boccardo; 149 lâminas = parte Ia 1–77, parte Ib 78–149).
# Pipeline v9 (28/10): o deck nasce de compreensao-aula.json (26 blocos) e segue a ordem das lâminas Ia; a Ib repete e acrescenta o estudo
# dirigido do efeito citopático (90–120), que entra na ordem das lâminas. Cada autoral vem de uma motivação congelada na E3 (m1–m19).
# História: o vírus só vive em célula viva, então estudá-lo é fazê-lo crescer ou achar suas peças. Métodos diretos (microscopia, cultivo, proteínas,
# ácidos nucleicos) detectam o vírus; o indireto (sorologia) detecta a resposta do hospedeiro; a escolha segue a pergunta. Em cultura, uma
# partícula infecciosa faz uma placa (ou foco), e sem placa mede-se o ponto final (TCID50, LD50); a curva em um passo mostra eclipse e latência.
# Anticorpos entram pela hemaglutinação e sua inibição, pela neutralização e pelo ELISA; os métodos moleculares (PCR, Ct) medem a carga viral;
# no fim, o efeito citopático agrupa os vírus pelo que fazem à célula (lise, sincício, inclusão) sem identificá-los.
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, acervo

PIPELINE_VERSAO = 9
SECOES_MOTIVO = ""
_S = "busca/secoes/"
SECOES_DA_AULA = [
    "_FirstAid_01_Biochem_03_Laboratory_Techniques_01_PCR_Polymerase_Chain_Reaction.txt",
    "_Bootcamp_Genetics_05_Laboratory_Techniques_01_Polymerase_Chain_Reaction.txt",
    "_B_B_07_Cell_Bio_02_Laboratory_Techniques_01_PCR_Extra.txt",
    "_FirstAid_01_Biochem_03_Laboratory_Techniques_06_Enzyme_linked_immunosorbent_assay.txt",
    "_Bootcamp_Genetics_05_Laboratory_Techniques_05_ELISA.txt",
    "_B_B_07_Cell_Bio_02_Laboratory_Techniques_04_ELISA_Extra.txt",
    "_FirstAid_01_Biochem_03_Laboratory_Techniques_03_Blotting_procedures_Basics.txt",
    "_Bootcamp_Genetics_05_Laboratory_Techniques_03_Southern_Western_and_Northern_Blots.txt",
    "_B_B_07_Cell_Bio_02_Laboratory_Techniques_02_Blotting_Extra.txt",
]
AUTORAL_EXCECAO = ("A aula é de métodos de virologia (placa de lise, foco, TCID50 e LD50, curva em um passo, hemaglutinação e sua inibição, neutralização, "
                   "Ct do PCR em tempo real e efeito citopático por vírus) e o AnKing só tem PCR, ELISA, blots, inclusões e sincícios; busca nos três "
                   "caminhos não achou os outros métodos em nenhum acervo (AnKing, MCAT, Histology, Kenhub e NEBLI vivo).")
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-mb60-20261028a"
SHORT = "mb60v"
LESSON = "2026-uc03-microbiologia-60-virologia-pratica"
DECK = "NEBLI::UC03::P3::Microbiologia::60 Virologia prática"
CRITERIOS = "MEMORY.md + pipeline v9 (EXECUCAO-DECK-AULA) + FEEDBACKS até F-20261028-CLAUDE-01 + GUIA_CARDS.md de 28/10 + deck de referência UC08-BC10"
_IMGS = ("diluicao", "placas", "placa-esquema", "foco", "curva", "ha", "hi-placa", "neutral", "elisa", "pcr", "taqman", "ct", "wb-hiv",
         "polio", "adeno", "herpes", "sarampo", "vaccinia", "hsv-tempo")
MEDIA = {f"mb60-{n}.png": f"img/mb60-{n}.png" for n in _IMGS}
IMG = lambda n, w=460: f'<img src="mb60-{n}.png" width="{w}">'
BUSCA = ("Três caminhos (28/10): seções de recurso do AnKing (Laboratory Techniques: PCR, ELISA, blots; Approach to Virology; Basics of Virology; "
         "busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); significado em AnKing, nos acervos externos e no NEBLI vivo, "
         "uma consulta por conceito do mapa (busca/semantica.jsonl). ")


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    return acervo(nid, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)


EXCLUIDOS = [
 (1467771853847, "primer de RNA na replicação do DNA: outra aula (Biologia Molecular, replicação)"),
 (1468549192518, "clonagem a partir de mRNA e transcriptase reversa: clonagem é de outra aula de técnicas; o RT-PCR entra pelo card autoral"),
 (1468549318455, "Southwestern blot (proteínas que ligam DNA): não aparece na aula"),
 (1468597206819, "RFLP: análise de polimorfismo, outra aula (genética)"),
 (1550834594078, "anemia falciforme como exemplo de RFLP: outra aula"),
 (1468549269015, "Northern blot e expressão gênica: a aula só mostra blot de DNA e de proteína (Southern e Western)"),
 (1468549263734, "Northern blot exige gel: o Northern não aparece na aula"),
 (1506299289407, "linfadenite com células de Warthin-Finkeldey: clínica do sarampo, 61 Patologia da infecção viral"),
]
FORA_DO_RECORTE = [
 "Tabela de amostra por sítio e transporte a 4 °C e −20 °C (lâminas 6 e 8): dado de bancada, sem questão de prova; vai no Extra do card de colheita.",
 "Microscopia eletrônica (lâmina 13), imunofluorescência e imunohistoquímica (70–73), hibridização in situ (59–60) e teste rápido de influenza (76): coberto pelo Extra dos cards de método; sem motivação própria congelada.",
 "Lista de painéis comerciais de PCR e microarranjo (lâmina 75): ilustração.",
 "Rotavírus, vírus de Wallal, Ebola, HBV e VSR em tecido (lâminas 112–117): a patologia viral é a aula 61.",
 "Cultura normal, perda de material citoplasmático e vias de inoculação no ovo (93–94, 30): detalhe de bancada.",
]
A_ = "A-mapa"; B_ = "B-cultivo"; C_ = "C-quantificar"; D_ = "D-sorologia"; E_ = "E-molecular"; F_ = "F-citopatico"

CARDS = [
 # ---------- Mapa dos métodos (lâminas 3–9) ----------
 au("au-direto", "<b>Indirect</b> viral diagnostic methods, which detect the host's antibodies, are called {{c1::serological}} methods",
    "V-pilar", A_, "Diagnóstico direto × indireto", 3, "lâminas 3 e 147; prova 2025 P3 3.3", motivacao="m1",
    extra="Antibodies appear days after infection, so serology shows exposure and immune state, not a virus present now.<br>Direct methods find the virus or its parts: culture, antigen detection, PCR and electron microscopy."),
 au("au-amostra", "A patient whose <b>acute</b> serum lacks antibodies but whose convalescent serum has them shows {{c1::seroconversion}}",
    "V-prova", A_, "Duas amostras: fase aguda e convalescença", 7, "lâmina 7; provas 2015 P2 4.7 e 2018 P3 1.6", motivacao="m2",
    extra="Antibodies absent or low in the first serum and present or higher in the second show a new infection.<br>A single sample may not separate recent from old exposure."),
 au("au-grupos", ORG("<b>Laboratory diagnosis</b> of viral infection is grouped as:<br>1. {{c1::Classical}} (culture, isolation, serology)<br>2. {{c1::Rapid}}<br>3. {{c1::Molecular}}"),
    "R-org", A_, "Clássico, rápido e molecular", 9, "lâmina 9", motivacao="m1", organizador=True,
    extra="Rapid methods are antigen-antibody reactions: hemagglutination inhibition, complement fixation, enzyme immunoassay and latex agglutination.<br>Molecular methods analyze viral nucleic acids or proteins."),
 # ---------- Cultivo e isolamento (14–16) ----------
 au("au-cultivo", ORG("<b>Obligate intracellular parasites</b>, viruses are isolated only in living hosts:<br>1. {{c1::Cell cultures}}<br>2. {{c1::Embryonated chicken eggs}}<br>3. {{c1::Laboratory animals}}"),
    "A-aula", B_, "Hospedeiros do isolamento viral", 16, "lâminas 14–16; Jawetz p. 416", motivacao="m3", organizador=True,
    extra="Each infected cell releases new virions, so growth amplifies the signal and explains the high sensitivity.<br>A fast-growing virus can overgrow another, giving a false isolation.<br>Culture is the gold standard but slow."),
 # ---------- Placas de lise e focos (17–25) ----------
 au("au-diluicao", "Before a <b>plaque assay</b>, the virus stock is {{c1::serially diluted}} so single plaques can be counted",
    "A-aula", C_, "Diluição seriada antes da placa", 17, "lâmina 17; Jawetz p. 417", motivacao="m4",
    extra="Each tube is more dilute than the previous one, so few infectious particles reach each plate.<br>Each particle then makes a separate plaque that can be counted.<br>" + IMG("diluicao", 420)),
 au("au-placa-meio", "A <b>plaque assay</b> covers the cells with {{c1::semisolid}} medium, so progeny virus infects only neighboring cells",
    "V-prova", C_, "Meio semissólido confina o vírus à vizinhança", 18, "lâmina 18; Jawetz p. 417", motivacao="m4",
    extra="In liquid medium the progeny would spread through the whole dish and every cell would lyse.<br>After several cycles, the neighbors die in a small circle and form a clear plaque.<br>" + IMG("placa-esquema", 420)),
 au("au-pfu", "In a <b>plaque assay</b>, the titer is expressed in {{c1::PFU}} per mL, because one infectious particle makes one plaque",
    "V-prova", C_, "Uma partícula = uma placa; PFU/mL", 21, "lâminas 19–21; Jawetz p. 417", motivacao="m5",
    extra="PFU means plaque-forming units; the plaque count at a countable dilution, corrected for dilution and inoculum volume, gives PFU/mL.<br>Only infectious particles make plaques, so the total particle count is usually higher.<br>" + IMG("placas", 380)),
 au("au-placa-limite", "A <b>plaque assay</b> works only for viruses that grow in a monolayer and cause cell {{c1::lysis}}",
    "A-aula", C_, "Limite da placa: monocamada e lise", 21, "lâmina 21", motivacao="m6",
    extra="Lysis is what clears the cells and leaves the plaque.<br>A virus that does not lyse its host makes no plaque, and one that transforms the cells makes a focus instead."),
 au("au-foco", "In a <b>focus assay</b>, a transforming virus makes cells lose {{c1::contact inhibition}} and pile up into a focus",
    "A-aula", C_, "Foco de transformação: perda da inibição por contato", 22, "lâminas 22–24", motivacao="m6",
    extra="Normal cells stop growing when they touch and stay in a monolayer; a transformed cell keeps dividing over its neighbors.<br>Each focus, like each plaque, comes from one infectious event.<br>" + IMG("foco", 380)),
 # ---------- Curva de crescimento (26–28) ----------
 au("au-eclipse", "In the <b>growth curve</b>, the {{c1::eclipse}} lacks infectious intracellular virions and the {{c2::latent}} period lacks extracellular virions",
    "V-prova", C_, "Eclipse × latência", 27, "lâminas 26–28", motivacao="m7",
    extra="After entry the virion is taken apart and its genome takes over the cell, so nothing infectious can be found yet.<br>Latency ends when the first progeny is released, so it outlasts the eclipse; yield is the virions released per cell.<br>" + IMG("curva", 400)),
 # ---------- Ponto final (29–38) ----------
 au("au-tcid50", "<b>Half</b> of the cultures show cytopathic effect at the {{c1::TCID50}}, and half of the animals die at the {{c1::LD50}}",
    "V-prova", C_, "TCID50 e LD50", 37, "lâminas 37–38; Jawetz p. 417", motivacao="m8",
    extra="Both come from the endpoint method, used for viruses that make no plaques or foci. TCID50 (tissue culture infectious dose 50, also ID50) is the infectious dose in culture; LD50 is the lethal dose 50.<br>Each dilution is read as yes or no.<br>"),
 # ---------- Efeito citopático (primeira apresentação 31–36) ----------
 au("au-ecp-def", "Degenerative changes of <b>cultured cells</b> caused by certain viruses are the {{c1::cytopathic effect}}",
    "V-prova", F_, "Efeito citopático agrupa, não identifica", 32, "lâminas 31–32 e 91; apostila UC3; prova 2015 P2 4.3", motivacao="m16",
    extra="It only suggests a group of viruses, because different viruses can cause similar changes.<br>In culture it is also the effect read for TCID50.<br>" + IMG("hsv-tempo", 400)),
 au("au-ecp-lista", ORG("<b>Cytopathic effect</b> includes:<br>- {{c1::altered cell shape}}<br>- {{c1::loss of adhesion}}<br>- {{c1::lysis}}<br>- {{c1::membrane fusion}}<br>- {{c1::inclusion bodies}}<br>- {{c1::apoptosis}}"),
    "A-aula", F_, "As seis alterações do efeito citopático", 32, "lâmina 32 e 92; apostila UC3", motivacao="m16", organizador=True,
    extra="Lysis and apoptosis kill the cell, fusion makes syncytia, and inclusion bodies are often where virions are assembled.<br>Each virus favors some of these, so the pattern points to a group."),
 # ---------- Sorologia (39–49) ----------
 au("au-ha", "Viruses with a hemagglutinin link red cells into a lattice, so <b>hemagglutination</b> gives the viral {{c1::titer}}",
    "V-prova", D_, "Hemaglutinação e título viral", 42, "lâminas 41–44; Jawetz p. 418; prova 2018 P3 1.2", motivacao="m9",
    extra="Without virus, red cells sink into a button; with virus, they form a lattice. The titer is the highest dilution that still agglutinates.<br>It counts infectious and noninfectious particles alike.<br>" + IMG("ha", 420)),
 au("au-hi", "In a positive <b>hemagglutination inhibition</b> test, red cells settle as a {{c1::button}} because antibody blocks the hemagglutinin",
    "V-prova", D_, "Inibição da hemaglutinação", 45, "lâminas 45–47; provas 2018 P3 1.2, 2024 P3 1.6 e 2025 P3 3.3", motivacao="m10",
    extra="Antibody coats the hemagglutinin, so the virus cannot bridge the red cells.<br>With known antibodies the test identifies the virus; with a known virus it measures the patient's antibodies.<br>" + IMG("hi-placa", 420)),
 au("au-neutral", "A <b>neutralizing</b> antibody can block viral {{c1::attachment}} or {{c1::uncoating}}",
    "A-aula", D_, "Neutralização por anticorpo", 48, "lâminas 48–49", motivacao="m11",
    extra="It covers the proteins the virus uses to attach or enter, or stabilizes the capsid so uncoating fails.<br>In the assay, more serum means fewer infected cells; blocking endocytosis is less certain.<br>" + IMG("neutral", 420)),
 # ---------- ELISA (50–54) ----------
 au("au-elisa", "In a sandwich <b>ELISA</b>, the enzyme-linked antibody binds only if the {{c1::antigen}} was held by the capture antibody",
    "V-prova", D_, "ELISA em sanduíche", 54, "lâminas 50–54", motivacao="m12",
    extra="The detection antibody carries an enzyme that converts the substrate into color, so without antigen nothing is retained and the substrate stays colorless.<br>The color grows with the amount of antigen held, so the plate can be read and automated.<br>" + IMG("elisa", 340)),
 # ---------- PCR (61–66) ----------
 au("au-pcr-exp", "In an ideal <b>PCR</b> cycle, DNA doubles because the polymerase copies {{c1::each strand}} from a primer",
    "V-prova", E_, "PCR dobra o alvo a cada ciclo", 62, "lâminas 61–62 e 65", motivacao="m13",
    extra="Each strand is copied once per cycle, so growth is exponential in the ideal case, then flattens at a plateau when reagents are limiting.<br>Only the exponential phase reflects how much target there was at the start, which is what real-time PCR reads.<br>" + IMG("pcr", 440)),
 au("au-rt", "To detect an <b>RNA virus</b> by PCR, its genome is first converted to {{c1::cDNA}}",
    "V-prova", E_, "RT-PCR para vírus de RNA", 74, "lâminas 74 e 147; prova 2025 P3 3.3", motivacao="m13",
    extra="Reverse transcriptase makes the cDNA because Taq polymerase copies only DNA; the combined reaction is RT-PCR.<br>The same reaction can run in real time to measure viral load."),
 au("au-taqman", "A <b>TaqMan probe</b> has a reporter and a {{c1::quencher}}, and polymerase cleavage releases fluorescence",
    "A-aula", E_, "Sonda TaqMan: repórter e quencher", 64, "lâmina 64", motivacao="m14",
    extra="While the probe is intact the quencher silences the reporter, so light means the target was copied.<br>SYBR Green instead lights up on any double-stranded DNA.<br>" + IMG("taqman", 420)),
 au("au-ct", "In real-time <b>PCR</b>, the {{c1::cycle threshold}} falls when there is more virus at the start",
    "V-prova", E_, "Ct menor = mais carga viral", 65, "lâminas 63–66", motivacao="m14",
    extra="The cycle threshold, written Ct, is the cycle where fluorescence crosses the threshold: more starting copies cross it sooner.<br>A standard curve turns Ct into copies per mL, the viral load.<br>" + IMG("ct", 400)),
 # ---------- Proteínas (67–69) ----------
 au("au-western", "In a <b>Western blot</b> of viral proteins probed with the patient's serum, new bands over time show {{c1::seroconversion}}",
    "A-aula", E_, "Western blot com soro do paciente", 69, "lâminas 67–69; Bootcamp: Western analisa proteína", motivacao="m15",
    extra="The serum is the probe because it carries the antibodies being sought: a band appears for each viral protein the patient has antibodies against.<br>Today the HIV confirmatory test is an antibody differentiation immunoassay, but the blot shows what seroconversion looks like.<br>" + IMG("wb-hiv", 360)),
 # ---------- Sincício e ECP por vírus (96–108) ----------
 au("au-polio", "In the practical, <b>small round cells</b> with a pyknotic nucleus and rapid lysis in 2 to 7 days point to {{c1::poliovirus}}",
    "A-aula", F_, "Poliovírus: lise rápida e núcleo picnótico", 96, "lâminas 94–96; apostila UC3 p. 405; monitoria P3", motivacao="m19",
    extra="Pyknosis is a condensed, dark nucleus.<br>The fast lysis of the cell layer separates poliovirus from adenovirus, which detaches slowly in clusters.<br>" + IMG("polio", 300)),
 au("au-adeno", "In the practical, <b>enlarged cells</b> in 'bunches of grapes' with a basophilic nuclear inclusion point to {{c1::adenovirus}}",
    "A-aula", F_, "Adenovírus: cachos de uva e inclusão nuclear basófila", 99, "lâmina 99; apostila UC3 p. 405; monitoria P3", motivacao="m19",
    extra="Virions assemble in the nucleus, so the inclusion is intranuclear.<br>Cells detach slowly, over 4 to 21 days, and some clusters stay unlysed.<br>" + IMG("adeno", 300)),
 au("au-sincicio", "<b>Syncytia</b> formed by fusion of infected cells are common with {{c1::enveloped}} viruses",
    "V-prova", F_, "Sincício: fusão de membranas, vírus envelopados", 103, "lâmina 103; prova 2015 P2 4.3", motivacao="m17",
    extra="The viral fusion protein of the envelope sits on the infected cell surface and fuses it with its neighbors.<br>Fusion also lets the virus pass from one cell to the next."),
 au("au-sinc-comp", ORG("<b>Syncytia</b> in culture have an inclusion in the:<br>- herpesvirus: {{c1::nucleus}}<br>- measles virus: {{c1::cytoplasm}}<br>- vaccinia virus: {{c1::cytoplasm}}"),
    "A-aula", F_, "Sincícios de herpes, sarampo e vaccínia", 107, "lâminas 106–108; apostila UC3 p. 406", motivacao="m18", organizador=True,
    extra="Herpes syncytia are star-shaped, with cytoplasmic bridges and an eosinophilic inclusion with a clear halo.<br>Measles syncytia are giant, with 30 to 100 intact nuclei; vaccinia syncytia are small, with nucleoli visible.<br>" + IMG("herpes", 230) + IMG("sarampo", 230) + IMG("vaccinia", 230)),
]

# ---------- AnKing e acervos (todos os irmãos entram; ordem = lâminas) ----------
CARDS += [
 K(1516931076187, "A-step", B_, "Adenovírus: sorologia ou cultura", 15, "lâmina 15 (cultivo e sorologia como diagnóstico clássico)"),
 K(1468549239653, "A-aula", E_, "Southern blot analisa DNA", 58, "lâmina 58 (hibridização de DNA em membrana)"),
 K(1468549248441, "A-aula", E_, "Northern blot analisa RNA", 58, "lâmina 58 (par do blot de DNA)"),
 K(1468549256100, "R-detalhe", E_, "Southern exige eletroforese", 58, "lâmina 58"),
 K(1467683661152, "R-detalhe", E_, "RNA e proteína não são fragmentados", 58, "Bootcamp blots"),
 K(1467683666150, "R-detalhe", E_, "DNA é fragmentado", 58, "Bootcamp blots"),
 K(1468549213267, "A-aula", E_, "DNA fragmentado; RNA e proteína não", 58, "lâmina 58"),
 K(1468549216900, "R-detalhe", E_, "Ácidos nucleicos têm carga negativa", 58, "lâmina 58 (eletroforese)"),
 K(1468549219948, "R-detalhe", E_, "Proteínas têm carga negativa", 58, "lâmina 58 (eletroforese)"),
 K(1468549222931, "A-aula", E_, "Gel separa por tamanho", 58, "lâmina 58"),
 K(1468549231401, "A-aula", E_, "A sonda define o que se detecta", 58, "lâmina 57–58 (princípio da hibridização)"),
 K(1468549297186, "A-aula", E_, "Sonda de DNA/RNA em Southern e Northern", 58, "lâmina 57–58"),
 K(1468549285757, "A-aula", E_, "Western blot analisa proteína", 68, "lâmina 68"),
 K(1468549288868, "A-aula", E_, "Sonda do Western: anticorpo marcado", 68, "lâmina 68"),
 K(1468605422972, "A-aula", E_, "PCR amplifica um trecho de DNA", 61, "lâmina 61"),
 K(1468605428299, "A-aula", E_, "PCR: desnaturação", 61, "lâmina 61"),
 K(1468605437554, "A-aula", E_, "PCR: anelamento dos primers", 61, "lâmina 61"),
 K(1468605447110, "A-aula", E_, "PCR: extensão pela Taq", 61, "lâmina 61"),
 K(1468605460088, "A-aula", E_, "PCR usa dois primers", 61, "lâmina 61"),
 K(1468605476084, "R-detalhe", E_, "Primer de DNA no PCR", 61, "lâmina 61"),
 K(1468605486456, "R-detalhe", E_, "Primer liga a extremidade 3'", 61, "lâmina 61"),
 K(1468605494779, "R-detalhe", E_, "PCR precisa dos quatro dNTPs", 61, "lâmina 61"),
 K(1506535130975, "A-aula", E_, "Carga viral mede o RNA viral no plasma", 66, "lâmina 66 (PCR em tempo real quantifica)"),
 K(1552864862676, "A-aula", E_, "NAT antes da soroconversão", 69, "lâmina 69 (soroconversão): detectar o vírus antes dos anticorpos"),
 K(1506535107169, "A-aula", E_, "Teste confirmatório do HIV", 69, "lâmina 69 (Western blot do HIV, hoje substituído)"),
 K(1468605640090, "A-aula", D_, "ELISA detecta antígeno ou anticorpo", 50, "lâminas 50–54"),
 K(1468605649044, "A-aula", D_, "ELISA: anticorpo ligado a enzima", 50, "lâminas 50–54"),
 K(1520277897542, "A-aula", D_, "ELISA direto × indireto", 54, "lâmina 54"),
 K(1547906477936, "A-step", E_, "HSV: PCR ou cultura", 74, "lâmina 74 (cultivo gold standard, PCR muito sensível)"),
 K(1502154870583, "A-step", E_, "PCR é padrão-ouro do HSV", 74, "lâmina 74"),
 K(1506298786823, "A-aula", F_, "F de paramixovírus forma células gigantes", 103, "lâmina 103 (fusão de membranas)"),
 K(1506459892639, "A-aula", F_, "A proteína F causa fusão celular", 103, "lâmina 103"),
 K(1506290563519, "R-detalhe", F_, "Tzanck: células gigantes multinucleadas", 104, "lâmina 104 (sincícios de herpes)"),
 K(1506290419188, "R-detalhe", F_, "Tzanck: VZV, HSV e CMV", 104, "lâmina 104"),
 K(1502152318872, "A-aula", F_, "Corpos de Cowdry: inclusão nuclear eosinofílica", 106, "lâmina 106 (herpes)"),
 K(1516475827100, "A-aula", F_, "Inclusão nuclear eosinofílica = herpesvírus", 106, "lâmina 106"),
 K(1502152099123, "R-detalhe", F_, "Cowdry é nuclear", 106, "lâmina 106"),
 K(1506298973285, "A-aula", F_, "Warthin-Finkeldey: sarampo", 107, "lâmina 107 (sincício do sarampo)"),
 K(1506299172244, "A-aula", F_, "Células gigantes do sarampo", 107, "lâmina 107"),
 K(1506299214372, "R-detalhe", F_, "F do sarampo e linfócitos", 107, "lâmina 107"),
 K(1502570605009, "A-aula", F_, "Corpos de Guarnieri: poxvírus", 120, "lâmina 120 (fábricas citoplasmáticas)"),
 K(1516664117965, "R-detalhe", F_, "Arenavírus: aspecto de areia", 120, "lâmina 120 (agregados de ribossomos em vírions)"),
 K(1503861947945, "A-aula", F_, "CMV: olho de coruja", 102, "lâmina 102 (inclusão em glândula salivar)"),
 K(1403141269124, "A-aula", F_, "CMV é o herpesvírus do olho de coruja", 102, "lâmina 102"),
 K(1516475256424, "A-aula", F_, "Negri: citoplasma", 111, "lâmina 111 (raiva)"),
 K(1516474665512, "A-aula", F_, "Raiva se replica nos corpos de Negri", 111, "lâmina 111"),
 K(1516475620459, "A-aula", F_, "Inclusão citoplasmática eosinofílica no neurônio", 111, "lâmina 111"),
 K(1516474771301, "R-detalhe", F_, "Negri: hipocampo e Purkinje", 111, "lâmina 111"),
 K(1385335604751, "A-aula", F_, "Coilócitos: halo perinuclear de HPV", 118, "lâmina 118"),
 K(1394242914870, "A-aula", F_, "Coilócito: núcleo em passa", 118, "lâmina 118"),
 K(1463094113348, "A-aula", F_, "Coilócito na imagem", 118, "lâmina 118"),
]

for _c in CARDS:  # sem <br> solto no fim do verso (conferente de formatação, 28/10)
    if _c["kind"] == "autoral" and _c.get("extra"):
        _c["extra"] = _re.sub(r"(<br>\s*)+$", "", _c["extra"])
ORG_FONTES = {
 "au-grupos": ("fontes/slides.txt", "Diagnóstico clássico ❖Diagnóstico rápido ❖Diagnóstico molecular"),
 "au-cultivo": ("fontes/slides.txt", "Ovos embrionados ▪Cultura de células ▪Animais de laboratório"),
 "au-ecp-lista": ("fontes/slides.txt", "Forma alterada Perda de adesão ao substrato Lise Fusão de membrana (sinsícios) Presença de corpos de inclusão Apoptose"),
 "au-sinc-comp": ("fontes/mat-02-apostila-uc3-efeito-citopatico.txt", "O vírus herpes é característico por ocasionar sincícios com forma estrelada – pontes citoplasmáticas; núcleo com corpúsculo de inclusão eosinófilo, circundado por halo claro. O tempo de incubação do vírus varia de 7 a 21 dias. O vírus vaccínia provoca sincícios pequenos e arredondados"),
}
for c in CARDS:
    if c["key"] in ORG_FONTES:
        c["organizacao_fonte"], c["organizacao_trecho"] = ORG_FONTES[c["key"]]

FONTES = {
 "au-direto": [("lâmina 3", "Métodos: Diretos Indiretos Microscopia Eletrônica Cultivo Análise de Proteínas Análise de Ácidos nucléicos Métodos sorológicos"), ("lâmina 147", "Sorologia: Permite a detecção de anticorpos circulantes contra um antígeno viral (exposição e estado imune).")],
 "au-amostra": [("lâmina 7", "Momento ideal para colheita do material: fase aguda da doença ou pródromo (diagnóstico); fase de convalescença (confirmação); periódico (prognóstico)"), ("prova 2018 P3 1.6, gabarito", "O paciente soroconverteu, ou seja, há uma maior quantidade de anticorpos")],
 "au-grupos": [("lâmina 9", "Métodos laboratoriais: Diagnóstico clássico Diagnóstico rápido Diagnóstico molecular"), ("lâmina 15", "Diagnóstico clássico: Cultivo - Isolamento - Identificação - Sorologia"), ("lâmina 40", "Métodos de diagnóstico rápido: Reações de antígeno-anticorpo; inibição da hemaglutinação; fixação do complemento; ensaio imunoenzimático; aglutinação de partículas de látex"), ("lâmina 56", "Os métodos moleculares analisam as macromoléculas virais: Análise de Ácidos nucléicos. Análise de Proteínas.")],
 "au-cultivo": [("Jawetz cap. 29, p. 416", "Muitos vírus podem crescer em culturas de células ou em ovos férteis em condições estritamente controladas. O crescimento dos vírus em animais ainda é utilizado no isolamento primário de determinados vírus"), ("lâmina 16", "Isolamento: animais de laboratório; ovos embrionados de galinha; alta sensibilidade; única alternativa para alguns vírus; caro - demorado"), ("lâmina 15", "Vantagens: sensibilidade, único método a ser confirmado; Desvantagens: demorado, alguns vírus não são cultiváveis, falso isolamento (vírus facilmente cultiváveis suplantam outros)"), ("lâmina 74", "Cultivo: Representa o gold standard")],
 "au-diluicao": [("lâmina 17", "Tudo começa com a diluição seriada da amostra:")],
 "au-placa-meio": [("lâmina 18", "Meio semissólido. Algumas células são infectadas e produzem novos vírions capazes de infectar células vizinhas. Lise celular e formação da placa de lise."), ("Jawetz cap. 29, p. 417", "recobertas com meio contendo ágar ou carboximetilcelulose, a fim de evitar a propagação do vírus pela cultura")],
 "au-pfu": [("lâmina 21", "Princípio: 1 partícula viral gera uma placa de lise"), ("Jawetz cap. 29, p. 417", "uma placa isolada pode originar-se de uma única partícula viral infecciosa, denominada unidade formadora de placa")],
 "au-placa-limite": [("lâmina 21", "Só funciona para vírus que infectam células que crescem em monocamada e causam lise celular.")],
 "au-foco": [("lâmina 24", "Só funciona para vírus que infectam células que crescem em monocamada e causam transformação celular."), ("lâmina 22, rótulos da figura", "contact-inhibited monolayer of normal cells; multilayer of uninhibited cancer cells")],
 "au-eclipse": [("lâmina 27, setas da figura", "o período de eclipse termina em cerca de 7 h e o de latência em cerca de 10 h após a adsorção, de modo que a latência dura mais que o eclipse"), ("lâmina 26, rótulos da figura", "Adenovirus type 5; Intracellular; Extracellular; Latent period; Eclipse period; Hours after viral adsorption"), ("lâmina 27, rótulos da figura", "LATENT PERIOD; ECLIPSE PERIOD; YIELD (BURST SIZE); EXTRACELLULAR or RELEASED VIRIONS; TOTAL VIRIONS")],
 "au-tcid50": [("lâmina 29", "Existem vírus que não podem ser adaptados aos ensaios de formação de placa ou focos de transformação. No entanto, estes vírus podem produzir um efeito patológico detectável em: Ovos embrionados, Cultura de células, Animais de laboratório"), ("lâmina 37", "Endpoint: Dose infecciosa (ID50), diluição na que 50 % das culturas apresentam efeito citopático; tissue culture infectious dose (TCID50, TCD50)"), ("lâmina 38", "Endpoint: Dose letal (LD50), diluição na que 50 % dos animais morrem.")],
 "au-ecp-def": [("lâmina 32", "Efeito citopático refere-se a alterações degenerativas em células (especialmente em cultura) associadas à multiplicação de certos vírus."), ("lâmina 91", "O efeito citopático não permite a identificação do vírus, mas fornece uma base para um agrupamento preliminar destes.")],
 "au-ecp-lista": [("lâmina 32", "As alterações incluem: Forma alterada, Perda de adesão ao substrato, Lise, Fusão de membrana (sinsícios), Presença de corpos de inclusão, Apoptose")],
 "au-ha": [("lâmina 42", "Ensaio rápido e barato. Permite determinar o título viral."), ("Jawetz cap. 29, p. 417", "As partículas tanto infecciosas quanto não infecciosas apresentam essa reação, de modo que a hemaglutinação mede a quantidade total de vírus presentes.")],
 "au-hi": [("lâmina 46, figura", "Com anticorpo da dengue: a inibição da hemaglutinação pode ser vista como um botão distinto em uma microplaca; sem anticorpo: matriz 3-dimensional de eritrócitos"), ("lâmina 42", "O ensaio de inibição da hemaglutinação permite determinar o tipo de vírus presente"), ("prova 2024 P3 1.6, gabarito", "No teste HI, o soro do paciente é incubado com o vírus e, em seguida, eritrócitos são adicionados à mistura. Se houver anticorpos específicos no soro, eles se ligarão ao vírus e inibirão a hemaglutinação dos eritrócitos.")],
 "au-neutral": [("lâmina 49, rótulos da figura", "Cinética da neutralização do vírus vaccinia: Serum dil 10 20 40 80 160 320; 3 day, 6 day, 9 day, 13 day, 30 day; Pre bleed; Virus input"), ("lâmina 48", "Método de Neutralização de vírus: baseado na presença de anticorpos neutralizantes"), ("lâmina 48, rótulos da figura", "Attachment; Endocytosis; Uncoating; Blocked attachment: steric interference, capsid stabilization, structural changes; Blocked endocytosis?; Blocked uncoating")],
 "au-elisa": [("lâmina 50", "Ensaios baseados em anticorpos (RIA, EIA, ELISA): permitem detectar antígenos virais presentes em amostras (ex. secreções nasais); permitem automação."), ("lâmina 54, rótulos da figura", "HRP-Linked Antibody; Detection Antibody; Target Protein; Capture Antibody; TMB Substrate; Sandwich Elisa")],
 "au-pcr-exp": [("lâmina 61", "Separação das fitas e síntese do primer; Extensão; Amplificação de ácidos nucléicos"), ("lâmina 65, rótulos da figura", "Exponential phase represents the dynamic range of the PCR; Plateau phase; threshold")],
 "au-rt": [("lâmina 74", "Análise de ácidos nucléicos: PCR, RT-PCR, PCR em tempo real. Muito sensíveis."), ("prova 2025 P3 3.3, gabarito", "PCR (mais especificamente RT-PCR) para detecção do RNA viral")],
 "au-taqman": [("lâmina 64, rótulos da figura", "The 5' Nuclease Assay: Reporter dye, Quencher dye; Polymerase collides with TaqMan Probe; Intact Probe, Cleaved Probe")],
 "au-ct": [("lâmina 65, rótulos da figura", "Ct1 Ct2; Exponential phase represents the dynamic range of the PCR; Plateau phase; threshold"), ("lâmina 66", "Amplificação e quantificação de sequências gênicas específicas. Vantagens: rápido, alta sensibilidade, quantifica – medida de carga viral")],
 "au-western": [("lâmina 68", "Gel de Proteínas virais; Membrana NC/NY; Western blot com Soro do paciente"), ("lâmina 69", "Soroconversão de Indivíduo com HIV")],
 "au-polio": [("lâmina 96", "células pequenas, arredondadas; citoplasma eosinófilo; núcleo picnótico; lise rápida do tapete celular; tempo de incubação: de 2 a 7 dias; Poliovírus")],
 "au-adeno": [("lâmina 99", "células arredondadas; aumentadas em tamanho; núcleo alterado; corpúsculo de inclusão nuclear, basófilo; descolamento do tapete; lise celular; formação de cachos de uva sem lise; tempo de incubação: de 4 a 21 dias; Adenovírus")],
 "au-sincicio": [("AnKing 1506298786823", "Paramyxoviruses contain surface F (fusion) proteins that cause respiratory epithelial cells to fuse and form multinucleated giant cells"), ("lâmina 103", "Fusão celular: frequente nos vírus envelopados; formação de sincícios; resultante da fusão das membranas; passagem dos vírus de uma célula a outra; presença ou não de alterações nucleares")],
 "au-sinc-comp": [("lâmina 106", "Herpesvírus: sincícios com forma estrelada – pontes citoplasmáticas; núcleo com corpúsculo de inclusão eosinófilo, circundado por halo claro"), ("lâmina 107", "Sarampo: sincícios gigantes, com 30 a 100 núcleos; núcleos íntegros; corpúsculos de inclusão citoplasmáticos"), ("lâmina 108", "Vaccínia: sincícios pequenos; arredondados; núcleos íntegros com visualização dos nucléolos; corpúsculos de inclusão citoplasmáticos")],
}
for c in CARDS:
    if c["key"] in FONTES:
        c["fontes"] = [{"localizador": a, "trecho": b} for a, b in FONTES[c["key"]]]

finalizar(CARDS, HERE, BUSCA)

VERSO = {
 "ak1516931076187": "Adenovirus grows in culture and gives antibodies in serology, but neither is quick, so molecular tests are often used today.",
 "ak1468549256100": "The gel separates the DNA fragments by size before they are transferred to the membrane and read with the probe.",
 "ak1467683661152": "RNA and proteins are already small and separable, so they run on the gel without being cut.",
 "ak1467683666150": "Genomic DNA is too long to run or transfer, so a restriction enzyme cuts it into fragments first.",
 "ak1468549213267": "Fragmenting DNA is what lets the gel sort it by size; RNA and proteins need no such step.",
 "ak1468549216900": "All nucleic acids carry negatively charged phosphates, so they migrate toward the positive pole of the gel.",
 "ak1468605460088": "One primer anneals to each strand, so together they frame the region that is amplified.",
 "ak1468605486456": "The polymerase can only add nucleotides to a free 3' end, so the primer must anneal with its 3' end pointing at the target.",
 "ak1506459892639": "The F protein sits in the cell membrane and fuses it with neighbors, which is how a syncytium forms.",
 "ak1506290563519": "A Tzanck smear scrapes the base of a vesicle and shows fused giant cells, the syncytia that herpesviruses cause in culture.",
 "ak1516475827100": "Herpesviruses assemble in the nucleus, which is why their inclusions are nuclear (Cowdry bodies).",
 "ak1516475620459": "Rabies replicates in the neuron cytoplasm, so the Negri body is a cytoplasmic inclusion and not a nuclear one.",
 "ak1394242914870": "The wrinkled, raisin-like nucleus sits inside the clear perinuclear halo that makes the koilocyte.",
 "ak1463094113348": "Koilocytes are squamous cells changed by HPV, with a clear halo around a wrinkled nucleus.",
 "ak1468549239653": "The probe, labeled DNA or RNA, pairs with the complementary sequence on the membrane, so the blot shows only the band that matches the probe.",
 "ak1468549248441": "RNA is run directly on the gel, with no fragmentation, and the labeled probe finds the transcript that matches it.",
 "ak1468549231401": "The probe pairs only with the sequence it matches, so the same membrane can be read with different probes.",
 "ak1468605428299": "Heat opens the double helix, so each strand can serve as a template for a primer.",
 "ak1468605437554": "Two primers define the ends of the amplified region, and each anneals to one strand.",
 "ak1468605447110": "Taq polymerase is heat stable, so it survives the denaturation step of every cycle.",
 "ak1468605422972": "Each cycle doubles the number of copies, which is why a few viral genomes become detectable.",
 "ak1506535130975": "Real-time PCR reads the signal while it grows, so the number of cycles to a threshold tells how much virus the sample had.",
 "ak1552864862676": "Antibodies appear days after infection, but the viral genome is already in the blood, so nucleic acid testing finds the virus before serology does.",
 "ak1468605640090": "The antibody is linked to an enzyme, so the color of the substrate shows what was captured.",
 "ak1547906477936": "In the aula, culture is called the gold standard, but PCR is more sensitive and faster, which is why it is preferred for herpes.",
 "ak1506298786823": "The F protein joins the membranes of neighboring cells, which is why the culture shows giant multinucleated cells.",
 "ak1502152318872": "Herpesviruses assemble in the nucleus, so their inclusions are intranuclear and surrounded by a clear halo.",
 "ak1502570605009": "Poxviruses replicate in the cytoplasm in viral factories, so the inclusion is not in the nucleus.",
 "ak1503861947945": "The inclusion is basophilic and intranuclear, which gives the infected cell its owl's eye look.",
 "ak1516475256424": "Negri bodies are cytoplasmic eosinophilic inclusions in neurons, where the rabies virus replicates.",
 "ak1385335604751": "HPV changes the cell so that a clear halo forms around the nucleus, which is why koilocytes mark infection.",
}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"au-sinc-comp": "ganho: o AnKing dá a inclusão de cada vírus isolada (Cowdry, Guarnieri); aqui os três sincícios da aula lado a lado, herpes × sarampo × vaccínia (lâminas 106–108)", "au-elisa": "ganho: o AnKing dá o anticorpo ligado a enzima; aqui a relação do sanduíche: a enzima só liga se o antígeno foi retido pelo anticorpo de captura (lâminas 52–54)", "au-direto": "ganho: o AnKing só diz ELISA direto × indireto; aqui a serologia como método indireto de diagnóstico, que a lâmina 3 e a prova 2025 P3 3.3 pedem"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "mb60-diluicao.png": "lâmina 17: frasco com estoque de vírus e sete diluições 10^-1 a 10^-7, com 0,1 mL de três delas semeado em placas",
 "mb60-placas.png": "lâmina 20: placa de seis poços com placas de lise claras que diminuem com a diluição",
 "mb60-placa-esquema.png": "lâmina 18: infecção, meio semissólido, vizinhas infectadas e placa de lise",
 "mb60-foco.png": "lâmina 22: monocamada de células normais com inibição por contato e multicamada de células transformadas",
 "mb60-curva.png": "lâmina 26: curva do adenovírus 5, intracelular e extracelular, com os períodos de eclipse e de latência marcados",
 "mb60-ha.png": "lâmina 42: placa de hemaglutinação com poços em botão e poços em malha",
 "mb60-hi-placa.png": "lâmina 47: inibição da hemaglutinação com soros anti-H2N2, anti-Hong Kong e anti-England em diluições crescentes",
 "mb60-neutral.png": "lâmina 48: vírus aderindo e entrando, e anticorpos bloqueando adesão, entrada e desnudamento",
 "mb60-elisa.png": "lâmina 54: ELISA em sanduíche com anticorpo de captura, proteína-alvo, anticorpo de detecção com HRP e substrato TMB",
 "mb60-pcr.png": "lâmina 62: ciclos da PCR com separação, hibridização dos primers e síntese",
 "mb60-taqman.png": "lâmina 64: sonda TaqMan com repórter e quencher antes e depois da clivagem pela polimerase",
 "mb60-ct.png": "lâmina 66: curvas de PCR em tempo real por ciclo, com a linha de limiar (threshold) laranja cruzada em ciclos diferentes",
 "mb60-wb-hiv.png": "lâmina 69: Western blot de HIV em dias sucessivos, com bandas que surgem ao longo da soroconversão",
 "mb60-polio.png": "lâmina 100: células pequenas, redondas e rosadas do poliovírus, com núcleo condensado",
 "mb60-adeno.png": "lâmina 100: células aumentadas com núcleo escuro do adenovírus",
 "mb60-herpes.png": "lâmina 106: sincício estrelado do herpes com pontes citoplasmáticas",
 "mb60-sarampo.png": "lâmina 107: sincício gigante do sarampo com muitos núcleos agrupados",
 "mb60-vaccinia.png": "lâmina 108: sincício pequeno e arredondado da vaccínia com nucléolos visíveis",
 "mb60-hsv-tempo.png": "lâmina 101: células epiteliais com HSV-1 a 0, 8, 12 e 24 h, do normal ao efeito citopático",
}
REVISAO = {}
ESCOPO = {"objetivo": "Saber o que cada método de estudo e diagnóstico de vírus mede e por que funciona (cultivo, placa, ponto final, hemaglutinação, neutralização, ELISA, PCR e Ct) e ler o efeito citopático dos vírus do estudo dirigido.",
          "centrais": [
           ["diagnóstico direto × indireto", "au-direto"],
           ["placa de lise", "au-placa-meio", "au-pfu"],
           ["eclipse × latência", "au-eclipse"],
           ["TCID50 e LD50", "au-tcid50"],
           ["hemaglutinação e inibição", "au-ha", "au-hi"],
           ["ELISA", "au-elisa"],
           ["PCR em tempo real e Ct", "au-pcr-exp", "au-ct"],
           ["efeito citopático", "au-ecp-def", "au-sincicio"],
           ["duas amostras e soroconversão", "au-amostra"],
           ["RT-PCR para vírus de RNA", "au-rt"]],
          "exemplos": ["au-polio", "au-adeno", "au-sinc-comp", "au-western"],
          "outras_aulas": ["58 Multiplicação viral", "59 Patogênese da infecção viral", "61 Patologia da infecção viral", "63 Resposta imune a vírus e fungos"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
