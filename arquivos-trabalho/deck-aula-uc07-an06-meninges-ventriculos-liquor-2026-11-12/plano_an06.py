"""AN06 Meninges, ventrículos e líquor — plano na ordem da aula (26 unidades da fala).

Tipos de linha:
  io(nid, ativo, unidade, nome_novo=None)       IO Kenhub migrado da Referência/Reserva para o subdeck (verde)
  sh(nid, unidade)                               nota já viva em outra aula da UC07: só associa (tags), sem mover
  mig(nid, ativo, unidade)                       cópia NEBLI antiga (Reserva) com histórico: migra para o subdeck
  ak(src, ativo, unidade, text, extra)           AnKing traduzido (azul), Extra EN + figura do próprio AnKing
  au(chave, ativo, unidade, text, extra)         autoral (rosa), filho de modelo (REVISAO-AUTORAIS.md)
ativo = dessuspenso (prova OU resumo de veterano); o resto entra suspenso.
"""
S1, S2, S3, S4 = "01 Meninges e seios", "02 Espaços meníngeos", "03 Ventrículos", "04 Líquor"
P = []
io = lambda nid, at, u, sub, nome=None: P.append(dict(t="io", nid=nid, ativo=at, u=u, sub=sub, nome=nome))
sh = lambda nid, u, sub: P.append(dict(t="sh", nid=nid, u=u, sub=sub))
mig = lambda nid, at, u, sub: P.append(dict(t="mig", nid=nid, ativo=at, u=u, sub=sub))
ak = lambda src, at, u, sub, text, extra: P.append(dict(t="ak", src=src, ativo=at, u=u, sub=sub, text=text, extra=extra))
au = lambda k, at, u, sub, text, extra: P.append(dict(t="au", key=k, ativo=at, u=u, sub=sub, text=text, extra=extra))

# ── 01 Meninges e seios (unidades 1–9, 26)
io(1792439719056, False, 1, S1)  # Meninges cranianas: visão geral; cada camada já tem IO próprio
ak(1481771482608, True, 1, S1, "A <b>aracnoide</b> e a <b>pia-máter</b>, juntas, são chamadas de {{c1::leptomeninges}}",
   "They are thin and delicate, in contrast to the thick dura mater, the pachymeninx.")
io(1792572870739, True, 3, S1)  # Dura-máter
io(1792439721823, True, 3, S1, "Camada periosteal")
io(1792439723323, True, 3, S1, "Camada meníngea")
mig(1792588687107, True, 3, S1)  # A dura-máter craniana possui camadas periosteal e meníngea (12 revisões)
au("dura-camadas-seios", True, 4, S1,
   "As camadas periosteal e meníngea da <b>dura-máter</b> ficam aderidas e só se afastam onde formam os {{c1::seios venosos}}",
   "The gap between the two layers is lined by endothelium and carries venous blood from the brain to the internal jugular veins.")
au("dura-cefaleia", True, 26, S1,
   "Como o <b>encéfalo</b> não tem terminações sensitivas, a dor intracraniana vem sobretudo da {{c1::dura-máter}} e dos vasos",
   "The dura is richly innervated, so its stretch or inflammation, as in meningitis or bleeding, causes headache.")
io(1792572870732, True, 5, S1)  # Seio sagital superior
io(1792572870735, True, 5, S1)  # Seio sagital inferior
io(1792572870734, True, 5, S1)  # Seio reto (18 revisões)
io(1792572870733, True, 5, S1)  # Seio transverso
io(1792351073200, True, 5, S1)  # Confluência dos seios
io(1792351074728, True, 5, S1)  # Seio sigmoide
mig(1792351070557, True, 5, S1)  # sagital inferior + veia cerebral magna → reto
ak(1479434794537, True, 5, S1, "O <b>seio reto</b> drena para a {{c1::confluência dos seios}}",
   "The straight sinus runs along the junction of the falx cerebri and the tentorium cerebelli.")
mig(1792351065706, True, 5, S1)  # sagital superior → confluência
ak(1479434775869, True, 5, S1, "A <b>confluência dos seios</b> drena para os seios {{c1::transversos}}",
   "From the confluence, venous blood turns laterally along the attachment of the tentorium.")
ak(1479434780201, True, 5, S1, "Os <b>seios transversos</b> drenam para os seios {{c1::sigmoides}}",
   "Each transverse sinus becomes the S-shaped sigmoid sinus at the petrous temporal bone.")
mig(1792351095459, True, 5, S1)  # sigmoide → forame jugular → jugular interna
io(1792602484570, True, 6, S1)  # Foice do cérebro
sh(1792572870692, 6, S1)  # Tenda do cerebelo (AN03)
au("septos-dura-org", True, 6, S1,
   "<b>Septos da dura-máter</b>:<br><br>- entre os dois hemisférios cerebrais: {{c1::foice do cérebro}}<br>- entre o cérebro e o cerebelo: {{c1::tenda do cerebelo}}<br>- entre os dois hemisférios cerebelares: {{c1::foice do cerebelo}}",
   "They are folds of the meningeal layer that divide the skull into compartments.<br>The tentorium separates the supratentorial from the infratentorial space.")
