import re
"""Textos da aula 03: frente em português, Extra em inglês (F-20261105-CODEX-01). Extras curtos, frases com porquê, sem travessão nem '- '.
As figuras já presentes no Extra das notas da reserva são preservadas pelo spec (anexadas depois do texto)."""

# Frentes corrigidas de notas da reserva (forma; mesmo alvo)
TEXT_RES = {
 1792328909716: "Os <b>nervos espinais C1 a C7</b> saem {{c1::acima}} da vértebra correspondente",
 1792697132656: '<div data-nebli-organizacao="true"><b>Funículos da medula espinal</b>, pelos sulcos que os limitam:<br>Da <b>fissura mediana anterior</b> ao sulco lateral anterior: funículo {{c1::anterior}}<br>Entre os <b>sulcos laterais</b> anterior e posterior: funículo {{c2::lateral}}<br>Do sulco lateral posterior ao <b>sulco mediano posterior</b>: funículo {{c3::posterior}}</div>',
 1792697443254: '<div data-nebli-organizacao="true"><b>Divisão filogenética do cerebelo</b>:<br><b>Nódulo e flóculo</b>, equilíbrio: {{c1::arquicerebelo}}<br><b>Vérmis</b>, coordenação dos membros: {{c2::paleocerebelo}}<br><b>Hemisférios</b>, movimentos finos: {{c3::neocerebelo}}</div>',
 1792697133929: "Os <b>filamentos radiculares posteriores</b> entram na medula pelo sulco lateral {{c1::posterior}}",
 1792697133727: "Os <b>filamentos radiculares anteriores</b> saem da medula pelo sulco lateral {{c1::anterior}}",
 1792696999381: "Os nervos <b>abducente (VI)</b>, <b>facial (VII)</b> e <b>vestibulococlear (VIII)</b> emergem do sulco {{c1::bulbopontino}}",
 1792697441528: "O maior dos <b>núcleos centrais do cerebelo</b>, mais lateral, é o núcleo {{c1::denteado}}",
 1792697442230: "Os axônios das <b>células de Purkinje</b> terminam nos {{c1::núcleos centrais}} do cerebelo",
}

EXTRA_RES = {
 1792697125350: "Encephalon means everything inside the skull: cerebrum, cerebellum and brainstem. So cerebrum and encephalon are not synonyms.",
 1792697126920: "C1, the atlas, articulates with the occipital bone around the foramen magnum. Above this plane lies the medulla oblongata.",
 1792697127429: "After the fourth month the vertebral column grows faster than the cord. The segments keep their names but rise above the vertebrae of the same number.",
 1792697127282: "The cord ends as the conus medullaris at about L1–L2 in adults. Below it the canal holds only roots.",
 1792697127781: "Below L2 there is no cord to injure. The cauda equina roots float in CSF and slide away from the needle.",
 1792697127930: "In cross section the cord is oval: wider from side to side than from front to back.",
 1792697128479: "More neurons and thicker roots serve the limbs, so the cord swells where the brachial and lumbosacral plexuses arise. The thoracic cord supplies only the trunk wall and has no enlargement.",
 1792697129730: "Horn is the cross-section view; column is the same gray matter followed along the length of the cord.",
 1792697130730: "Lateral horn neurons are sympathetic preganglionic cells, present only from T1 to L2.",
 1792697131506: "The anterior median fissure is deep enough to be called a fissure; the posterior median sulcus is shallow. The dorsal root ganglion also marks the posterior side.",
 1792697132505: "It separates the gracile from the cuneate fasciculus, which exists only from the upper thoracic segments upward. The lecture and Machado simplify it as cervical.",
 1792697132656: "Each funiculus is a region of white matter bounded by sulci. Ascending and descending tracts run inside them.",
 1792697133330: "The cuneate fasciculus carries the upper limb, so it appears only above about T6. The gracile fasciculus, medial, carries the lower limb.",
 1792697134942: "The cell body sits midway, outside the CNS, so the dorsal root ganglion is sensory. The signal passes from the peripheral to the central axon.",
 1792697136054: "The intervertebral foramen forms only where two vertebrae meet. In neurology it is also called the conjugate foramen.",
 1792697134528: "The dorsal root ganglion holds the sensory cell bodies, so only the posterior root has a ganglion.",
 1792697133929: "Afferent fibers enter through the posterolateral sulcus and reach the dorsal horn.",
 1792697133727: "Efferent axons leave the ventral horn through the anterolateral sulcus to form the ventral root.",
 1792588686958: "Ventral root fibers start in somatic motor neurons of the ventral horn and, from T1 to L2, in sympathetic neurons of the lateral horn.",
 1792697135096: "Afferent through the dorsal root, synapse in the cord, motor neuron to the muscle. Only afterwards does the signal reach the brain and pain becomes conscious.",
 1792697135505: "Outside the foramen sensory and motor fibers share one sheath, so every spinal nerve is mixed.",
 1792588686955: "Eight cervical nerves for seven cervical vertebrae: C1 exits above the atlas and C8 below C7.",
 1792328909716: "C1 leaves between the occipital bone and the atlas, so each cervical nerve sits above its vertebra. C8 corrects the count by leaving below C7.",
 1792697136205: "Below C8 the rule flips: every nerve exits below the vertebra of the same number.",
 1792697136408: "There is no C8 vertebra; C8 uses the foramen between C7 and T1.",
 1792697136604: "From T1 down, each nerve takes the intervertebral foramen below its own vertebra.",
 1792697126655: "Removing the laminae opens the vertebral canal from behind and exposes the whole cord, as in the lecture specimens.",
 1792697137127: "Each root keeps its foramen, which moved down as the column grew. The lower the segment, the longer and more oblique the root.",
 1792697127626: "Cauda equina means horse tail: the bundle of lumbar, sacral and coccygeal roots below the conus.",
 1792697136754: "A T5 fracture threatens segment T7, because the cord grew less and sits higher than its vertebrae.",
 1792697136972: "This is the end of the cord. Below L2 only roots remain, so a lesion there damages the cauda equina, not the cord.",
 1792696993702: "Nuclei hold cranial nerve and relay neurons; fasciculi are the pathways crossing the brainstem.",
 1792696993857: "Below the foramen magnum begins the spinal cord; the pontomedullary sulcus separates the medulla from the pons.",
 1792696994405: "They lie beside the anterior median fissure, so finding the fissure finds the pyramids.",
 1792696994059: "Each pyramid is a bulge made by the corticospinal tract on the ventral medulla.",
 1792696995582: "The olive is the surface bulge of the inferior olivary nucleus, between the anterolateral and posterolateral sulci.",
 1792696995730: "The olive lies between the two sulci and separates the hypoglossal from the other bulbar nerves.",
 1792696995880: "The fasciculi continue from the cervical cord: gracile medial, cuneate lateral.",
 1792588686978: "The gracile tubercle marks the gracile nucleus, where the gracile fasciculus ends.",
 1792696996284: "Each tubercle is raised by the nucleus where its fasciculus ends.",
 1792696996431: "The opening of the fourth ventricle pushes the fasciculi apart; they continue toward the cerebellum as the inferior cerebellar peduncle.",
 1792696998605: "The pons lies between medulla and midbrain, in front of the cerebellum.",
 1792696998973: "These transverse fibers carry information from the pons into the cerebellum.",
 1792696996582: "The cavity is full of CSF. To see the dorsal brainstem the cerebellum must be removed.",
 1792696997355: "All CNS cavities are continuous, so CSF flows from the third ventricle through the aqueduct into the fourth.",
 1792696998455: "Choroid plexus made of this tissue produces CSF in the fourth ventricle and in the other ventricles.",
 1792696996782: "The diamond-shaped floor is formed by the dorsal pons and the open part of the medulla.",
 1792696997205: "That is why the bulbar nerves IX to XII emerge from the medulla while many of their cell bodies lie under the ventricle floor.",
 1792588686973: "The oculomotor nerve emerges into this fossa from the medial side of each peduncle.",
 1792696999733: "The peduncles are large fiber bundles that make up most of the midbrain.",
 1792696999531: "The aqueduct joins the third and fourth ventricles; most of the midbrain is formed by the cerebral peduncles.",
 1792697000282: "Each brainstem segment has its own cerebellar peduncle, which is how the lecture links them.",
 1792696999879: "Different structures with different connections: the cerebral peduncle belongs to the midbrain, cerebellar peduncles reach the cerebellum.",
 1792697000580: "On the surface the lateral sulcus of the midbrain marks the limit between tegmentum and base.",
 1792697001530: "Colliculi are rounded bulges of the tectum: superior for vision, inferior for hearing.",
 1792697001679: "Two pathways: visual through superior colliculus and lateral geniculate, auditory through inferior colliculus and medial geniculate.",
 1792697321526: "So each cranial nerve is learned by what it carries: origin, skull exit and function.",
 1792697321676: "The other ten emerge from the brainstem, which is why the brainstem lecture comes before the cranial nerves.",
 1792341123161: "It emerges below the inferior colliculi and wraps around the midbrain. It is thin and easily torn in head trauma.",
 1792339386764: "A fracture of the cribriform plate tears these filaments and causes anosmia.",
 1792588686995: "The optic nerve is purely sensory, carrying retinal axons.",
 1792697322628: "The two optic nerves meet at the optic chiasm, where nasal retinal fibers cross.",
 1792697323579: "It innervates most extraocular muscles and the pupillary sphincter.",
 1792697324079: "It also enters the orbit through the superior orbital fissure.",
 1792697324279: "The lateral rectus abducts the eye, which gives the nerve its name.",
 1792697323229: "That is why the lecture groups III, IV and VI: three nerves move the eye.",
 1792341128809: "V1 is sensory and travels with the three motor nerves of the eye.",
 1792697324829: "It is a pontine nerve, not one of the pontomedullary sulcus.",
 1792697325031: "It is the trigeminal equivalent of a dorsal root ganglion.",
 1792697325178: "Three branches, three skull exits.",
 1792697326126: "V1 and V2 give sensation to the upper two thirds of the face, including the eyeball. Only V3 carries motor fibers.",
 1792697326279: "Mastication muscles return in head topographic anatomy; here it is enough that they depend on the trigeminal.",
 1792697326779: "Taste fibers travel in the nervus intermedius, the sensory root of the facial nerve.",
 1792697326995: "The inner ear sits inside the temporal bone, so CN VIII is the only cranial nerve that never leaves the skull.",
 1792697327554: "It is purely sensory: vestibular part for balance, cochlear part for hearing.",
 1792697326430: "VI is the most medial; VIII lies next to the flocculus of the cerebellum.",
 1792696999381: "Three nerves share this sulcus between pons and medulla.",
 1792341677361: "The anterior two thirds get taste from the facial nerve; the posterior third from the glossopharyngeal.",
 1792697327853: "The oropharynx includes the tonsils, the posterior pharyngeal wall and the base of the tongue.",
 1792588686999: "IX, X and XI leave together through the jugular foramen with the internal jugular vein.",
 1792697328203: "Vagus means wandering: it reaches the thorax and abdomen and has the widest distribution of all cranial nerves.",
 1792697328407: "The vagus lies between the internal jugular vein, lateral, and the common carotid artery, medial.",
 1792697328803: "Its spinal root ascends through the foramen magnum and leaves through the jugular foramen.",
 1792697329229: "It leaves the skull through its own canal, the hypoglossal canal.",
 1792697329429: "It is purely motor to the tongue muscles.",
 1792343754853: "The hypoglossal is the only bulbar nerve that does not use the jugular foramen.",
 1792697439601: "Raised pressure above the tentorium pushes the cerebellum down against the brainstem and the foramen magnum.",
 1792697439955: "The vermis is midline; each hemisphere is lateral.",
 1792697440153: "Folia are thin parallel folds that enlarge the cortical surface.",
 1792697440304: "Lobules have no clear isolated function; the lecture highlights the flocculus, tonsil and nodule.",
 1792697440914: "It sits just above the foramen magnum, against the dorsal medulla.",
 1792697441128: "The herniated tonsils compress the medulla and its respiratory centers, so raised pressure can cause respiratory arrest.",
 1792697439755: "Like the cerebrum, it also keeps nuclei of neurons inside the white matter.",
 1792697441528: "From lateral to medial: dentate, emboliform, globose and fastigial.",
 1792697442230: "Purkinje cells are the output of the cerebellar cortex; the central nuclei relay it out of the cerebellum.",
 1792697443095: "The vermis coordinates the trunk, so alcohol causes a wide-based unsteady gait.",
 1792697442429: "The lecture names them as fibers reaching the cortical layers; the details come in physiology.",
 1792697443254: "Each stage added a capacity; in humans the neocerebellum allows fine finger movements.",
 1792697443655: "It is separated from the body of the cerebellum by the posterolateral fissure.",
 1792697443853: "It receives vestibular input, which explains its role in balance and eye movements.",
 1792697444056: "Medial structures control axial and proximal muscles; lateral hemispheres control distal limbs.",
 1792697444204: "Lesions of the neocerebellum may impair some of these functions.",
 1792697137330: "Two posterior fasciculi, large ventral horn, no lateral horn: cervical enlargement.",
 1792697137532: "Only the gracile fasciculus, lateral horn present, small ventral horn: thoracic cord.",
 1792697137729: "Only the gracile fasciculus, large ventral horn, no lateral horn: lumbar enlargement.",
 1792697137929: "Small section with much gray matter for little white matter: sacral cord.",
}

