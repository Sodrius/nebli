"""E4/E5: decisão de TODA nota das seções da aula (busca/secoes/*.txt): entra (AK_NOVOS ou já na reserva/AN01) ou EXCLUIDOS com motivo.
Ordem de decisão: (1) entra por chave; (2) já coberta por nota viva da reserva/AN01 (duplica <nid>); (3) motivo por categoria."""
import re

# AnKing novos que entram (nid AnKing → chave do plano)
AK_NOVOS = {
 1479515762039: "cone-filamento",            # filum terminale (HY5)
 1479515699774: "saco-dural-s2",             # subaracnóideo até S2 (HY5)
 1479515702236: "puncao-l3-l5",              # LP entre L3 e L5 (HY2)
 1481771580567: "puncao-aracnoide",          # camada mais profunda atravessada na punção (HY3)
 1480874777552: "substancia-negra",          # melanina (HY5)
 1480612607294: "coliculo-inferior-auditivo",
 1480612601015: "coliculo-superior-olhar",
 1479434717992: "abertura-lateral-luschka",
 1479434723967: "abertura-mediana-magendie",
 1479434728325: "plexo-corioide-producao",
 1481562805770: "olfatorio-fratura",         # base do encéfalo prática
 1480640013971: "oculomotor-lesao",          # down and out (HY1)
 1480639952141: "oculomotor-pupila",         # HY2
 1480640109659: "troclear-obliquo",          # HY3
 1480640154825: "troclear-escada",           # base do encéfalo prática
 1480640200555: "abducente-lesao",           # HY3
 1480876308017: "facial-lesao-inferior",     # HY1
 1480640560023: "vago-uvula",                # HY1
 1480640600563: "acessorio-ombro",           # HY2
 1480640623645: "hipoglosso-lesao",          # HY1
 1483845227374: "id-meato-acustico-interno",
 1481130979826: "purkinje-saida",            # único axônio que sai do córtex
 1481130912069: "hemisferios-planejamento",  # HY2
 1481130879365: "funcoes-cerebelo",          # HY3
}

# nota AnKing já presente como cópia viva (reserva da UC07 ou AN01) que a chave reaproveita: decidido na reserva
# duplicatas explícitas: nid AnKing → nid NEBLI vivo que já cobre a mesma relação
DUPLICA = {
 1479515697185: 1792697127282, 1479515751913: 1792697127282, 1479515759290: 1792697127626, 1481771589055: 1481771580567,
 1479515640508: 1792588686955, 1479515642740: 1792588686955, 1479515644755: 1792588686955, 1479515646863: 1792588686955,
 1479515664501: 1792697136604, 1479515737415: 1792588686958, 1479515742552: 1792329455992, 1479515746724: 1792329455992,
 1479515723013: 1792588686964, 1479515727329: 1792588686964, 1480611508507: 1792588686971, 1480612332368: 1792697321676,
 1480876105495: 1792697329229, 1480876113898: 1792696995730, 1480876119896: 1792697329229, 1481130891600: 1792697439955,
 1481130896842: 1792697443655, 1481131086812: 1792572870697, 1483845123575: 1792339386764, 1483845128532: 1792697322628,
 1483845136349: 1792697325178, 1483845141111: 1792697325178, 1483845149780: 1792697326995, 1483845152253: 1792588686999,
 1480640178545: 1792697324279, 1480640371119: 1792697326779, 1480640376517: 1792697326779, 1480640413559: 1792697327554,
 1480640523392: 1792697328203, 1480640581707: 1792697328803, 1483844929031: 1792697329429, 1480640329896: 1792697326126,
 1479434713952: 1792696997355, 1480639965311: 1480639952141, 1481771746621: 1481130979826, 1480612662717: 1792696994258,
 1480612655080: 1792572870655, 1480612594042: 1792572870648, 1480612604399: 1792572870644, 1480874750022: 1792696997556,
 1483845181426: 1792697322029, 1483845206345: 1792697322826, 1483845215501: 1792697323429, 1483845219834: 1792697325578,
 1483845222630: 1792697325980, 1483845230162: 1792572870686, 1480612641559: 1792697324479, 1480612646253: 1792697326627,
 1480612648687: 1792697327353, 1480612660494: 1792697328606, 1480612611215: 1792572870636, 1480612639287: 1792572870636,
 1480874939086: 1792697324479, 1480875879269: 1792244853869, 1480875884493: 1792244855343, 1480875097452: 1792697327353,
 1480640286204: 1792697326126, 1480640363385: 1792697326779, 1480640454772: 1792697327853, 1480640482820: 1792697328203,
 1480640570170: 1792697328803, 1480640605500: 1792697329429, 1480640611551: 1792697329431 if False else 1792697329429,
 1480639873083: 1792339386764, 1480639898674: 1792588686995, 1480639918685: 1792697323579, 1480640102378: 1792341123161,
 1480640167282: 1792697324279, 1480640407300: 1792697327554, 1481130970290: 1792588687019, 1481130938717: 1792588687019,
 1481130995980: 1792588687019, 1480612335699: 1792697321676,
}