io(1792572870741, True, 7, S1)  # Aracnoide
io(1792572870742, True, 7, S1)  # Granulações aracnóideas
ak(1479434733210, True, 7, S1, "O líquor do <u>espaço subaracnóideo</u> é reabsorvido pelas {{c1::granulações aracnóideas}}, que drenam para os {{c2::seios venosos}} da dura-máter",
   "The granulations push into the sinus wall, so CSF crosses only a thin barrier into venous blood, in one direction.")
mig(1792351370006, True, 8, S1)  # seio sagital superior = principal retorno do líquor
io(1792439729697, True, 8, S1)  # Trabécula aracnóidea
io(1792572870743, True, 9, S1)  # Pia-máter
au("pia-aracnoide-sulcos", True, 9, S1,
   "Sobre o encéfalo, a {{c1::pia-máter}} desce ao fundo de cada sulco, enquanto a {{c1::aracnoide}} passa por cima dos sulcos como um véu",
   "That gap between them over each sulcus is the subarachnoid space, filled with CSF.")

# ── 02 Espaços meníngeos (unidades 10–16)
au("espacos-org", True, 10, S2,
   "<b>Espaços meníngeos</b>:<br><br>- onde sangra a artéria meníngea média, num trauma do ptério: {{c1::epidural}}<br>- onde sangram as veias-ponte: {{c1::subdural}}<br>- onde corre o líquor: {{c1::subaracnóideo}}",
   "From outside in: epidural lies between bone and dura, subdural between dura and arachnoid, subarachnoid between arachnoid and pia.<br>Epidural anesthesia is given in the same space in the spine.")
sh(1794225824992, 10, S2)  # Espaço epidural (AN03)
ak(1484101533339, True, 10, S2, "O espaço potencial entre a <b>dura-máter e o crânio</b>, com gordura e vasos, é o espaço {{c1::epidural}}",
   "In the skull the dura is stuck to bone, so this space only opens when blood separates them.")
io(1792572870740, True, 10, S2)  # Espaço subdural
mig(1792588686957, True, 10, S2)  # subdural é virtual entre dura e aracnoide (6 revisões)
io(1792446785645, True, 10, S2, "Espaço subaracnóideo")  # Espaço subaracnóideo cerebral (figura do encéfalo)
ak(1484101531365, True, 10, S2, "Qual espaço das <b>meninges</b> contém o <b>líquor</b>?<br><br>{{c1::Subaracnóideo}}",
   "It lies between the arachnoid and the pia, so arteries running there bleed straight into the CSF.")
ak(1481772059536, True, 13, S2, "O hematoma {{c1::extradural}} é o acúmulo de sangue entre a <b>dura-máter</b> e o <b>crânio</b>",
   "The bleeding peels the dura off the bone, which it normally sticks to.")
ak(1481772069303, True, 13, S2, "O <b>hematoma extradural</b> resulta da ruptura da artéria {{c1::meníngea média}}",
   "A fracture at the pterion, where the bone is thin, tears the artery that runs on the inner skull.<br>Arterial pressure makes it grow fast.")
ak(1481772072075, True, 13, S2, "Na TC, o <b>hematoma extradural</b> tem forma de {{c1::lente biconvexa}}",
   "The dura stays fixed at the sutures, so the blood bulges inward between them.")
ak(1481772111648, True, 13, S2, "O <b>hematoma extradural</b> ultrapassa as linhas de sutura?<br><br>{{c1::Não}}",
   "The dura is most firmly attached at the sutures, which limit the spread.")
ak(1481772121906, True, 14, S2, "O hematoma {{c1::subdural}} é o acúmulo de sangue entre a <b>dura-máter</b> e a <b>aracnoide</b>",
   "The blood spreads over the brain surface beneath the dura.")
ak(1481772130053, True, 14, S2, "O <b>hematoma subdural</b> resulta da ruptura das {{c1::veias-ponte}} que cruzam entre a dura e a aracnoide",
   "These veins run from the cortex to the dural sinuses; venous pressure makes the bleed slow.")
ak(1481772147161, True, 14, S2, "O <b>hematoma subdural crônico</b> é mais comum em idosos porque a {{c1::atrofia cerebral}} estira as veias-ponte",
   "A smaller brain pulls away from the dura, so a minor fall can tear the stretched veins.")
ak(1481772158656, True, 14, S2, "Na TC, o <b>hematoma subdural</b> tem forma de {{c1::crescente}}",
   "Not held by the sutures, it spreads along the convexity of the hemisphere.")
ak(1481772164930, True, 14, S2, "O <b>hematoma subdural</b> ultrapassa as linhas de sutura?<br><br>{{c1::Sim}}",
   "Below the dura there is no sutural attachment to stop it.")
ak(1481771990142, True, 16, S2, "A <b>hemorragia subaracnóidea</b> costuma resultar da ruptura de um {{c1::aneurisma sacular}}",
   "These aneurysms sit on the circle of Willis, whose arteries lie in the subarachnoid space, so blood mixes with CSF.")