# Nomes de identificação alinhados à aula e ao Machado (F-20261022-CLAUDE-10): renomear(reserva IO)
RENOMEAR = {
 1792697131903: "Sulco lateral anterior da medula espinal",
 1792697132103: "Sulco lateral posterior da medula espinal",
 1792572870655: "Oliva",
 1792697322029: "Lâmina crivosa do etmoide",
 1792572870690: "Vérmis",
 1792697443456: "Nódulo do vérmis",
 1792697440505: "Flóculo",
 1792696998307: "Plexo corioide do quarto ventrículo",
 1792696997757: "Recesso lateral do quarto ventrículo",
}

# AnKing traduzido: (frente PT, Extra EN)
AK = {
 1479515762039: ("O <b>filamento terminal</b>, extensão da {{c1::pia-máter}}, ancora a medula ao fim da coluna vertebral",
                 "It starts at the tip of the conus medullaris, pierces the dural sac and attaches to the coccyx."),
 1479515702236: ("A <b>punção lombar</b> costuma ser feita entre as vértebras {{c1::L3}} e {{c1::L5}}",
                 "Below the conus at L1–L2 only the cauda equina remains, so the needle reaches CSF without touching the cord."),
 1479515699774: ("No adulto, o <b>espaço subaracnóideo</b> da medula estende-se até a vértebra {{c1::S2}}",
                 "The dural sac ends at S2 while the cord ends at L2, so between them lies a CSF cistern with only roots."),
 1481771580567: ("Na <b>punção lombar</b>, a camada mais profunda atravessada pela agulha é a {{c1::aracnoide}}",
                 "The needle crosses dura and arachnoid to reach CSF in the subarachnoid space; the pia stays on the roots."),
 1480874777552: ("A <b>substância negra</b> é escura porque seus neurônios contêm {{c1::melanina}}",
                 "It separates the tegmentum from the base of the cerebral peduncle in a midbrain section."),
 1480612607294: ("Os <b>colículos inferiores</b> do mesencéfalo são estruturas da via {{c1::auditiva}}",
                 "They relay to the medial geniculate body of the thalamus."),
 1480612601015: ("Os <b>colículos superiores</b> dirigem os movimentos dos {{c1::olhos}} para estímulos de interesse",
                 "They belong to the visual system and connect with the lateral geniculate body."),
 1479434717992: ("O líquor do <b>quarto ventrículo</b> passa ao espaço subaracnóideo pelas aberturas {{c1::laterais}} (de Luschka)",
                 "The lateral apertures open at the ends of the lateral recesses, near the flocculus."),
 1479434723967: ("O líquor do <b>quarto ventrículo</b> também passa ao espaço subaracnóideo pela abertura {{c1::mediana}} (de Magendie)",
                 "The median aperture lies in the caudal roof of the fourth ventricle."),
 1479434728325: ("O <b>líquor</b> é produzido pelas células ependimárias do {{c1::plexo corioide}}",
                 "Choroid plexus is tela choroidea, ependyma joined to pia mater, projecting into the ventricles."),
 1481562805770: ("O <b>trauma de crânio</b> que fratura a {{c1::lâmina crivosa}} do etmoide costuma causar perda do olfato",
                 "Olfactory filaments cross the cribriform plate to reach the olfactory bulb and are torn by the fracture."),
 1480640013971: ("A lesão do <b>nervo oculomotor (III)</b> causa ptose e olho voltado para {{c1::baixo e para fora}}",
                 "Only the lateral rectus (VI) and superior oblique (IV) still act, so the eye rests down and out."),
 1480639952141: ("O <b>nervo oculomotor (III)</b> também é responsável pela {{c1::constrição}} da pupila",
                 "Its parasympathetic fibers reach the pupillary sphincter through the ciliary ganglion."),
 1480640109659: ("O <b>nervo troclear (IV)</b> move o olho inervando o músculo {{c1::oblíquo superior}}",
                 "The superior oblique depresses the eye when it is turned inward."),
 1480640154825: ("A lesão de qual nervo craniano dificulta <b>descer escadas</b>? {{c1::Troclear (IV)}}",
                 "Without the superior oblique the patient cannot look down and in, which is the gaze used to see the steps."),
 1480640200555: ("A lesão do <b>nervo abducente (VI)</b> deixa o olho desviado {{c1::medialmente}} e sem abdução",
                 "The unopposed medial rectus pulls the eye inward."),
 1480876308017: ("A lesão do <b>neurônio motor inferior do facial</b> paralisa os músculos da mímica superiores e inferiores do lado {{c1::ipsilateral}}",
                 "The whole hemiface is affected because the lesion is in the nerve itself, after the nucleus."),
 1480640560023: ("Na lesão do <b>nervo vago (X)</b>, a úvula desvia para o lado {{c1::oposto}} à lesão",
                 "The intact side contracts unopposed and pulls the uvula toward itself."),
 1496184402000: ("O <b>trapézio</b>, que abduz o braço acima de 90°, é inervado pelo nervo {{c1::acessório (XI)}}",
                 "The accessory nerve also supplies the sternocleidomastoid."),
 1480640623645: ("Na lesão do <b>hipoglosso (XII)</b>, a língua protraída desvia para o lado {{c1::da lesão}}",
                 "The healthy genioglossus pushes the tongue toward the paralysed side."),
 1483845227374: ("Qual abertura óssea a seta indica? {{c1::Meato acústico interno}}",
                 "CN VII and VIII enter it together; VIII never leaves the skull."),
 1481130979826: ("Os únicos axônios que saem do <b>córtex cerebelar</b> são os das células de {{c1::Purkinje}}",
                 "They end in the central nuclei, which send the cerebellar output."),
 1481130912069: ("Os <b>hemisférios laterais</b> do cerebelo participam do {{c1::planejamento}} motor",
                 "They belong to the neocerebellum, the newest part in phylogeny."),
 1481130879365: ("A parte do encéfalo que <b>afina o movimento</b> e ajuda na coordenação e no equilíbrio é o {{c1::cerebelo}}",
                 "It also maintains muscle tone and takes part in motor learning."),
 1473457167822: ("A <b>respiração involuntária</b> é controlada pelo bulbo e pela {{c1::ponte}} do tronco encefálico",
                 "That is why tonsillar herniation compressing the medulla can stop breathing."),
 1480875045051: ("No assoalho do IV ventrículo, as fibras do <b>nervo facial</b> contornam o núcleo do {{c1::abducente}}, formando o colículo facial",
                 "This loop is the internal genu of the facial nerve, so a lesion there can affect VI and VII together."),
}