NUMERO_NOME = "Número↔nome de cada par: coberto pelos dois organizadores autorais 'nervos cranianos I–VI / VII–XII' (conjunto da aula vira organizador, não 12 avulsos)."
CAT = [
 (r"tract|lemnisc|corticobulbar|spinothalamic|spinocerebellar|dorsal column|internal capsule|decussates in the caudal|arcuate|posterolateral tract|anterior white commissure|Two \(UMN|upper motor|lower motor neuron lesions|Lissauer|MLF|longitudinal fasciculus", "Vias e tratos: aula própria de vias neurais (o professor: 'vocês vão ter uma aula depois só sobre isso')."),
 (r"[Nn]ucleus|[Nn]uclei|Edinger|solitarius|ambiguus|motor nucleus|olivary nucleus", "Núcleos dos nervos cranianos/do tronco: a aula 03 não ensina núcleos (só o assoalho do IV ventrículo como marco); decisão final no deck-prova."),
 (r"artery|PICA|AICA|Weber|pontine syndrome|medulla \?|Locked-in|locked-in|basilar artery|vessel", "Irrigação e síndromes vasculares do tronco: aula 04 (irrigação do SNC)."),
 (r"[Rr]espirat|apneustic|pneumotaxic|chemoreceptor|micturition|raphe|locus coeruleus|reticular|periaqueductal", "Centros do tronco (respiração, micção, formação reticular): fisiologia, fora da topografia da aula 03."),
 (r"Friedreich|frataxin|Ataxia-telangiectasia|ATM gene|telangiect|Kallmann|KAL-1|Charcot|pes cavus|AFP|lymphoma", "Doença genética específica fora do recorte de anatomia topográfica."),
 (r"[Cc]avernous|carotid-cavernous|Mucormycosis|sphenoid or ethmoid sinus|facial vein", "Seio cavernoso: aula de seios da dura/irrigação, não da aula 03."),
 (r"reflex|caloric|nystagmus|Marcus Gunn|RAPD|swinging|Parinaud|gaze|PPRF|decorticate|decerebrate|posturing", "Reflexos e sinais neuro-oftalmológicos: fisiologia/semiologia além da aula 03."),
 (r"Purkinje cells \(|GABA|Golgi|granule|stellate|basket|climbing|mossy|parallel fibers|neurotransmitter", "Circuito e neurotransmissores do córtex cerebelar: o professor remete à fisiologia do cerebelo."),
 (r"dysmetria|dysdiadochokinesia|intention tremor|Romberg|dysarthria|lateral cerebellar|medial cerebellum|lesioned side|vermis are usually|truncal and proximal musculature affecting|ipsilateral extremities", "Semiologia das lesões cerebelares: neurologia clínica; a aula 03 fica na estrutura e na ataxia pelo álcool."),
 (r"ventricles drain|interventricular|arachnoid granulations|sagittal sinus|confluence|transverse sinuses|sigmoid|straight sinus|Galen|hydrocephalus|Circumventricular|Dural venous|Ependymal cells have cilia|differentiate into choroid", "Circulação liquórica, seios e hidrocefalia: aula 06 (meninges, ventrículos e líquor)."),
 (r"Cranial nerve [IVX]+ is the|ID Cranial Nerve|What type of cranial nerve", NUMERO_NOME),
 (r"alpha|Αlpha|gamma|Gamma|extrafusal|intrafusal|Meissner|Free nerve endings", "Fisiologia da unidade motora e receptores: aula de comunicação celular/arco reflexo (Fisiologia 02)."),
 (r"ID Brainstem Level|If there is a large ventral horn|small ventral horn|lateral horn is absent|dorsal columns are present|only one dorsal column", "Níveis de corte por critérios de cornos/colunas: aprofundam a aula 07 Cortes seriados; a AN01 já tem um nível de cada segmento."),
 (r"[Ll]esion|[Pp]alsy|Bell|neuralgia|herpes|VZV|zoster|hoarseness|recurrent laryngeal|syncope|[Ss]ynkinesis|Crocodile|schwannoma|Schwannomas|hearing loss|vertigo|vestibular|winging|gastroparesis|parotid|salivary|Mucoepidermoid|aneurysm|herniation|Uncal|diabetes|Idiopathic intracranial|meningitis|anosmia|Anosmia|basilar skull|raccoon|CSF leak|optic neuritis|ethambutol|optic neuropathy|TMD|Temporomandibular|thyroid|mitral|esophagus|lung cancer|aortic aneurysm", "Clínica de lesão específica: entra uma associação clínica por nervo (as de maior HY ligadas à função ensinada); as demais ficam fora para não passar de ~7% de clínica."),
]