ak(1481771981110, False, 16, S2, "Qual <u>hemorragia intracraniana</u> se apresenta como a \"<b>pior dor de cabeça da vida</b>\"?<br><br>{{c1::Hemorragia subaracnóidea}}",
   "Blood in the CSF irritates the meninges, which are innervated, giving a sudden severe headache.")

# ── 03 Ventrículos (unidades 17–22)
sh(1792572870704, 17, S3)  # Ventrículo lateral (AN01)
ak(1479434435476, True, 18, S3, "Os ventrículos {{c1::laterais}} têm um <b>corpo</b> e cornos <u>anterior</u>, <u>posterior</u> e <u>inferior</u>",
   "The horns follow the frontal, occipital and temporal lobes as the hemisphere curves in a C during development.")
io(1792439189674, True, 18, S3)  # Corpo do ventrículo lateral
io(1792438782175, True, 18, S3)  # Corno anterior do ventrículo lateral
io(1792438299253, True, 18, S3)  # Corno occipital do ventrículo lateral
io(1792438298027, True, 18, S3)  # Corno temporal do ventrículo lateral
au("ventriculo-lateral-limites", True, 19, S3,
   "Limites do <b>ventrículo lateral</b>:<br><br>- medial, separando-o do outro: {{c1::septo pelúcido}}<br>- teto: {{c1::corpo caloso}}<br>- lateral: {{c1::núcleos da base}}",
   "The septum pellucidum is a thin double sheet between the corpus callosum and the fornix.")
sh(1792345648666, 19, S3)  # Septo pelúcido (AN04)
sh(1792244842792, 20, S3)  # Terceiro ventrículo (AN04)
sh(1792345306369, 20, S3)  # Aderência intertalâmica (AN04)
io(1792348890110, False, 20, S3)  # Recesso supra-óptico
io(1792348892384, False, 20, S3, "Recesso infundibular")  # Recesso infundibular
io(1792440395820, False, 20, S3, "Recesso pineal")  # Recesso pineal
io(1792440394646, False, 20, S3)  # Recesso suprapineal
io(1792344606194, True, 21, S3)  # Quarto ventrículo
mig(1792588687108, True, 21, S3)  # aqueduto conecta III ao IV
io(1792338033014, True, 21, S3, "Aqueduto cerebral")  # Aqueduto mesencefálico
sh(1792696997205, 22, S3)  # trígonos hipoglosso e vago (AN03, reescrito 12/11)

# ── 04 Líquor (unidades 23–25)
io(1792345658073, True, 23, S4)  # Plexo corióideo do ventrículo lateral
io(1792348883408, True, 23, S4)  # Plexo corióideo do terceiro ventrículo
sh(1794225828280, 23, S4)  # líquor produzido pelas células ependimárias do plexo corioide (AN03)
au("liquor-trajeto-org", True, 23, S4,
   "<b>Trajeto do líquor</b>:<br><br>- ventrículo lateral → forame {{c1::interventricular}}<br>- III ventrículo → {{c1::aqueduto cerebral}}<br>- IV ventrículo → aberturas {{c2::laterais}} e {{c2::mediana}}<br>- espaço subaracnóideo → granulações aracnóideas → {{c3::seio sagital superior}}",
   "Most CSF comes from the choroid plexuses of the lateral ventricles.<br>The apertures of the fourth ventricle are the only exit from the ventricles to the subarachnoid space.")
io(1792440398245, True, 23, S4)  # Forame interventricular
mig(1792345658422, True, 23, S4)  # laterais → III pelo forame interventricular
sh(1794225827578, 23, S4)  # aberturas laterais (AN03)
sh(1794225827931, 23, S4)  # abertura mediana (AN03)
io(1792446782817, True, 23, S4, "Abertura mediana")  # Abertura mediana do quarto ventrículo
io(1792446793093, False, 23, S4)  # Cisterna magna
ak(1481857977625, True, 24, S4, "A {{c1::hidrocefalia}} é o aumento do volume de <u>líquor</u> que dilata os ventrículos, com ou sem aumento da pressão intracraniana",
   "CSF keeps being made, so any block or poor absorption makes it pile up in the ventricles.")
ak(1481858037049, True, 24, S4, "A hidrocefalia por <u>bloqueio estrutural</u> do líquor dentro dos ventrículos é a hidrocefalia {{c1::não comunicante (obstrutiva)}}",
   "The block can be at the interventricular foramen, the aqueduct or the apertures of the fourth ventricle.")
au("hidrocefalia-aqueduto", True, 24, S4,
   "Na <b>obstrução do aqueduto cerebral</b>, dilatam os ventrículos {{c1::laterais}} e o {{c1::terceiro}}",
   "Only the cavities upstream of the block fill with CSF; the fourth ventricle lies downstream and stays normal.")
ak(1480550599756, False, 24, S4, "A estenose do <b>aqueduto cerebral</b> é a causa mais comum de {{c1::hidrocefalia}} em recém-nascidos",
   "The aqueduct is the narrowest point of the ventricular system, so a congenital narrowing blocks CSF there.")