# Autorais (lacuna provada; cada um moldado num exemplar aprovado)
AU = {
 "raqui-x-epidural": ("Na <b>raquianestesia</b> o anestésico vai ao espaço {{c1::subaracnóideo}}; na <b>anestesia peridural</b>, ao espaço {{c1::epidural}}",
                      "Spinal: the needle crosses dura and arachnoid and CSF drips back.<br>Epidural: it stops after the ligamentum flavum and the drug spreads to the roots at the intervertebral foramina."),
 "nc-nomes-1-6": ('<div data-nebli-organizacao="true"><b>Nervos cranianos</b>, do I ao VI:<br>I: {{c1::olfatório}}<br>II: {{c1::óptico}}<br>III: {{c1::oculomotor}}<br>IV: {{c1::troclear}}<br>V: {{c1::trigêmeo}}<br>VI: {{c1::abducente}}</div>',
                  "Numbered in craniocaudal order of their origin on the brain."),
 "nc-nomes-7-12": ('<div data-nebli-organizacao="true"><b>Nervos cranianos</b>, do VII ao XII:<br>VII: {{c1::facial}}<br>VIII: {{c1::vestibulococlear}}<br>IX: {{c1::glossofaríngeo}}<br>X: {{c1::vago}}<br>XI: {{c1::acessório}}<br>XII: {{c1::hipoglosso}}</div>',
                   "VII and VIII leave at the pontomedullary sulcus; IX to XII leave the medulla."),
 "origem-aparente-org": ('<div data-nebli-organizacao="true"><b>Origem aparente no tronco encefálico</b>:<br><b>Mesencéfalo</b>: nervos {{c1::III e IV}}<br><b>Ponte</b>: nervo {{c1::V}}<br><b>Sulco bulbopontino</b>: nervos {{c1::VI, VII, VIII}}<br><b>Bulbo</b>: nervos {{c1::IX a XII}}</div>',
                         "I and II do not arise from the brainstem: telencephalon and diencephalon.<br>IV is the only nerve that emerges dorsally."),
 "olho-musculos-org": ('<div data-nebli-organizacao="true"><b>Músculos extrínsecos do olho</b> por nervo:<br><b>Reto lateral</b>: nervo {{c1::abducente}}<br><b>Oblíquo superior</b>: nervo {{c1::troclear}}<br><b>Demais músculos</b> e elevador da pálpebra: nervo {{c1::oculomotor}}</div>',
                       "Lesions follow the same map: III down and out with ptosis, IV trouble looking down and in, VI eye turned inward."),
 "lingua-org": ('<div data-nebli-organizacao="true"><b>Inervação da língua</b>:<br><b>Sensibilidade geral</b> dos 2/3 anteriores: {{c1::trigêmeo}}<br><b>Gustação</b> dos 2/3 anteriores: {{c1::facial}}<br><b>Sensibilidade e gustação</b> do 1/3 posterior: {{c1::glossofaríngeo}}<br><b>Motricidade</b>: {{c1::hipoglosso}}</div>',
                "Only three nerves reach the tongue: facial taste fibers travel in the lingual branch of V3 through the chorda tympani."),
}
AU_FONTE = {
 "raqui-x-epidural": "Machado cap4 §7.2 (anestesias raquidianas e epidurais); T1 Jacomo min 23 ('raque peridural… abaixo de L2'); monitoria 2 p4 (espaços).",
 "nc-nomes-1-6": "T3 nervos cranianos min 04–20 (tabela nome/número/origem/saída/função); apostila-guia Aula 3 tabela.",
 "nc-nomes-7-12": "T3 nervos cranianos min 13–20; apostila-guia Aula 3 tabela.",
 "origem-aparente-org": "T3 min 02–20 e T2 min 04; apostila-guia Aula 3 cap2; Machado Tabela 11.1.",
 "olho-musculos-org": "T3 min 06–10 ('três nervos… músculos extrínsecos da órbita'); Machado cap11 §3.3.",
 "lingua-org": "T3 min 12–20 (V3 sensibilidade, VII gustação, IX gustação 1/3 posterior, XII língua); Machado cap11 §4 (inervação da língua).",
}

# Irmãos preservados (mesmos índices do AnKing original; alternativas retiradas do cloze, F-20261101 anti Q6B)
AK.update({
 1479434717992: ("O líquor do <b>quarto ventrículo</b> passa ao {{c1::espaço subaracnóideo}} pelas aberturas <u>laterais</u>, os {{c2::forames de Luschka}}",
                 "The lateral apertures open at the ends of the lateral recesses, near the flocculus."),
 1479434723967: ("O líquor do <b>quarto ventrículo</b> passa ao {{c1::espaço subaracnóideo}} pela abertura <u>mediana</u>, o {{c2::forame de Magendie}}",
                 "The median aperture lies in the caudal roof of the fourth ventricle."),
 1480875045051: ("Ao sair de seu núcleo, o <b>nervo facial</b> contorna o núcleo do {{c1::abducente}}, formando o {{c2::joelho interno}} do facial",
                 "This loop raises the facial colliculus on the floor of the fourth ventricle, so a lesion there can affect VI and VII together."),
 1480640013971: ("A lesão do <b>nervo {{c2::oculomotor (III)}}</b> causa <b>ptose</b> e olhar para {{c1::baixo}} e para {{c1::fora}}",
                 "Only the lateral rectus (VI) and superior oblique (IV) still act, so the eye rests down and out."),
 1480640109659: ("O <b>nervo {{c2::troclear (IV)}}</b> move o olho inervando o músculo {{c1::oblíquo superior}}",
                 "The superior oblique depresses the eye when it is turned inward."),
 1480640200555: ("A lesão do <b>nervo craniano {{c2::VI}}</b> deixa o olho em repouso desviado medialmente, sem {{c1::abdução}}",
                 "The unopposed medial rectus pulls the eye inward."),
 1480876308017: ("A lesão do <b>neurônio motor {{c3::inferior}}</b> do facial paralisa os músculos da mímica {{c1::superiores e inferiores}} do lado {{c2::ipsilateral}}",
                 "The whole hemiface is affected because the lesion is in the nerve itself, after the nucleus."),
 1480640560023: ("Na lesão do <b>nervo {{c2::vago (X)}}</b>, a <b>úvula</b> desvia para o lado {{c1::oposto}} ao da lesão",
                 "The intact side contracts unopposed and pulls the uvula toward itself."),
 1496184402000: ("O {{c1::trapézio}} <u>abduz</u> o braço acima de {{c2::90}}° e é inervado pelo nervo {{c3::acessório (XI)}}",
                 "The accessory nerve also supplies the sternocleidomastoid."),
 1480640623645: ("Na lesão do <b>nervo {{c2::hipoglosso (XII)}}</b>, a língua protraída desvia para o lado {{c1::da lesão}}",
                 "The healthy genioglossus pushes the tongue toward the paralysed side."),
})