def motivo(nid, texto):
    if nid in DUPLICA:
        return f"duplica {DUPLICA[nid]}: a mesma relação já está em nota viva NEBLI (reserva da UC07 ou AN01), que entra com o histórico."
    for rx, m in CAT:
        if re.search(rx, texto):
            return m
    return None

AK_NOVOS[1473457167822] = "bulbo-respiracao"  # HY1: sustenta o porquê da herniação tonsilar ser fatal
EXPLICITO = {
 1479515528066: "Davi suspendeu após estudo o equivalente 'a medula localiza-se no canal vertebral' (1792697125200); o limite superior no forame magno já situa a medula.",
 1480612341720: "Localização de núcleos por segmento; a aula ensina a origem aparente (VI–VIII no sulco bulbopontino), e o card confundiria as duas.",
 1480612630106: "Glândula pineal: diencéfalo, aula 04.",
 1480639972059: "Topografia das fibras do III e compressão: clínica além de uma associação por nervo (fica o 'down and out').",
 1480639977379: "Topografia das fibras do III e compressão: clínica além de uma associação por nervo (fica o 'down and out').",
 1480639982785: "Topografia das fibras do III e compressão: clínica além de uma associação por nervo (fica o 'down and out').",
 1480640005605: "Topografia das fibras do III e compressão: clínica além de uma associação por nervo (fica o 'down and out').",
 1480640072229: "Topografia das fibras do III e compressão: clínica além de uma associação por nervo (fica o 'down and out').",
 1480640236239: "Teste de isolamento de músculo extrínseco: semiologia ocular, não a topografia do nervo.",
 1480640249853: "Teste de isolamento de músculo extrínseco: semiologia ocular, não a topografia do nervo.",
 1480640255805: "Teste de isolamento de músculo extrínseco: semiologia ocular, não a topografia do nervo.",
 1480640266312: "Teste de isolamento de músculo extrínseco: semiologia ocular, não a topografia do nervo.",
 1524327191134: "Ações secundárias do oblíquo superior: semiologia ocular além da aula.",
 1480640304375: "Territórios cutâneos de V1/V2/V3: o professor remete à anatomia topográfica da cabeça; a aula pede só sensibilidade da face e ramos/saídas.",
 1480640385742: "Ramos e músculos específicos do facial: o professor remete à anatomia topográfica da face.",
 1480640388246: "Ramos e músculos específicos do facial: o professor remete à anatomia topográfica da face.",
 1480640392767: "Ramos e músculos específicos do facial: o professor remete à anatomia topográfica da face.",
 1578292223563: "Músculos da orelha média: anatomia da cabeça, fora da aula 03.",
 1480640465051: "Sensibilidade geral do terço posterior da língua: coberta pelo organizador 'inervação da língua' (Machado cap11 §4), que reúne V, VII, IX e XII.",
 1480640516420: "Barorreceptores e quimiorreceptores do vago: fisiologia cardiovascular/SNA (aula 05).",
 1480640537755: "Funções motoras do vago já resumidas no card do vago (faringe e laringe); a lesão entra pela úvula.",
 1480640543652: "duplica a associação clínica do vago já escolhida (úvula desviada para o lado oposto, 1480640560023).",
 1486767214155: "Vago visceral: SNA parassimpático, aula 05 (Sistemas neurovegetativos).",
 1578931163024: "Vago visceral: SNA parassimpático, aula 05 (Sistemas neurovegetativos).",
 1480876192896: "Síndrome de Horner: via simpática, aula 05 (SNA).",
 1480876363833: "Identificação do fascículo cuneiforme: Kenhub primeiro (1792572870640), uma verde por estrutura.",
 1480876367571: "Identificação do fascículo grácil: Kenhub primeiro (1792572870641), uma verde por estrutura.",
 1480876375589: "Identificação do corno anterior: já na AN01 pelo Kenhub (1792697129929).",
 1480876378164: "Comissura branca anterior: estrutura de vias (cruzamento do espinotalâmico), aula de vias.",
 1481130976057: "Circuito do córtex cerebelar: fisiologia do cerebelo.",
 1481131177734: "Eferências cerebelares pelo pedúnculo superior: conexões e fisiologia do cerebelo; a aula liga cada pedúnculo ao seu segmento.",
 1481131190951: "Semiologia das lesões cerebelares: neurologia clínica.",
 1481771736648: "Isquemia global: neuropatologia, fora da aula.",
 1484101571676: "Trombose venosa: seios da dura, aulas 04/06.",
 1484686962016: "Alucinação gustativa na epilepsia: neurologia clínica, fora da aula.",
 1487727713164: "Doença genética específica fora do recorte de anatomia topográfica.",
 1521429230225: "Mielinização dos nervos I e II: glia e mielina, AN01.",
 1524331068019: "Mielinização dos nervos I e II: glia e mielina, AN01.",
 1522035205943: "Caso clínico de hematoma/abscesso epidural: clínica além da aula.",
 1523476799779: "Lesão iatrogênica do acessório: a associação clínica escolhida para o XI é a queda do ombro.",
 1526151096250: "Ramo auricular do vago: anatomia da cabeça, fora da aula.",
 1530402119061: "Caso clínico de doença neuromuscular: fora da aula.",
 1550694288220: "Caso clínico de neurite óptica: neuro-oftalmologia, fora da aula.",
 1733930066546: "Diâmetro pupilar normal: semiologia, fora da aula.",
}
_motivo_orig = motivo