# F-20261108-CODEX-01: organizador sem inicial e com linha vazia entre título e itens; linhas independentes com índices próprios
AU.update({
 "origem-aparente-org": ('<div data-nebli-organizacao="true"><b>Origem aparente no tronco encefálico</b>:<br><br><b>Mesencéfalo</b>: nervos {{c1::III e IV}}<br><b>Ponte</b>: nervo {{c2::V}}<br><b>Sulco bulbopontino</b>: nervos {{c3::VI, VII, VIII}}<br><b>Bulbo</b>: nervos {{c4::IX a XII}}</div>',
                         "I and II do not arise from the brainstem: telencephalon and diencephalon.<br>IV is the only nerve that emerges dorsally."),
 "lingua-org": ('<div data-nebli-organizacao="true"><b>Inervação da língua</b>:<br><br><b>Sensibilidade geral</b> dos 2/3 anteriores: {{c1::trigêmeo}}<br><b>Gustação</b> dos 2/3 anteriores: {{c2::facial}}<br><b>Sensibilidade e gustação</b> do 1/3 posterior: {{c3::glossofaríngeo}}<br><b>Motricidade</b>: {{c4::hipoglosso}}</div>',
                "Only three nerves reach the tongue: facial taste fibers travel with the lingual branch of V3 through the chorda tympani."),
 "nc-nomes-1-6": ('<div data-nebli-organizacao="true"><b>Nervos cranianos</b>, do I ao VI:<br><br>I: {{c1::olfatório}}<br>II: {{c1::óptico}}<br>III: {{c1::oculomotor}}<br>IV: {{c1::troclear}}<br>V: {{c1::trigêmeo}}<br>VI: {{c1::abducente}}</div>',
                  "Numbered in craniocaudal order of their origin on the brain."),
 "nc-nomes-7-12": ('<div data-nebli-organizacao="true"><b>Nervos cranianos</b>, do VII ao XII:<br><br>VII: {{c1::facial}}<br>VIII: {{c1::vestibulococlear}}<br>IX: {{c1::glossofaríngeo}}<br>X: {{c1::vago}}<br>XI: {{c1::acessório}}<br>XII: {{c1::hipoglosso}}</div>',
                   "VII and VIII leave at the pontomedullary sulcus; IX to XII leave the medulla."),
 "olho-musculos-org": ('<div data-nebli-organizacao="true"><b>Músculos extrínsecos do olho</b> por nervo:<br><br><b>Reto lateral</b>: nervo {{c1::abducente}}<br><b>Oblíquo superior</b>: nervo {{c1::troclear}}<br><b>Demais músculos</b> e elevador da pálpebra: nervo {{c1::oculomotor}}</div>',
                       "Lesions follow the same map: III down and out with ptosis, IV trouble looking down and in, VI eye turned inward."),
})
for _n in (1792697132656, 1792697443254):
    TEXT_RES[_n] = TEXT_RES[_n].replace("</b>, pelos sulcos que os limitam:<br>", "</b>, pelos sulcos que os limitam:<br><br>").replace("cerebelo</b>:<br>", "cerebelo</b>:<br><br>")
AK[1481131279871] = ("Lesões do <b>vérmis</b> {{c2::anterior}} do cerebelo costumam resultar de degeneração por {{c3::álcool}} e causam ataxia de {{c1::marcha}}",
                     "Alcohol damages Purkinje cells; the vermis coordinates the trunk, so the gait becomes wide-based and unsteady.")
# Notas de texto do Kenhub (Referência Externa) copiadas como estão na frente, com Extra em inglês
KH_TXT = {
 1792329458020: "Epidural anesthetic is placed here and spreads to the roots at the intervertebral foramina.",
 1792329457242: "Lumbar puncture collects CSF from this space; spinal anesthesia is injected into it.",
 1792446939721: "Both come from the vertebral arteries and are reinforced along the cord by radicular and segmental medullary arteries.",
 1792446940670: "It runs in the anterior median fissure; the posterior spinal arteries supply the posterior third and the dorsal columns.",
 1792344636511: "The primary fissure separates anterior and posterior lobes; the posterolateral fissure separates the flocculonodular lobe, which controls balance.",
}

# índice único nos organizadores (gate v8: conjunto recuperado junto)
AU["origem-aparente-org"] = (AU["origem-aparente-org"][0].replace("{{c2::", "{{c1::").replace("{{c3::", "{{c1::").replace("{{c4::", "{{c1::"), AU["origem-aparente-org"][1])
AU["lingua-org"] = (AU["lingua-org"][0].replace("{{c2::", "{{c1::").replace("{{c3::", "{{c1::").replace("{{c4::", "{{c1::"), AU["lingua-org"][1])
# conexões medula → bulbo e gânglio espinal → gânglio trigeminal (Machado)
AU["bulbo-area-lateral"] = ("No <b>bulbo</b>, a área entre os sulcos lateral anterior e lateral posterior continua o funículo {{c1::lateral}} da medula",
                            "The medullary sulci continue those of the cord, so its anterior, lateral and posterior areas continue the three funiculi.<br>The olive bulges inside this lateral area.")
AU["trigeminal-pseudounipolar"] = ("Como no gânglio espinal, os neurônios sensitivos do <b>gânglio trigeminal</b> são {{c1::pseudounipolares}}",
                                   "Their peripheral processes form V1, V2 and V3; their central processes enter the pons as the sensory root.")
AU_FONTE["bulbo-area-lateral"] = "Machado cap5 §2 ('sulcos delimitam as áreas anterior, lateral e posterior do bulbo... continuação direta dos funículos da medula'); T2 min 09–11 (sulcos laterais e olivas)."
AU_FONTE["trigeminal-pseudounipolar"] = "Machado cap11 §3.4 (raiz sensitiva = prolongamentos centrais dos neurônios do gânglio trigeminal; periféricos formam V1–V3); T1 min 56–63 (pseudounipolar e gânglio sensitivo); apostila Aula 3 (gânglio trigeminal)."

AU["bulbo-area-lateral"] = ("A <b>área do bulbo onde fica a oliva</b>, entre os dois sulcos que a margeiam, continua o funículo {{c1::lateral}} da medula",
                            "The medullary sulci continue those of the cord, so the anterior, lateral and posterior areas of the medulla continue the three funiculi.")
AU_FONTE["bulbo-area-lateral"] = "T2 tronco min 09–11 (sulcos laterais e olivas); Machado cap5 §2 (áreas do bulbo continuam os funículos da medula)."
AU_FONTE["trigeminal-pseudounipolar"] = "T1 medula min 56–63 (pseudounipolar e gânglio sensitivo); T3 min 10–13 (trigêmeo sensitivo); Machado cap11 §3.4 (gânglio trigeminal)."

# lint: sem numerais romanos soltos; negrito no critério de cada linha; sem ';'
AU["nc-nomes-1-6"] = ('<div data-nebli-organizacao="true"><b>Nervos cranianos</b>, do primeiro ao sexto par:<br><br><b>1º par</b>: {{c1::olfatório}}<br><b>2º par</b>: {{c1::óptico}}<br><b>3º par</b>: {{c1::oculomotor}}<br><b>4º par</b>: {{c1::troclear}}<br><b>5º par</b>: {{c1::trigêmeo}}<br><b>6º par</b>: {{c1::abducente}}</div>',
                      "Numbered in craniocaudal order of their origin on the brain.")
AU["nc-nomes-7-12"] = ('<div data-nebli-organizacao="true"><b>Nervos cranianos</b>, do sétimo ao décimo segundo par:<br><br><b>7º par</b>: {{c1::facial}}<br><b>8º par</b>: {{c1::vestibulococlear}}<br><b>9º par</b>: {{c1::glossofaríngeo}}<br><b>10º par</b>: {{c1::vago}}<br><b>11º par</b>: {{c1::acessório}}<br><b>12º par</b>: {{c1::hipoglosso}}</div>',
                       "The 7th and 8th leave at the pontomedullary sulcus; the 9th to 12th leave the medulla.")
AU["origem-aparente-org"] = ('<div data-nebli-organizacao="true"><b>Origem aparente dos nervos cranianos</b>:<br><br><b>Mesencéfalo</b>: pares {{c1::3º e 4º}}<br><b>Ponte</b>: par {{c1::5º}}<br><b>Sulco bulbopontino</b>: pares {{c1::6º ao 8º}}<br><b>Bulbo</b>: pares {{c1::9º ao 12º}}</div>',
                             "The 1st and 2nd pairs do not arise from the brainstem: telencephalon and diencephalon.<br>The 4th is the only nerve that emerges dorsally.")
AU["raqui-x-epidural"] = ("Na <b>raquianestesia</b> o anestésico vai ao espaço {{c1::subaracnóideo}}, e na <b>anestesia peridural</b>, ao espaço {{c1::epidural}}",
                         AU["raqui-x-epidural"][1])
for _k, _v in {"bulbo-area-lateral": "Transcrição T2 tronco min 09–11 (sulcos laterais e olivas); Machado cap5 §2 (áreas do bulbo continuam os funículos da medula).",
               "trigeminal-pseudounipolar": "Transcrição T1 medula min 56–63 (pseudounipolar e gânglio sensitivo) e T3 min 10–13 (trigêmeo sensitivo); Machado cap11 §3.4.",
               "olho-musculos-org": "Transcrição T3 nervos cranianos min 06–10 ('três nervos… músculos extrínsecos da órbita'); Machado cap11 §3.3."}.items():
    AU_FONTE[_k] = _v

AU_FONTE["lingua-org"] = "Transcrição T3 nervos cranianos min 12–20 (V3 sensibilidade, VII gustação, IX gustação 1/3 posterior, XII língua); Machado cap11 §4 (inervação da língua)."

# vazamento corrigido: a palavra 'posteriores/anteriores' entregava o sulco; a função da raiz induz sem entregar
TEXT_RES[1792697133929] = "Os filamentos radiculares da <b>raiz sensitiva</b> entram na medula pelo sulco lateral {{c1::posterior}}"
TEXT_RES[1792697133727] = "Os filamentos radiculares da <b>raiz motora</b> saem da medula pelo sulco lateral {{c1::anterior}}"
EXTRA_RES.update({
 1792588687019: "Purkinje cells sit in the middle layer and send the only output of the cortex to the central nuclei.<br>Alcohol injures them first, which explains cerebellar ataxia.",
 1792588687020: "The flocculus belongs to the flocculonodular lobe and lies against the side of the brainstem, behind the middle cerebellar peduncle, near the exit of CN VIII.",
 1792588686981: "The tectum with the colliculi lies behind the aqueduct; the tegmentum lies in front of it and the base of the peduncle is most ventral.",
 1792244862143: "The brainstem continues as the spinal cord here; the spinal root of CN XI and the vertebral arteries also pass through it.",
 1792244861794: "The hypoglossal nerve leaves through its own canal, not the jugular foramen.",
})

TEXT_RES[1792696998756] = "A artéria basilar, alojada no sulco basilar da ponte, forma-se pela união das duas artérias {{c1::vertebrais}}"
EXTRA_RES[1792696998756] = "The vertebral arteries are branches of the subclavians; they join at the pontomedullary junction and the basilar artery runs up the basilar sulcus. Brain blood supply returns in the CNS irrigation lecture."

# 08/11 — correções do verificador por casos
KH_TEXTO = {
 1792446939721: "As artérias espinais <b>anterior</b> (única) e <b>posteriores</b> (pares) nascem das artérias {{c1::vertebrais}} e são reforçadas ao longo da medula pelas artérias {{c1::radiculares}}",
 1792446940670: "A <b>artéria espinal anterior</b> irriga os {{c1::dois terços anteriores}} da medula espinal",
}
AK[1479434717992] = ("O líquor do <b>quarto ventrículo</b> passa ao espaço subaracnóideo pelas aberturas {{c1::laterais}}, os forames de {{c2::Luschka}}",
                     AK[1479434717992][1])
AK[1479434723967] = ("O líquor do <b>quarto ventrículo</b> passa ao espaço subaracnóideo pela abertura {{c1::mediana}}, o forame de {{c2::Magendie}}",
                     AK[1479434723967][1])
AK[1480640109659] = ("O <b>nervo troclear (IV)</b> move o olho inervando o músculo {{c1::oblíquo superior}}, cujo tendão passa pela {{c2::tróclea}}",
                     "The nerve is named after the pulley (trochlea) of its muscle. The superior oblique depresses the eye when it is turned inward.")
AK[1481130879365] = ("Além de afinar o movimento e manter o equilíbrio, o <b>cerebelo</b> mantém o {{c1::tônus}} muscular e participa do {{c1::aprendizado}} motor",
                     "Cerebellar lesions cause hypotonia and impair motor learning, besides ataxia.")
AU["lingua-org"] = (AU["lingua-org"][0], "Four nerves reach the tongue: V3 (lingual nerve) gives general sensation, facial taste fibers join the lingual nerve through the chorda tympani, IX serves the posterior third and XII moves it.")

# 08/11 — correções do revisor independente de autorais (notas da reserva sem revisões: índices podem mudar)
TEXT_RES.update({
 1792697132656: '<div data-nebli-organizacao="true"><b>Funículos da medula espinal</b> e os sulcos que os limitam:<br><br>Funículo <b>anterior</b>: fissura mediana anterior e sulco {{c1::lateral anterior}}<br>Funículo <b>lateral</b>: sulcos {{c1::lateral anterior e lateral posterior}}<br>Funículo <b>posterior</b>: sulco lateral posterior e sulco {{c1::mediano posterior}}</div>',
 1792697443254: '<div data-nebli-organizacao="true"><b>Divisão filogenética do cerebelo</b>:<br><br><b>Lobo floculonodular</b>, equilíbrio: {{c1::arquicerebelo}}<br><b>Vérmis e lobo anterior</b>, tônus e coordenação grosseira: {{c1::paleocerebelo}}<br><b>Hemisférios laterais</b>, movimentos finos: {{c1::neocerebelo}}</div>',
 1792697134942: "O neurônio sensitivo primário é {{c1::pseudounipolar}}: seu corpo fica no {{c2::gânglio espinal}} e o ramo central entra na medula pelo sulco lateral {{c3::posterior}}",
 1792697136205: "Há {{c1::8}} pares de nervos cervicais para 7 vértebras porque o 1º par sai entre o atlas e o {{c2::occipital}}",
 1792697126655: "A <b>laminectomia</b> retira as lâminas das vértebras e dá acesso à medula pela via {{c1::posterior}}",
 1792696994405: "As <b>pirâmides do bulbo</b> são formadas pelas fibras do trato {{c1::corticoespinal}}, a via motora voluntária",
 1792696997205: "Os relevos do <b>assoalho do quarto ventrículo</b> (colículo facial, trígonos do hipoglosso e do vago) marcam a posição de {{c1::núcleos de nervos cranianos}}",
 1792696999879: "Não confundir: a parte ventral do mesencéfalo é o pedúnculo {{c1::cerebral}}; os três pares que partem do bulbo, da ponte e do mesencéfalo para trás são os pedúnculos {{c2::cerebelares}}",
 1792697321526: "Nervos cranianos não são todos mistos: o óptico é só {{c1::sensitivo}}, o hipoglosso é só {{c2::motor}} e o trigêmeo é {{c3::misto}}",
 1792697327853: "O <b>glossofaríngeo</b> dá a sensibilidade da {{c1::orofaringe}} (aferência do reflexo do vômito) e inerva um único músculo, o {{c2::estilofaríngeo}}",
 1792697439755: "Cerebelo é o diminutivo de cérebro: como ele, tem {{c1::córtex}} de substância cinzenta por fora e, dentro da substância branca, {{c2::núcleos centrais}}",
 1792697136754: "Entre as vértebras C3 e T10, o segmento medular é o da vértebra {{c1::+ 2}}",
})
EXTRA_RES.update({
 1792697132656: "Each funiculus is the white matter between two longitudinal grooves; the anterior median fissure and the posterior median sulcus split right from left.",
 1792697443254: "Phylogeny follows function: oldest part for balance, then posture and tone, newest part (neocerebellum) for skilled limb movement.",
 1792697134942: "One process leaves the cell body and splits: the peripheral branch comes from the receptor and the central branch enters the dorsal horn.",
 1792697136205: "From T1 down every nerve exits below its vertebra; C8 uses the foramen between C7 and T1.",
 1792697126655: "Laminae and spinous process form the posterior wall of the vertebral canal, so removing them exposes the cord and roots from behind.",
 1792696994405: "Most of these fibers cross in the pyramidal decussation at the lower medulla.",
 1792696997205: "The facial colliculus overlies the abducens nucleus looped by facial fibers; the hypoglossal and vagal trigones overlie the hypoglossal and dorsal vagal nuclei.",
 1792696999879: "Cerebral peduncles carry descending fibers from the cerebrum; cerebellar peduncles carry the input and output of the cerebellum.",
 1792697321526: "Spinal nerves all have a sensory dorsal root and a motor ventral root; cranial nerves vary, so each one's type must be learned.",
 1792697327853: "Taste from the posterior third of the tongue is also glossopharyngeal; the gag reflex has IX as afferent and X as efferent.",
 1792697439755: "The largest central nucleus is the dentate; cerebellar output leaves from these nuclei.",
 1792697439601: "The tentorium separates the cerebellum in the posterior fossa from the occipital lobes; its notch lets the midbrain pass, and raised pressure above it pushes the temporal uncus down through the notch.",
 1792697131506: "The anterior median fissure is deep enough to be called a fissure; the posterior median sulcus is shallow, so the deeper groove marks the front of the cord.",
})
AU["raqui-x-epidural"] = ("Na <b>raquianestesia</b>, a agulha atravessa dura-máter e aracnoide até o espaço {{c1::subaracnóideo}}; na <b>peridural</b>, para {{c1::antes da dura-máter}}",
                          AU["raqui-x-epidural"][1])