def motivo(nid, texto):
    return EXPLICITO.get(nid) or _motivo_orig(nid, texto)

# 2ª leva de decisões explícitas
del AK_NOVOS[1480640600563]
AK_NOVOS[1496184402000] = "acessorio-trapezio"  # HY1: função do XI pelo trapézio
_TOPO = "Território/músculo específico do nervo: o professor remete à anatomia topográfica da cabeça; a aula pede origem, saída e função geral."
EXPLICITO.update({
 1480640600563: "duplica a relação XI–trapézio já escolhida (1496184402000, HY1).",
 1480612636881: "Corpo mamilar: diencéfalo, aula 04.",
 1480639885424: "Ausência de relé talâmico do olfatório: vias sensitivas, fora da aula.",
 1480639945844: "Músculos inervados pelo III: cobertos pelo organizador 'músculos do olho por nervo' (VI reto lateral, IV oblíquo superior, III os demais).",
 1480639948735: "Músculos inervados pelo III: cobertos pelo organizador 'músculos do olho por nervo' (VI reto lateral, IV oblíquo superior, III os demais).",
 1480639968676: "Músculos inervados pelo III: cobertos pelo organizador 'músculos do olho por nervo' (VI reto lateral, IV oblíquo superior, III os demais).",
 1480640112672: "Ação principal do oblíquo superior: semiologia ocular além da aula.",
 1480640195760: "duplica 1792697324279: a função do abducente (reto lateral) já está no card do VI.",
 1480640314529: _TOPO, 1480640319770: _TOPO, 1480640336965: _TOPO, 1480640340625: _TOPO, 1480640379964: _TOPO,
 1480640382358: _TOPO, 1480640476224: _TOPO, 1480640519181: _TOPO, 1480640527660: _TOPO, 1483844936927: _TOPO, 1524019772457: _TOPO,
 1480640326782: "Sensibilidade geral dos 2/3 anteriores da língua: coberta pelo organizador 'inervação da língua' (Machado cap11 §4).",
 1480874773463: "Identificação da substância negra: Kenhub primeiro (1792697001032), uma verde por estrutura.",
 1480874900668: "Decussação do troclear antes de emergir: detalhe de núcleo, fora da aula.",
 1480908669694: "Gânglio espiral e parte coclear: vias auditivas, fora da aula.",
 1481130906976: "Zona intermédia do hemisfério: divisão longitudinal do cerebelo (Machado cap22), a aula usa a filogenética.",
 1481130924540: "Aferências pelos pedúnculos cerebelares: conexões e fisiologia do cerebelo.",
 1481130931985: "Aferências pelos pedúnculos cerebelares: conexões e fisiologia do cerebelo.",
 1481162314123: "Substância negra nos núcleos da base: aula 04.",
 1481244362035: "Axônios das células ganglionares da retina: via óptica, fora da aula.",
 1481244553107: "Controle parassimpático do músculo ciliar: SNA, aula 05.",
 1483845165761: "Conteúdo do forame magno: o card do XI cita a raiz espinhal subindo pelo forame magno no verso; a aula usa o forame magno como limite.",
})
EXPLICITO[1480389653921] = "Sinapse neurônio motor superior–inferior no corno anterior: vias motoras, aula de vias (a AN01 já liga motoneurônio inferior ao corno anterior)."
RES_FORA = {}
_AN01 = "Nota já ensinada na AN01 (aula anterior) e não reaplicada aqui porque a aula 03 não retoma essa relação."
_NUM = "Card avulso número↔nome do nervo: substituído pelos organizadores 'nervos cranianos I–VI / VII–XII'; fica na reserva com o histórico."
_SUSP = "Davi suspendeu este card após estudo; a relação segue coberta por outro card mantido (organizador ou identificação)."
_NIVEL = "Nível de corte do tronco por critérios internos: aprofunda a aula 07 Cortes seriados; a AN01 já tem um nível de cada segmento."
RES_FORA.update({
 1792329761318: _AN01, 1792329761664: _AN01, 1793889229413: _AN01, 1793889229449: _AN01, 1793966747219: _AN01,
 1793889229438: _AN01, 1793889229439: _AN01, 1793889229440: _AN01, 1793889229441: _AN01,
 1793889229457: _AN01, 1793889229458: _AN01, 1793889229459: _AN01,
 1792328913378: _SUSP, 1792328916159: _SUSP, 1792344676226: _SUSP, 1792344677325: _SUSP, 1792344675723: _SUSP, 1792344676724: _SUSP, 1792244864518: _SUSP, 1792244863022: _SUSP,
 1792244863368: _NIVEL, 1792244863743: _NIVEL, 1792244864091: _NIVEL,
 1792244854993: "Identificação do hipoglosso: Kenhub primeiro (1792697329074), uma verde por estrutura; o ID AnKing fica na reserva com o histórico.",
 1792244854643: "Identificação do abducente: Kenhub primeiro (1792697323927), uma verde por estrutura; o ID AnKing fica na reserva com o histórico.",
 1792244857819: "Identificação do pedúnculo cerebral: Kenhub primeiro (1792572870634), uma verde por estrutura; o ID AnKing fica na reserva com o histórico.",
 1792339386059: _NUM, 1792244855693: _NUM, 1792338897490: _NUM, 1792338904064: _NUM, 1792338899838: _NUM,
 1792339390665: "Músculo do III em card avulso: coberto pelo organizador 'músculos do olho por nervo'.",
 1792341106687: "Músculo do III em card avulso: coberto pelo organizador 'músculos do olho por nervo'.",
 1792697442030: "Natureza inibitória da saída de Purkinje: fisiologia do cerebelo; além disso o cloze trazia a alternativa 'excitatória ou inibitória'.",
 1792697442629: "Alvo das fibras trepadeiras: circuito cerebelar, fisiologia; a aula só pede que se lembrem as duas aferências.",
 1792697442829: "Alvo das fibras musgosas: circuito cerebelar, fisiologia; a aula só pede que se lembrem as duas aferências.",
 1792342681034: "Veia jugular interna no forame jugular: anatomia vascular da cabeça, não a saída dos nervos ensinada.",
 1792328915269: "Corno anterior pequeno por nível: identificação de nível por critérios não ensinados; os quatro cortes por nível cobrem o reconhecimento.",
})

AK_NOVOS[1481131279871] = "purkinje-alcool"
EXPLICITO.pop(1481131279871, None)
SUSPENSOS_OUTRAS = [
 (1790999833579, "Suspensa por Davi na UC08 (Motilidade II): V3 e mastigação já estão na reserva desta aula (1792697326126, 1792697326279)."),
 (1790999833829, "Suspensa por Davi na UC08: ação de cada músculo da mastigação é anatomia topográfica da cabeça, não a aula 03."),
 (1791023357268, "Plexo submucoso (entérico): outro sistema; a semelhança é só a palavra 'plexo'."),
 (1792244861445, "Identificação antiga do canal óptico, suspensa na reserva de 21/10; o Kenhub 1792697322826 cobre a estrutura."),
 (1792328910623, "Cauda equina já recuperada por 1792697127626 e pela identificação Kenhub; esta cópia tem fonte Step 2."),
]

# 09/11 — F-20261109-CLAUDE-01: AnKing HY 1–3 que ligam estrutura, nome e clínica entram
AK_NOVOS.update({"1480477387212": "ak-1480477387212", "1480477492660": "ak-1480477492660", "1480477509677": "ak-1480477509677", "1480477515744": "ak-1480477515744", "1480516731737": "ak-1480516731737", "1480516738724": "ak-1480516738724", "1481131302726": "ak-1481131302726", "1480447022304": "ak-1480447022304", "1480447029794": "ak-1480447029794", "1481771577462": "ak-1481771577462", "1473462260997": "ak-1473462260997", "1480612351879": "ak-1480612351879", "1480612357260": "ak-1480612357260", "1480612597831": "ak-1480612597831", "1480992359270": "ak-1480992359270", "1480995049190": "ak-1480995049190", "1480995241505": "ak-1480995241505", "1480995244743": "ak-1480995244743", "1480995247761": "ak-1480995247761", "1480995250290": "ak-1480995250290", "1480995252912": "ak-1480995252912", "1480995259226": "ak-1480995259226", "1480995262823": "ak-1480995262823", "1480995265833": "ak-1480995265833", "1480995268480": "ak-1480995268480", "1480995276659": "ak-1480995276659", "1481048531329": "ak-1481048531329", "1583772835785": "ak-1583772835785", "1483845104394": "ak-1483845104394", "1480876262839": "ak-1480876262839", "1481244547528": "ak-1481244547528", "1481244550452": "ak-1481244550452", "1481244744770": "ak-1481244744770", "1483903801337": "ak-1483903801337", "1480639972059": "ak-1480639972059", "1480639977379": "ak-1480639977379", "1480639982785": "ak-1480639982785", "1480640005605": "ak-1480640005605", "1480640067039": "ak-1480640067039", "1480640072229": "ak-1480640072229", "1480640077512": "ak-1480640077512", "1480874900668": "ak-1480874900668", "1480640304375": "ak-1480640304375", "1480640314529": "ak-1480640314529", "1480640319770": "ak-1480640319770", "1480640340625": "ak-1480640340625", "1480640343976": "ak-1480640343976", "1480640351009": "ak-1480640351009", "1483902025085": "ak-1483902025085", "1483903780789": "ak-1483903780789", "1483903791158": "ak-1483903791158", "1483903798760": "ak-1483903798760", "1480640382358": "ak-1480640382358", "1480640385742": "ak-1480640385742", "1480640388246": "ak-1480640388246", "1480876274187": "ak-1480876274187", "1480876279686": "ak-1480876279686", "1480876287869": "ak-1480876287869", "1480876298440": "ak-1480876298440", "1480876316829": "ak-1480876316829", "1480876320710": "ak-1480876320710", "1521560265284": "ak-1521560265284", "1480640416381": "ak-1480640416381", "1480908637718": "ak-1480908637718", "1480908720922": "ak-1480908720922", "1480995354262": "ak-1480995354262", "1481944803231": "ak-1481944803231", "1480640467724": "ak-1480640467724", "1480640469967": "ak-1480640469967", "1480640478299": "ak-1480640478299", "1483903803399": "ak-1483903803399", "1480640519181": "ak-1480640519181", "1480640527660": "ak-1480640527660", "1480640546367": "ak-1480640546367", "1483903805476": "ak-1483903805476", "1473733256463": "ak-1473733256463", "1480640598307": "ak-1480640598307", "1523476799779": "ak-1523476799779", "1572125602786": "ak-1572125602786", "1481130906976": "ak-1481130906976", "1481130924540": "ak-1481130924540", "1481131180829": "ak-1481131180829", "1481131190951": "ak-1481131190951", "1481131193845": "ak-1481131193845", "1481131197822": "ak-1481131197822", "1481131223840": "ak-1481131223840", "1481131226679": "ak-1481131226679", "1481131230368": "ak-1481131230368", "1481131276608": "ak-1481131276608", "1481131286173": "ak-1481131286173", "1481131289717": "ak-1481131289717"})
AK_NOVOS = {int(k): v for k, v in AK_NOVOS.items()}