AU["raqui-x-epidural"] = ("Na <b>raquianestesia</b>, a agulha atravessa dura-máter e aracnoide até o espaço {{c1::subaracnóideo}}, enquanto na <b>peridural</b> ela para {{c1::antes da dura-máter}}",
                          AU["raqui-x-epidural"][1])

# 09/11 — F-20261109-CODEX-01 (excesso de negrito): só a palavra discriminante em negrito
AU["bulbo-area-lateral"] = ("A área do <b>bulbo</b> onde fica a <b>oliva</b>, entre os dois sulcos que a margeiam, continua o funículo {{c1::lateral}} da medula",
                            AU["bulbo-area-lateral"][1])
for _k in ("nc-nomes-1-6", "nc-nomes-7-12"):
    AU[_k] = (re.sub(r"<b>(\d+º) par</b>", r"<b>\1</b> par", AU[_k][0]), AU[_k][1])
AU["origem-aparente-org"] = (AU["origem-aparente-org"][0].replace("<b>Origem aparente dos nervos cranianos</b>", "<b>Origem aparente</b> dos nervos cranianos"), AU["origem-aparente-org"][1])

# 09/11 — verificador por casos (2ª rodada): 3 cards
AU["raqui-x-epidural"] = ("Anestésico no líquor do espaço <b>subaracnóideo</b>: {{c1::raquianestesia}}; na gordura do espaço <b>epidural</b>, sem perfurar a dura-máter: {{c1::peridural}}",
                         AU["raqui-x-epidural"][1])
AK[1480640109659] = ("O <b>nervo troclear (IV)</b> move o olho inervando o músculo {{c1::oblíquo superior}}",
                     "Its tendon runs through the trochlea (pulley), which names the nerve. The superior oblique depresses the eye when it is turned inward.")
KH_TEXTO[1792446939721] = "As <b>artérias espinais</b> anterior e posteriores nascem das artérias {{c1::vertebrais}} e, ao longo da medula, são reforçadas pelas artérias {{c1::radiculares}}"

# 09/11 — revisor independente de autorais (2ª rodada): reescritas
TEXT_RES[1792697131506] = "No <b>corte da medula</b>, a fissura mediana anterior distingue-se do sulco mediano posterior por ser {{c1::mais profunda}}"
TEXT_RES[1792697134942] = "O <b>neurônio sensitivo primário</b>, com corpo no gânglio espinal, é {{c1::pseudounipolar}}"
EXTRA_RES[1792697134942] = "One process leaves the cell body and splits: the peripheral branch comes from the receptor and the central branch enters the cord through the posterolateral sulcus to the dorsal horn."
TEXT_RES[1792696993702] = "No <b>tronco encefálico</b>, os corpos de neurônios se agrupam em {{c1::núcleos}}"
EXTRA_RES[1792696993702] = "Nuclei hold cranial nerve and relay neurons; the fibers run between them in tracts (fasciculi)."
TEXT_RES[1792697321676] = "Dez dos doze <b>nervos cranianos</b> saem do tronco encefálico; o olfatório sai do {{c1::telencéfalo}} e o óptico, do {{c2::diencéfalo}}"
TEXT_RES[1792696996582] = "O <b>quarto ventrículo</b> fica entre a ponte e o bulbo, à frente, e o {{c1::cerebelo}}, atrás"
TEXT_RES[1792697000580] = "O <b>pedúnculo cerebral</b> divide-se em tegmento (dorsal) e base (ventral), separados pela {{c1::substância negra}}"
TEXT_RES[1792697325178] = '<div data-nebli-organizacao="true"><b>Saídas do trigêmeo</b> do crânio:<br><br><b>V1</b>: {{c1::fissura orbital superior}}<br><b>V2</b>: forame {{c1::redondo}}<br><b>V3</b>: forame {{c1::oval}}</div>'
TEXT_RES[1792697327853] = "O <b>glossofaríngeo</b> dá a sensibilidade da {{c1::orofaringe}}, aferência do reflexo do vômito"
EXTRA_RES[1792697327853] = "It also supplies taste to the posterior third of the tongue and motor fibers to the stylopharyngeus; the gag reflex has IX as afferent and X as efferent."
TEXT_RES[1792697444204] = "Além do movimento fino, o {{c1::neocerebelo}} participa de funções cognitivas, como as habilidades numéricas"
AU["raqui-x-epidural"] = ("A {{c1::raquianestesia}} deposita o anestésico no líquor do espaço <b>subaracnóideo</b>, e a {{c1::peridural}}, na gordura do espaço <b>epidural</b>, sem perfurar a dura-máter",
                         AU["raqui-x-epidural"][1])

# 09/11 — F-20261109-CLAUDE-01: AnKing HY 1–3 que ligam estrutura, nome e clínica (traduzidos; Extra em inglês)
AK2 = {
 1480477387212: ("O trato da <b>coluna dorsal–lemnisco medial</b> leva {{c1::pressão}}, {{c2::vibração}}, {{c3::tato fino}} e {{c4::propriocepção}}, e corre no {{c5::funículo posterior}}", "Fine touch, vibration and proprioception ascend ipsilaterally in the dorsal columns and cross in the medulla."),
 1480477492660: ("O <b>trato espinotalâmico anterior</b> leva {{c1::tato grosseiro}} e {{c1::pressão}}", "Crude touch travels with pain and temperature in the anterolateral system."),
 1480477509677: ("O neurônio de {{c2::2ª}} ordem do <b>trato espinotalâmico</b> cruza na {{c1::comissura branca anterior}}", "It crosses within one or two segments of entry, so a central cord lesion hits these crossing fibers first."),
 1480477515744: ("O neurônio de {{c2::2ª}} ordem do <b>trato espinotalâmico</b> sobe pelo lado {{c1::contralateral}} da medula", "Pain and temperature loss from a cord hemisection is therefore contralateral."),
 1480516731737: ("No corte da medula, se os dois fascículos da <b>coluna dorsal</b> (grácil e cuneiforme) estão presentes, o nível é {{c1::acima}} de T5", "The cuneate fasciculus only appears from T6 upward, when upper limb fibers join."),
 1480516738724: ("No corte da medula, se só um fascículo da <b>coluna dorsal</b> (o grácil) está presente, o nível é {{c1::abaixo}} de T5", "Below T6 only the gracile fasciculus (lower limb) exists."),
 1481131302726: ("Na lesão da <b>coluna dorsal</b>, o paciente oscila de olhos {{c1::fechados}} (Romberg positivo)", "Without proprioception he depends on vision; closing the eyes removes the compensation."),
 1480447022304: ("Lesão do <b>neurônio motor superior</b> em geral {{c1::não causa}} atrofia", "Atrophy and fasciculations are lower motor neuron signs; upper lesions give spasticity and hyperreflexia."),
 1480447029794: ("Lesão do <b>neurônio motor superior</b> {{c1::não causa}} fasciculações", "Fasciculations come from the denervated lower motor unit."),
 1481771577462: ("O diagnóstico de <b>meningite</b> é feito pela {{c1::punção lombar}}", "CSF is taken from the subarachnoid space below the end of the cord."),
 1473462260997: ("Os <b>quimiorreceptores centrais</b> ficam no {{c1::bulbo}}", "They sense CSF pH (CO2) and drive ventilation."),
 1480612351879: ("Os núcleos de nervos cranianos que saem {{c2::medialmente}} no tronco são de nervos {{c1::motores}}", "Rule of 4: III, IV, VI and XII are midline motor nuclei."),
 1480612357260: ("Os núcleos de nervos cranianos que saem {{c1::lateralmente}} no tronco são de nervos mistos ou sensitivos", "The lateral nuclei belong to V, VII, VIII, IX and X."),
 1480612597831: ("Os <b>colículos superiores</b> ajudam a coordenar o olhar conjugado {{c1::vertical}}", "A dorsal midbrain lesion (Parinaud) therefore impairs upward gaze."),
 1480992359270: ("O {{c1::fascículo longitudinal medial}} liga os núcleos dos nervos cranianos {{c2::VI}} e {{c2::III}}", "It coordinates the two eyes in horizontal gaze; its lesion gives internuclear ophthalmoplegia."),
 1480995049190: ("Um centro do olhar horizontal fica na {{c1::formação reticular pontina}} paramediana, que comanda o olhar {{c2::ipsilateral}}", "The PPRF drives the abducens nucleus on the same side."),
 1480995241505: ('<div data-nebli-organizacao="true">Regra dos 4: estruturas <b>{{c5::mediais}}</b> do tronco começadas por M<br><br><b>Via motora</b>: trato {{c1::corticoespinal}}<br><b>Lemnisco</b>: {{c2::medial}}<br><b>Fascículo longitudinal</b>: {{c3::medial}}<br><b>Núcleos motores</b>: nervos {{c4::III, IV, VI, XII}}</div>', "Medial lesions hit these four; lateral lesions hit the four S structures."),
 1480995244743: ("Lesão do tronco que atinge o {{c1::trato corticoespinal}} causa fraqueza {{c2::contralateral}} do braço e da perna", "The tract crosses below, in the pyramidal decussation."),
 1480995247761: ("Lesão do tronco que atinge o {{c1::lemnisco medial}} causa perda {{c2::contralateral}} da vibração e da propriocepção", "The dorsal column pathway has already crossed in the medulla."),
 1480995250290: ("Lesão do tronco que atinge o {{c1::fascículo longitudinal medial}} causa oftalmoplegia internuclear {{c2::ipsilateral}}", "The eye on the side of the lesion fails to adduct on lateral gaze."),
 1480995252912: ("Regra dos 4: lesão do tronco que atinge núcleos ou nervos cranianos motores causa perda {{c1::ipsilateral}} do nervo atingido", "Cranial nerve signs point to the side of the lesion; long-tract signs point to the other side."),
 1480995259226: ('<div data-nebli-organizacao="true">Regra dos 4: estruturas <b>{{c5::laterais}}</b> do tronco começadas por S<br><br><b>Via</b> {{c1::espinocerebelar}}<br><b>Trato</b> {{c2::espinotalâmico}}<br><b>Núcleo</b> {{c3::espinal do trigêmeo}}<br><b>Via</b> {{c4::simpática}}</div>', "Lateral brainstem lesions (e.g., PICA) hit these four."),
 1480995262823: ("Lesão do tronco que atinge a {{c1::via espinocerebelar}} causa ataxia {{c2::ipsilateral}} do braço e da perna", "Spinocerebellar fibers stay or recross to the same side of the cerebellum."),
 1480995265833: ("Lesão do tronco que atinge o {{c1::trato espinotalâmico}} lateral altera dor e temperatura do braço e da perna do lado {{c2::contralateral}}", "The tract crossed in the spinal cord."),
 1480995268480: ("Lesão do tronco que atinge o {{c1::núcleo espinal}} do trigêmeo altera dor e temperatura da face do lado {{c2::ipsilateral}}", "Facial pain fibers descend before crossing, so face and body are crossed in lateral medullary lesions."),
 1480995276659: ("Lesão do tronco que atinge a {{c1::via simpática}} causa síndrome de Horner {{c2::ipsilateral}}", "The descending hypothalamospinal fibers run uncrossed in the lateral brainstem."),
 1481048531329: ("A síndrome de {{c2::Parinaud}} é paralisia do olhar conjugado {{c1::vertical}} por lesão do {{c3::mesencéfalo dorsal}}", "The superior colliculi and pretectal area lie in the dorsal midbrain."),
 1583772835785: ("A <b>síndrome de Parinaud</b> costuma resultar de tumor da glândula {{c1::pineal}}", "The pineal gland rests on the tectum and compresses the superior colliculi."),
 1483845104394: ("Lesão do {{c1::sistema ativador reticular}} reduz alerta e vigília até o {{c2::coma}}", "The reticular formation runs through the brainstem core."),
 1480876262839: ("A inervação <b>corticonuclear</b> dos neurônios motores dos nervos cranianos é predominantemente {{c1::bilateral}}", "That is why a unilateral cortical lesion spares most cranial muscles."),
 1481244547528: ("O ramo aferente do <b>reflexo fotomotor</b> é o nervo {{c1::óptico (II)}}", "Light in one eye constricts both pupils."),
 1481244550452: ("O ramo eferente do <b>reflexo fotomotor</b> é o nervo {{c1::oculomotor (III)}}", "Its parasympathetic fibers reach the sphincter pupillae via the ciliary ganglion."),
 1481244744770: ("Lesão do <b>nervo óptico</b> causa déficit visual {{c1::monocular}} e {{c1::ipsilateral}}", "Before the chiasm, fibers belong to one eye only."),
 1483903801337: ("Os nervos <b>II</b> (aferente) e <b>III</b> (eferente) medeiam o reflexo {{c1::fotomotor}}", "Testing it checks both nerves and the midbrain."),
 1480639972059: ("No <b>nervo oculomotor</b>, as fibras {{c2::motoras}} ficam no {{c1::centro}} do nervo", "Central fibers depend on the vasa nervorum."),
 1480639977379: ("No <b>nervo oculomotor</b>, as fibras {{c2::parassimpáticas}} ficam na {{c1::periferia}} do nervo", "Peripheral fibers are hit first by external compression."),
 1480639982785: ("Doença vascular (diabetes) do <b>nervo oculomotor</b> atinge primeiro as fibras {{c1::motoras}}", "Ischemic III palsy spares the pupil."),
 1480640005605: ("Compressão do <b>nervo oculomotor</b> (aneurisma) atinge primeiro as fibras {{c1::parassimpáticas}}", "A dilated pupil is the first sign of a compressing aneurysm."),
 1480640067039: ("Lesão do nervo {{c1::oculomotor}} abole o ramo motor do <b>reflexo fotomotor</b>", "The pupil stays dilated with light in either eye."),
 1480640072229: ("Compressão do <b>nervo oculomotor</b> pode deixar a pupila {{c1::dilatada}}", "Unopposed sympathetic tone dilates the pupil (blown pupil)."),
 1480640077512: ("Lesão do nervo {{c1::oculomotor}} impede a <b>acomodação</b> (cicloplegia)", "The ciliary muscle is parasympathetic via III."),
 1480874900668: ("O nervo craniano que cruza antes de sair do tronco é o {{c1::troclear (IV)}}", "It is also the only one that leaves the dorsal surface."),
 1480640304375: ("O ramo do trigêmeo que dá sensibilidade à <b>fronte</b>, ao <b>couro cabeludo</b> e à <b>córnea</b> é o {{c1::oftálmico (V1)}}", "V1 carries the corneal reflex afferent."),
 1480640314529: ("O ramo do trigêmeo que dá sensibilidade ao <b>palato</b>, à <b>cavidade nasal</b> e aos <b>dentes superiores</b> é o {{c1::maxilar (V2)}}", "V2 is purely sensory."),
 1480640319770: ("O ramo do trigêmeo que dá sensibilidade à <b>mandíbula</b> e aos <b>dentes inferiores</b> é o {{c1::mandibular (V3)}}", "V3 is the only mixed branch."),
 1480640340625: ("O músculo {{c1::pterigoideo lateral}}, inervado por V3, {{c2::abre}} a mandíbula", "The other muscles of mastication close the jaw."),
 1480640343976: ("Lesão do {{c2::V3}} desvia a mandíbula {{c1::para o lado}} da lesão", "The intact lateral pterygoid pushes the jaw toward the weak side."),
 1480640351009: ("Dor em choque, unilateral, de segundos, no território do <b>trigêmeo</b> é a {{c1::neuralgia do trigêmeo}}", "Typically triggered by touching the face; V2 and V3 are most often involved."),
 1483902025085: ("O ramo aferente do <b>reflexo corneano</b> é o {{c1::oftálmico (V1)}}", "Touching one cornea closes both eyes."),
 1483903780789: ("O ramo eferente do <b>reflexo corneano</b> é o {{c1::facial (VII)}}, pelo orbicular do olho", "Both facial nerves respond, so the reflex is bilateral."),
 1483903791158: ("O <b>V1</b> (aferente) e o <b>VII</b> (eferente) medeiam os reflexos {{c1::corneano}} e {{c1::lacrimal}}", "Both start on the eye surface and end on facial-nerve effectors."),
 1483903798760: ("O reflexo mediado pelo <b>V3</b> na aferência e na eferência é o {{c1::mandibular}}", "Muscle spindles of the masseter and its motor supply are both V3."),
 1480640382358: ("O nervo {{c2::facial}} dá a inervação parassimpática das glândulas {{c1::submandibular}} e {{c1::sublingual}}", "The fibers travel in the chorda tympani with taste fibers."),
 1480640385742: ("O músculo <b>orbicular do olho</b>, que fecha a pálpebra, é inervado pelo nervo {{c1::facial}}", "Hence incomplete eye closure in facial palsy."),
 1480640388246: ("O nervo {{c2::facial}} inerva o músculo {{c1::estapédio}}, que modula o volume do som", "Its paralysis causes hyperacusis."),
 1480876274187: ("O nervo craniano com neurônios motores que recebem só inervação corticonuclear <b>contralateral</b> é o {{c1::facial}}", "Only the lower face motor neurons lack bilateral input."),
 1480876279686: ("A inervação corticonuclear dos neurônios do facial para a face {{c1::superior}} é {{c2::bilateral}}", "Forehead movement is preserved in a central lesion."),
 1480876287869: ("A inervação corticonuclear dos neurônios do facial para a face {{c1::inferior}} é {{c2::contralateral}}", "The lower face is paralysed on the opposite side in a cortical lesion."),
 1480876298440: ("Lesão do neurônio motor {{c3::superior}} do facial paralisa a parte {{c1::inferior}} da face do lado {{c2::contralateral}}", "Central facial palsy spares the forehead; Bell palsy does not."),
 1480876316829: ("Lesão do nervo {{c2::facial}} pode causar {{c1::hiperacusia}}", "Loss of the stapedius no longer dampens loud sounds."),
 1480876320710: ("Lesão do nervo {{c2::facial}} pode abolir a {{c1::gustação}} dos dois terços anteriores da língua", "Taste fibers leave with the chorda tympani."),
 1521560265284: ("Lesão do nervo {{c2::facial}} pode impedir o {{c1::fechamento}} completo do olho", "This causes dry eye and corneal ulceration."),
 1480640416381: ("Lesão do nervo {{c1::vestibulococlear}} causa surdez neurossensorial e perda do equilíbrio", "The cochlear and vestibular parts travel together in the internal acoustic meatus."),
 1480908637718: ("Dano à cóclea, ao nervo VIII ou às conexões auditivas centrais causa surdez {{c1::neurossensorial}}", "Conductive loss comes from the external or middle ear."),
 1480908720922: ("Lesão da parte coclear do <b>nervo VIII</b> ou dos núcleos cocleares causa surdez neurossensorial {{c1::unilateral}}", "Above the cochlear nuclei auditory pathways are bilateral."),
 1480995354262: ("O <b>schwannoma vestibular</b> pode sair do meato acústico interno para o ângulo {{c1::pontocerebelar}}", "There it can also compress V and VII."),
 1481944803231: ("O <b>schwannoma</b> atinge mais frequentemente o nervo craniano {{c1::VIII}}", "Bilateral vestibular schwannomas suggest neurofibromatosis type 2."),
 1480640467724: ("O nervo que leva a informação do <b>seio carotídeo</b> e do <b>glomo carotídeo</b> é o {{c1::glossofaríngeo}}", "The aortic arch receptors use the vagus."),
 1480640469967: ("O nervo {{c2::glossofaríngeo}} dá a inervação parassimpática da glândula {{c1::parótida}}", "Through the otic ganglion."),
 1480640478299: ("Lesão do nervo {{c2::glossofaríngeo}} abole o ramo sensitivo do reflexo do {{c1::vômito}}", "IX is afferent and X efferent in the gag reflex."),
 1483903803399: ("O ramo aferente do <b>reflexo do vômito</b> é o nervo {{c1::glossofaríngeo}}", "Touching the posterior pharynx tests it."),
 1480640519181: ("O nervo que dá a gustação da <b>região supraglótica</b> é o {{c1::vago}}", "IX covers the posterior tongue, VII the anterior two thirds."),
 1480640527660: ("O nervo mais responsável pela <b>deglutição</b> e pela elevação do <b>palato mole</b> é o {{c1::vago}}", "Its lesion makes the uvula deviate to the healthy side."),
 1480640546367: ("Lesão do nervo {{c2::vago}} abole o ramo motor do reflexo do {{c1::vômito}}", "The palate does not rise on the affected side."),
 1483903805476: ("O ramo eferente do <b>reflexo do vômito</b> é o nervo {{c1::vago}}", "Pharyngeal muscles are supplied by X."),
 1473733256463: ("Câncer de pulmão pode causar {{c1::rouquidão}} por compressão do nervo <b>laríngeo recorrente</b>", "The left recurrent laryngeal nerve hooks under the aortic arch, close to the hilum."),
 1480640598307: ("Lesão do nervo {{c2::acessório}} enfraquece a rotação da cabeça para o lado {{c1::contralateral}} à lesão", "The sternocleidomastoid turns the head to the opposite side."),
 1523476799779: ("O <b>nervo acessório</b> pode ser lesado em cirurgia do trígono {{c1::posterior}} do pescoço", "It crosses the posterior triangle superficially on its way to the trapezius."),
 1572125602786: ("A {{c3::escápula alada}} lateral resulta de lesão do nervo {{c4::acessório}}, que enfraquece o {{c5::trapézio}}", "Medial winging is the long thoracic nerve (serratus anterior)."),
 1481130906976: ("A zona {{c1::intermédia}} do hemisfério cerebelar controla a musculatura distal", "The vermis (medial zone) controls axial and proximal muscles."),
 1481130924540: ("O <b>cerebelo</b> recebe a propriocepção {{c3::ipsilateral}} da {{c1::medula espinal}} pelo pedúnculo cerebelar {{c2::inferior}}", "Spinocerebellar input keeps the cerebellum on the same side as the body it controls."),
 1481131180829: ("O sinal característico da disfunção {{c2::cerebelar}} é o tremor {{c1::de intenção}}, sem paralisia", "The cerebellum coordinates but does not generate force."),
 1481131190951: ("O movimento lento, em zigue-zague, ao apontar um alvo é o tremor {{c1::de intenção}}", "It worsens as the finger approaches the target."),
 1481131193845: ("Lesão do cerebelo {{c3::lateral}} atinge sobretudo as {{c2::extremidades}} do lado {{c1::ipsilateral}}", "Each hemisphere controls the same side of the body."),
 1481131197822: ("Paciente com lesão cerebelar lateral tende a cair {{c1::para o lado}} da lesão", "Ipsilateral control explains the direction of the fall."),
 1481131223840: ("Na lesão cerebelar lateral, a incapacidade de parar o movimento no ponto certo (dedo-nariz) é a {{c1::dismetria}}", "Overshooting and undershooting the target."),
 1481131226679: ("Na lesão cerebelar lateral, a dificuldade de fazer movimentos alternados rápidos é a {{c1::disdiadococinesia}}", "Tested by rapid pronation and supination."),
 1481131230368: ("Na lesão cerebelar, a fala dividida em sílabas é a {{c1::disartria escandida}}", "Coordination of speech muscles fails."),
 1481131276608: ("Lesão do cerebelo {{c2::medial}} causa déficit motor {{c1::bilateral}} do tronco e da musculatura proximal", "The vermis controls axial muscles of both sides (truncal ataxia)."),
 1481131286173: ("Lesão do cerebelo {{c1::medial}} pode causar nistagmo e inclinação da cabeça", "The flocculonodular lobe and vermis link to vestibular function."),
 1481131289717: ("Na lesão cerebelar, o paciente oscila de olhos {{c1::abertos e fechados}} (Romberg negativo)", "Vision cannot compensate a coordination defect, unlike the dorsal column lesion."),
}
AK.update(AK2)

# 09/11 — verificador por casos (AnKing novos)
AK[1480477387212] = ("O trato da <b>coluna dorsal–lemnisco medial</b>, no funículo posterior, leva {{c1::pressão}}, {{c2::vibração}}, {{c3::tato fino}} e {{c4::propriocepção}}", AK[1480477387212][1])
AK[1480516731737] = (AK[1480516731737][0], "The cuneate fasciculus (upper limb) only appears above T5, so both fasciculi mean an upper level.")
AK[1480516738724] = (AK[1480516738724][0], "Below T5 only the gracile fasciculus (lower limb) exists.")
AK[1480640351009] = ("Dor em choque, unilateral, de segundos, na face é a {{c1::neuralgia do trigêmeo}}", AK[1480640351009][1])
AK[1483903798760] = ("O reflexo <b>mandibular</b> tem aferência e eferência pelo {{c1::V3}}", AK[1483903798760][1])
AK[1480477387212] = ("O trato da <b>coluna dorsal</b>–{{c5::lemnisco medial}} leva {{c1::pressão}}, {{c2::vibração}}, {{c3::tato fino}} e {{c4::propriocepção}}", AK[1480477387212][1])
