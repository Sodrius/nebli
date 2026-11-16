# Especificação — 05 Sistemas neurovegetativos (UC07 P1, Fisiologia; 26 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
# Pedido de Davi (15/11): fisiologia, não anatomia; completude e AnKing primeiro. Idioma: inglês (MEMORY §5, aula de fisiologia).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1])); _sys.path.insert(0, str(HERE))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, acervo  # todos os irmãos, cor pela rubrica

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
import json as _json
REESCRITA_MOTIVOS = _json.loads((HERE / "reescrita-motivos.json").read_text()) if (HERE / "reescrita-motivos.json").exists() else {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc07-fi05-20261115a"
SHORT = "uc07f05"
LESSON = "2026-uc07-fisiologia-05-sistemas-neurovegetativos"
DECK = "NEBLI::UC07::P1::Fisiologia::05 Sistemas neurovegetativos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 15/11/2026"
_IMGS = ["s04-nucleos", "s04-ganglios", "s11-olho", "s17", "s22", "s02", "s06", "s07", "s12", "s13", "s15", "s19", "s20", "s23", "s24", "s25"]
CLOZE_FIX = {  # lacuna do AnKing com mais de 3 palavras: parêntese/qualificador sai da lacuna (gate 7); registrado no RELATORIO-ANKING
 "ak1479351905395": [("{{c1::neural nicotinic (N<sub>N</sub>)}}", "{{c1::neural nicotinic}} (N<sub>N</sub>)")],
 "ak1479351960541": [("{{c1::muscle nicotinic (N<sub>M</sub>)}}", "{{c1::muscle nicotinic}} (N<sub>M</sub>)")],
 "ak1479351978082": [("{{c1::III, VII, IX, X::4}}", "{{c1::III}}, {{c1::VII}}, {{c1::IX}} and {{c1::X}}")],
 "ak1463081017996": [("{{c3::emission (testes to prostatic urethra)}}", "{{c3::emission}} (testes to prostatic urethra)")],
 "ak1481244568032": [("{{c1::ciliospinal center of Budge}}", "ciliospinal {{c1::center of Budge}}")],
 "ak1470929374412": [("{{c1::β<sub>1</sub> adrenergic receptor}}", "{{c1::β<sub>1</sub>}} adrenergic receptor")],
 "ak1470929422314": [("{{c1::M<sub>2</sub> muscarinic receptor::specific}}", "{{c1::M<sub>2</sub>::specific}} muscarinic receptor")],
 "ak1470929377630": [("{{c1::funny current (I<sub>f</sub>)}}", "{{c1::funny current}} (I<sub>f</sub>)")],
 "ak1470929429000": [("{{c1::funny current (I<sub>f</sub>)}}", "{{c1::funny current}} (I<sub>f</sub>)")],
 "ak1582766850369": [("{{c1::M<sub>3</sub> and β<sub>3</sub>::2}}", "{{c1::M<sub>3</sub>}} and {{c1::β<sub>3</sub>}}")],
}
STRIP_IMG = {"ak1481244521151": ["346a08c3e45da1db09689c5a639b3d0a.jpg"]}  # duas figuras do mesmo reflexo: fica a da lâmina 12
MEDIA = {f"uc07f05-{s}.jpg": f"img/uc07f05-{s}.jpg" for s in _IMGS}
IMG = lambda s, w=700: f'<img src="uc07f05-{s}.jpg" style="width:100%;max-width:{w}px;height:auto">'
BUSCA = ("Três caminhos (15/11/2026): seções de recurso do AnKing (B&B Autonomic I/II/Receptors, Costanzo Autonomic, First Aid "
         "Autonomic receptors e second messengers, Pupillary control, Baroreceptors, Pacemaker AP, Micturition, Male sexual response); "
         "palavra-chave em AnKing e Referências Externas (busca/anking.txt, busca/anking2.txt, 35 consultas); notas NEBLI vivas "
         "(160 notas com termos do SNA). ")
EXCLUIDOS = [
 (1520717768604, "glândula sudorípara colinérgica: repete 1479351933870"),
 (1475115092818, "M2 reduz condução no nó AV: repete 1470929487277"),
 (1477011423804, "α1 contrai o dilatador: repete 1481244501720"),
 (1462043410108, "medula adrenal secreta NE e E: dito no 1479351938750 e no verso"),
 (1520717686972, "medula adrenal sem fibra pós-ganglionar: dito pelo 1479351731008"),
 (1479351970168, "somático inerva músculo esquelético: trivial, já no 1479351952248"),
 (1605121455654, "ACh só em pré simpáticas e parassimpáticas: lista incompleta (ignora sudoríparas)"),
 (1614188861186, "fibra B só para pré-ganglionar simpática: incompleto; o autoral fibras-bc diz as duas divisões"),
 (1694746343920, "fibra C em dois grupos: mistura dor (outra aula)"),
 (1590395995211, "C amielínica (MCAT): dito no fibras-bc"),
 (1476919634500, "antimuscarínico dilata a pupila: farmacologia (UC19)"),
 (1481244553107, "músculo ciliar parassimpático: acomodação não foi dada na aula"),
 (1481244619966, "Marcus Gunn: clínica fora da aula"),
 (1481244635738, "pupila de Adie: clínica fora da aula"),
 (1477011446072, "agonista α2 simpatolítico: farmacologia (UC19)"),
 (1471378832213, "Valsalva: manobra clínica fora da aula"),
 (1472147398832, "reflexo de Cushing: clínica fora da aula"),
 (1475704516937, "dopamina renal: fora da aula"),
 (1520717800484, "dopamina na vasculatura renal: fora da aula"),
 (1480550273823, "bexiga atônica: clínica além do que a aula deu"),
 (1476919709210, "oxibutinina: farmacologia (UC19)"),
 (1463080993949, "NO na ereção: detalhe molecular além da aula"),
 (1463081022744, "expulsão pelo pudendo: além do que a aula deu"),
 (1461857362486, "IP3 libera Ca2+: a cadeia Gq já está no 1461857325591"),
 (1477011497450, "β aumenta AMPc: dito no 1477011384108 e no 1461857237570"),
 (1471378699716, "barorreflexo rápido: geral, a cadeia já está nos cinco do barorreflexo"),
 (1471378730249, "menos estiramento, menos disparo: implícito no 1471378736900"),
 (1689819600891, "organizador Ankisthesia com lacunas de 4+ palavras; o sinapses-org cobre onde está cada receptor colinérgico"),
 (1481244565184, "pergunta com as duas alternativas visíveis (resposta na frente); 1481244501720 e o verso cobrem"),
 (1471378769962, "resposta visível na frente (decreased … decreased); vira linha do verso do 1471378736900"),
 (1470929374412, "β1 aumenta a FC: repete 1477011505650 (revisor)"),
 (1702498978551, "cadeia simpática T1–L2 (Ankisthesia): repete o organizador NEBLI 1792328914296"),
]
FORA_DO_RECORTE = []
A_ = "A-uc07f05"
L = dict(lesson=LESSON, run_id=RUN_ID)


def AK(nid, cod, slide, alvo, motivo, itens, **kw):
    r = acervo(nid, cod, A_, alvo, slide, motivo, itens=itens, **L, **kw)
    r.setdefault("itens", itens)  # acervo() devolve sh() da cópia NEBLI viva sem repassar os itens
    return r


def SH(nid, cor, slide, alvo, motivo, itens):
    return sh(nid, cor, A_, alvo, slide, motivo, itens=itens)


LAC_FIB = "busquei 'type B', 'type C fiber', 'B fibers', 'C fibers', preganglionic, postganglionic em AnKing e externos: Ankisthesia 1614188861186 e 1694746343920 só falam do simpático, MCAT 1590395995211 só da C amielínica; nenhum liga B = pré e C = pós nas duas divisões"
LAC_VES = "busquei 'dense core', 'small granular vesicles', 'large dense', vesicles sympathetic em AnKing e externos: só grânulos da célula cromafim (Histology 1702063495254); nenhum card compara as vesículas pós-ganglionares"
LAC_NUC = "busquei 'superior salivatory', 'inferior salivatory', Edinger, 'dorsal motor nucleus': AnKing tem só Edinger-Westphal (1480874846801) e núcleo dorsal do vago (1480875922836); os salivatórios não têm card"
LAC_GAN = "busquei 'otic ganglion', 'pterygopalatine ganglion', 'submandibular ganglion', 'ciliary ganglion': AnKing liga nervo → glândula (1480640469967, 1480640382358, 1480640379964) sem o gânglio; só IO do AnatoKing/Kenhub (anatomia)"
LAC_EPS = "busquei 'slow EPSP', 'fast EPSP', nicotinic ganglia: nenhum card no AnKing nem nos externos fala do potencial lento muscarínico no gânglio"
LAC_INS = "busquei insulin com M3, 'M 3', acetylcholine, vagus: AnKing tem α2 (1477011463650) e β2 (1477011561690) na ilhota, nenhum card da ACh/M3 estimulando a insulina"
LAC_DIF = "busquei 'mass discharge', diffuse, localized, sympathetic parasympathetic em AnKing e externos: nenhum card explica difuso × localizado pela divergência e pelo gânglio"
LAC_SOS = "busquei 'arrector pili', piloerect*, 'sweat glands' sympathetic: AnKing só traz piloereção na abstinência de opioide e a ACh da sudorípara; nenhum diz que os dois só têm inervação simpática"
LAC_TON = "busquei miosis, Horner, sympathetic pupil, tonic: AnKing tem a tríade de Horner (1480876192896) e as vias, nenhum explica a miose pela ação tônica sem oposição"
LAC_VAG = "busquei 'vagal tone', 'intrinsic heart rate', 'intrinsic rate': AnKing e Ankisthesia só em contexto clínico (coração transplantado, anticolinérgico); nenhum dá o tônus vagal de repouso"
LAC_INT = "busquei epinephrine/acetylcholine gut smooth muscle, spike, slow waves: nenhum card do efeito dos mediadores no potencial e na tensão do músculo liso intestinal"
LAC_PER = "busquei peristal*, 'law of the intestine', ascending/descending interneuron: AnKing tem IPAN e 5-HT (1482022183423) e o propósito da peristalse; nenhum diz onde contrai e onde relaxa"
LAC_ENT = "busquei enteric com sensory, interneuron, IPAN: NEBLI 1790999268481 diz que o entérico funciona sozinho, sem dizer que o gânglio entérico tem sensorial e interneurônio, ao contrário dos outros gânglios"
LAC_BEX = "busquei 'pontine storage', 'pontine micturition', hypogastric, 'pelvic nerve' detrusor: AnKing tem os centros sacral, pontino e frontal (1525227915557, 1525227953851, 1525228058802) sem a fase de enchimento nem os nervos de cada fase"
LAC_ARC = "busquei 'autonomic reflex', hypothalamus autonomic, 'solitary nucleus': AnKing tem o núcleo solitário (1480875939846); nenhum card monta o arco aferente → centro → pré → gânglio → pós → efetor com o hipotálamo"
LAC_RG = "busquei Gq, Gi, Gs com α1, α2, β, M1, M2, M3: AnKing tem um card por receptor (7 pares avulsos); nenhum organizador reúne receptor × proteína G (maior risco de leech, revisor)"
LAC_DEF = "busquei defecation, 'lumbosacral', pelvic pathways, 'pelvic splanchnic' colon: AnKing tem só vago e esplâncnicos pélvicos ao TGI (1482021615074); nenhum diz o centro lombossacral da defecação"
LAC_GLI = "busquei glycogenolysis com β2, epinephrine liver, sympathetic glucose: Costanzo traz β2 → gliconeogênese (1477011554587), nenhum card da glicogenólise hepática pela adrenalina"
LAC_DIS = "busquei dysautonomia, 'autonomic failure', 'autonomic neuropathy', 'orthostatic hypotension': só a neuropatia diabética (1584389618617) e hipotensão por fármaco; nenhum card da disautonomia geral da lâmina 26"
LAC_ORG = "organizador da lâmina 2: os AnKing 1479351905395, 1479351914338 e 1479351919381 dizem cada sinapse isolada; nenhum reúne as três sinapses da figura"

CARDS = [
 # ── B2 · Organização: vias, fibras, origem, gânglios (lâminas 2–4)
 SH(1793966747225, "verde", 2, "eferência visceral = SNA", "item da apostila; nota NEBLI viva da UC07 Anatomia 01", ["A-SNV"]),
 AK(1479351952248, "A-aula", 2, "somático: um neurônio", "lâmina 2 compara um neurônio (somático) com dois (autônomo)", ["L2", "BEAR-DISSIN"]),
 AK(1479351886706, "V-pilar", 2, "SNA: dois neurônios", "lâmina 2: via de dois neurônios", ["L2", "BEAR-DISSIN"]),
 AK(1479351891401, "A-aula", 2, "pré-ganglionar no SNC", "lâmina 2 e Bear p492", ["L2", "BEAR-DISSIN"]),
 AK(1479351896609, "A-aula", 2, "pós-ganglionar no SNP", "lâmina 2 e Bear p492", ["L2", "BEAR-DISSIN"]),
 au("fibras-bc", 'Autonomic <b>preganglionic</b> axons are lightly myelinated type {{c1::B}} fibers, while <b>postganglionic</b> axons are unmyelinated type {{c1::C}} fibers',
    "A-aula", A_, "fibras B e C", 2, "lâmina 2 dá as velocidades de cada fibra", itens=["L2b"], lacuna=LAC_FIB,
    extra="Myelin speeds conduction, so the thin unmyelinated postganglionic C fibers (0.5 to 2 m/s) are the slowest link of the relay.<br>B fibers run at 3 to 15 m/s; the somatic motor axon is a thick myelinated A fiber (80 to 120 m/s).<br><br>"),
 au("sinapses-org", ORG('<b>Transmitter and receptor</b> at each autonomic synapse:<br><br>- ganglion, <b>both</b> divisions: acetylcholine on {{c1::nicotinic}} receptors<br>- <b>parasympathetic</b> target: acetylcholine on {{c1::muscarinic}} receptors<br>- most <b>sympathetic</b> targets: {{c2::norepinephrine}} on adrenergic receptors'),
    "V-pilar", A_, "transmissor e receptor em cada sinapse", 2, "figura central da lâmina 2", itens=["L2c", "R-COLINADR"], lacuna=LAC_ORG,
    extra="Sweat glands are the sympathetic exception: acetylcholine on muscarinic receptors.<br>The ganglionic nicotinic receptor (N<sub>N</sub>) differs from the one at the skeletal neuromuscular junction (N<sub>M</sub>).<br><br>" + IMG("s02")),
 AK(1479351901077, "A-aula", 2, "toda pré libera ACh", "lâmina 2", ["L2c", "R-COLINADR"]),
 AK(1479351905395, "A-aula", 2, "ACh pré em N_N", "lâmina 2 (receptor nicotínico do gânglio)", ["L2c"]),
 AK(1479351960541, "A-aula", 2, "somático: N_M", "lâmina 2 (o asterisco do nicotínico: muscular × ganglionar)", ["L2", "L2c"]),
 AK(1479351910097, "A-aula", 2, "pós parassimpática libera ACh", "lâmina 2", ["L2c", "R-COLINADR"]),
 AK(1479351914338, "A-aula", 2, "ACh pós em receptor M", "lâmina 2", ["L2c"]),
 AK(1479351919381, "A-aula", 2, "pós simpática libera NE", "lâmina 2", ["L2c", "R-COLINADR"]),
 SH(1794791913841, "rosa", 2, "vesículas granulares (PT)", "card PT vivo da prova (apostila p33)", ["A-VESIC"]),
 SH(1794791912794, "azul", 2, "sudorípara colinérgica", "card PT vivo da sessão da prova UC07 (16/11) com o mesmo AnKing; associado em vez de duplicar", ["A-COLIN", "R-COLINADR", "P2023Q15"]),
 au("eps-ganglio", 'In an <b>autonomic ganglion</b>, acetylcholine gives a <u>fast</u> excitatory postsynaptic potential through {{c1::nicotinic}} receptors and a <u>slow</u> one through {{c1::muscarinic}} receptors',
    "R-detalhe", A_, "EPSP rápido e lento no gânglio", 2, "apostila p35 e Bear p497", itens=["A-NICMUSC"], lacuna=LAC_EPS,
    extra="Nicotinic receptors are ion channels, so the fast potential usually fires the postganglionic neuron.<br>Muscarinic receptors work through G proteins, so the slow potential appears with repeated firing and tunes excitability.<br><br>"),
 SH(1794791913690, "azul", 3, "pré curta/longa", "card PT vivo da sessão da prova UC07 (16/11) com o mesmo AnKing; associado em vez de duplicar", ["A-FIBRAS"]),
 AK(1479351989406, "A-aula", 3, "gânglios paravertebrais", "lâmina 3 (cadeia simpática)", ["L3"]),
 AK(1479351996457, "A-aula", 3, "pré-vertebrais pelos esplâncnicos", "lâmina 3 (gânglios celíaco e mesentéricos)", ["L3"]),
 AK(1479351731008, "A-aula", 3, "cromafim = pós-ganglionar modificado", "lâmina 3 (medula adrenal) e apostila p35", ["L3", "A-SUPRARRENAL"]),
 AK(1479351938750, "A-aula", 3, "medula adrenal: neuro-humoral", "apostila p35, Bear p497", ["A-SUPRARRENAL", "L3"]),
 AK(1479351978082, "V-prova", 3, "nervos cranianos parassimpáticos", "lâmina 3; exercício q10", ["L3b", "E10"]),
 AK(1479351982427, "V-prova", 3, "parassimpático sacral S2–S4", "lâmina 3; exercício q10", ["L3b", "E10"]),
 SH(1792447783666, "azul", 4, "simpático toracolombar", "card PT vivo da sessão da prova UC07 (16/11) com o mesmo AnKing; associado em vez de duplicar", ["L4", "E10"]),
 SH(1792447781790, "azul", 4, "parassimpático craniossacral", "card PT vivo da sessão da prova UC07 (16/11) com o mesmo AnKing; associado em vez de duplicar", ["L4", "E10"]),
 SH(1792328914296, "azul", 4, "corno lateral T1–L2", "nota NEBLI viva da UC07 Anatomia 03; monitoria e exercício q10", ["R-CORNO", "E10", "L4"]),
 au("nucleos-parassimp", ORG('<b>Brainstem parasympathetic</b> nuclei and their nerves:<br><br>- Edinger-Westphal nucleus: oculomotor nerve<br>- <b>superior</b> salivatory nucleus: {{c1::facial}} nerve<br>- <b>inferior</b> salivatory nucleus: {{c1::glossopharyngeal}} nerve<br>- dorsal motor nucleus: vagus nerve'),
    "A-aula", A_, "núcleo → nervo craniano", 4, "lâmina 4 (coluna da esquerda)", itens=["L4b"], lacuna=LAC_NUC,
    extra="Superior salivatory fibers reach the lacrimal, submandibular and sublingual glands.<br>Inferior salivatory fibers reach the parotid.<br><br>" + IMG("s04-nucleos")),
 AK(1480874846801, "A-aula", 4, "Edinger-Westphal → III", "lâmina 4", ["L4b"]),
 AK(1480875922836, "A-aula", 4, "núcleo dorsal do vago → vísceras", "lâmina 4", ["L4b", "L17"]),
 au("ganglios-olho-lacrimal", ORG('<b>Cranial parasympathetic</b> ganglia, eye and tears:<br><br>- <b>pupil sphincter</b> (oculomotor nerve): {{c1::ciliary}} ganglion<br>- <b>lacrimal gland</b> (facial nerve): {{c1::pterygopalatine}} ganglion'),
    "A-aula", A_, "gânglio craniano por alvo (olho, lágrima)", 4, "lâminas 3, 4 e 11", itens=["L4b", "L11"], lacuna=LAC_GAN,
    extra="Each cranial ganglion lies next to its target, so the postganglionic fiber is short.<br><br>" + IMG("s11-olho")),
 au("ganglios-saliva", ORG('<b>Cranial parasympathetic</b> ganglia for saliva:<br><br>- glands under the <b>jaw and tongue</b> (facial nerve): {{c1::submandibular}} ganglion<br>- <b>parotid gland</b> (glossopharyngeal nerve): {{c1::otic}} ganglion'),
    "V-prova", A_, "gânglio craniano por alvo (saliva)", 4, "lâmina 4; exercício q12 (parótida: IX e gânglio ótico)", itens=["L4b", "E12"], lacuna=LAC_GAN,
    extra="The otic ganglion sits just below the foramen ovale, and its fibers reach the parotid with the auriculotemporal nerve.<br><br>" + IMG("s04-ganglios")),
 AK(1480640469967, "V-prova", 4, "IX → parótida", "exercício q12", ["E12", "L4b"]),
 AK(1480640382358, "A-aula", 4, "VII → submandibular e sublingual", "lâmina 4", ["L4b", "L11"]),
 AK(1480640379964, "A-aula", 4, "VII → lacrimal", "lâminas 4 e 11 (lágrimas)", ["L4b", "L11"]),
 AK(1482021615074, "A-aula", 4, "vago e esplâncnicos pélvicos ao TGI", "lâminas 3–4 e 22", ["L3b", "L22"]),
 # ── B3 · Receptores e segundos mensageiros (lâminas 5–9)
 AK(1477005434793, "V-pilar", 7, "α1 → Gq", "lâmina 7", ["L7"]),
 AK(1477011377426, "V-pilar", 5, "α2 → Gi", "lâminas 5 e 7", ["L5", "L7"]),
 AK(1477011384108, "V-pilar", 7, "β → Gs", "lâmina 7", ["L7"], extra_add=IMG("s07")),
 au("receptores-g", ORG('<b>Autonomic receptors</b> by coupled G-protein:<br><br>- α<sub>1</sub> and muscarinic M1, M3: {{c1::Gq}}<br>- α<sub>2</sub> and muscarinic M2: {{c1::Gi}}<br>- β<sub>1</sub>, β<sub>2</sub> and β<sub>3</sub>: {{c1::Gs}}'),
    "V-pilar", A_, "receptor × proteína G", 7, "lâminas 5–7; absorve o cruzamento receptor × proteína G (risco de leech)", itens=["L5", "L6", "L7"], lacuna=LAC_RG,
    extra="Gq raises IP<sub>3</sub>, DAG and Ca<sup>2+</sup>; Gi lowers cAMP; Gs raises cAMP.<br>Odd muscarinic receptors use Gq and even ones use Gi.<br><br>"),
 AK(1461857325591, "A-aula", 7, "Gq → PLC → DAG e IP3", "lâmina 7 (efetores do α1)", ["L7"]),
 AK(1461857237570, "A-aula", 7, "Gs → adenilato ciclase → AMPc", "lâmina 7 (efetores do β)", ["L7"]),
 AK(1477011451449, "A-aula", 7, "α2 ↓AMPc", "lâmina 7 (efetor do α2)", ["L7"]),
 AK(1475114975445, "A-aula", 6, "M1 → Gq", "lâminas 5 e 6", ["L5", "L6"], extra_add="M5 also couples to Gq, so the odd muscarinic receptors (M1, M3, M5) use Gq."),
 AK(1475114980575, "V-pilar", 6, "M2 → Gi", "lâmina 6", ["L6"], extra_add="M4 also couples to Gi, so the even muscarinic receptors (M2, M4) use Gi.<br><br>" + IMG("s06")),
 AK(1475114985396, "V-pilar", 6, "M3 → Gq", "lâmina 6", ["L6"]),
 SH(1794547841755, "azul", 6, "M2: βγ abre K+", "nota NEBLI viva da UC01 24 (Gi do M2 no coração)", ["L6", "L15"]),
 AK(1477011456345, "V-prova", 9, "α2 pré-sináptico inibe liberação", "prova P1 Turma A q18 B; lâmina 9 (α2 Gi)", ["P1Q18B", "L5"]),
 AK(1477011505650, "V-pilar", 8, "β1 no nó SA ↑FC", "lâmina 8 (cronotropismo)", ["L8"]),
 AK(1477011522197, "A-aula", 8, "β1 ↑renina", "lâmina 8", ["L8"]),
 AK(1477011528602, "V-pilar", 8, "β2 broncodilata", "lâmina 8", ["L8"]),
 AK(1477011534590, "A-aula", 8, "β2 vasodilata coronária e músculo", "lâmina 8", ["L8"]),
 au("glicogenolise-b2", 'In the <b>liver</b>, epinephrine acts on β<sub>2</sub> receptors to start {{c1::glycogenolysis}}, so fight or flight releases glucose into the blood',
    "A-aula", A_, "β2 → glicogenólise", 8, "lâminas 8, 10 e 14 (libera glicose)", itens=["L8", "L10"], lacuna=LAC_GLI,
    extra="Sympathetic activity also holds back insulin (α<sub>2</sub> in the β cell), so the glucose stays high.<br><br>"),
 AK(1520718315885, "A-aula", 8, "β3: lipólise, termogênese, bexiga", "lâmina 8 (coluna do β3)", ["L8"]),
 AK(1477011463650, "A-aula", 9, "α2 ↓insulina", "lâmina 9", ["L9"]),
 au("insulina-m3", 'In pancreatic <b>β cells</b>, <u>vagal</u> acetylcholine increases insulin release through muscarinic {{c1::M3}} receptors',
    "A-aula", A_, "M3 ↑insulina", 9, "lâmina 9", itens=["L9"], lacuna=LAC_INS,
    extra="M3 is coupled to Gq, which raises Ca<sup>2+</sup> and PKC activity and amplifies glucose-triggered secretion.<br>Sympathetic norepinephrine on α<sub>2</sub> receptors (Gi) lowers cAMP, so stress keeps glucose high.<br><br>"),
 # ── B4 · Funções gerais (lâmina 10)
 AK(1555110420404, "V-pilar", 10, "simpático: luta ou fuga", "lâmina 10 e Bear p494", ["L10", "BEAR-RECIP"], origin="MCAT"),
 AK(1555110507982, "V-pilar", 10, "parassimpático: repouso e digestão", "lâmina 10 e Bear p494", ["L10", "BEAR-RECIP"], origin="MCAT"),
 au("difuso-localizado", 'One preganglionic neuron <b>diverging</b> onto many postganglionic neurons far from the organs makes {{c1::sympathetic}} effects widespread, while ganglia <b>beside the organ</b> keep {{c1::parasympathetic}} effects local',
    "A-aula", A_, "difuso × localizado", 10, "apostila p34 e Machado p128", itens=["A-DIFUSO"], lacuna=LAC_DIF,
    extra="Adrenal epinephrine in the blood spreads the sympathetic response even further (Cannon's fight or flight).<br><br>"),
 au("so-simpatico", '<b>Sweat glands</b> and arrector pili muscles receive only {{c1::sympathetic}} innervation',
    "R-detalhe", A_, "órgãos só simpáticos", 10, "Machado p128", itens=["MACH-SOSIMP"], lacuna=LAC_SOS,
    extra="With a single input, they are controlled by raising or lowering sympathetic firing, not by a balance of two divisions.<br><br>"),
 AK(1482030295480, "V-pilar", 10, "parassimpático ↑saliva", "lâminas 10–11", ["L11", "MACH-SALIV"]),
 AK(1482030303363, "A-aula", 10, "simpático também ↑saliva", "Machado p128 (exceção ao antagonismo)", ["MACH-SALIV"]),
 AK(1463080277746, "A-aula", 10, "ereção: parassimpático", "Bear p495; Machado p129", ["BEAR-SEXO"]),
 AK(1463081017996, "A-aula", 10, "emissão: simpático", "Bear p495; Machado p129", ["BEAR-SEXO"]),
 # ── B5 · Pupila (lâminas 11–13)
 AK(1481244501720, "A-aula", 11, "dilatador: α1", "lâmina 11", ["L11"], extra_add="The dilator is under sympathetic control; α<sub>1</sub> contraction pulls the iris open (mydriasis)."),
 AK(1481244513904, "V-pilar", 11, "esfíncter: parassimpático", "lâmina 11", ["L11"]),
 AK(1481244494057, "A-aula", 11, "esfíncter: M3", "lâmina 11", ["L11"]),
 AK(1481244516688, "A-aula", 12, "reflexo: II → pré-tectal", "lâmina 12", ["L12"]),
 AK(1481244521151, "A-aula", 12, "pré-tectal → EW bilateral", "lâmina 12", ["L12"], extra_add="Because each pretectal nucleus reaches both Edinger-Westphal nuclei, light in one eye constricts both pupils (consensual reflex).<br><br>" + IMG("s12", 600)),
 AK(1481244526955, "A-aula", 12, "EW → gânglio ciliar pelo III", "lâmina 12", ["L12"]),
 AK(1481244531227, "A-aula", 12, "ciliares curtos → esfíncter", "lâmina 12", ["L12"]),
 AK(1481244547528, "A-aula", 12, "aferência: II", "lâmina 12", ["L12"]),
 SH(1794245972791, "azul", 12, "eferência: III", "nota NEBLI viva da UC07 Anatomia 03", ["L12"]),
 AK(1481244568032, "A-aula", 13, "1º neurônio: hipotálamo → Budge", "lâmina 13", ["L13", "MACH-HORNER"]),
 AK(1481244590462, "A-aula", 13, "2º: T1 → gânglio cervical superior", "lâmina 13; Machado p136", ["L13", "MACH-HORNER"]),
 AK(1481244602969, "A-aula", 13, "3º: com a carótida interna", "lâmina 13; Machado p136", ["L13", "MACH-HORNER"]),
 AK(1481244607505, "A-aula", 13, "ciliares longos → dilatador", "lâmina 13", ["L13"]),
 au("pupila-tonica", 'Both autonomic inputs to the <b>pupil</b> are <u>active all the time</u> (tonic), so cutting the sympathetic pathway leaves the sphincter unopposed and causes {{c1::miosis}}',
    "V-prova", A_, "ação tônica: lesão simpática → miose", 13, "lâmina 13 (ação tônica); exercício q11; Machado p137", itens=["L13b", "E11", "MACH-HORNER"], lacuna=LAC_TON,
    extra="Pupil size at any moment is the balance between the two tonic inputs.<br>Losing the parasympathetic side (oculomotor nerve) gives the opposite, a dilated pupil.<br><br>" + IMG("s13", 550)),
 AK(1480876192896, "V-prova", 13, "Horner: ptose, miose, anidrose", "exercício q11", ["E11", "MACH-HORNER"]),
 # ── B6 · Coração (lâminas 14–17)
 AK(1470929422314, "V-pilar", 14, "parassimpático ↓FC via M2", "lâmina 14", ["L14", "L16"]),
 AK(1608334829299, "A-aula", 14, "simpático cardíaco T1–T4", "lâmina 14 (pré-ganglionares torácicos)", ["L14"], origin="Ankisthesia"),
 AK(1608334798642, "A-aula", 14, "parassimpático: átrios e condução", "lâmina 16 (M2 reduz)", ["L14", "L16"], origin="Ankisthesia"),
 AK(1470880383058, "V-pilar", 15, "fase 4 define a FC", "lâmina 15", ["L15"]),
 AK(1470929377630, "V-pilar", 15, "β1 ↑If → fase 4 mais rápida", "lâmina 15", ["L15"]),
 AK(1470929429000, "V-pilar", 15, "M2 ↓If → fase 4 mais lenta", "lâmina 15", ["L15"], extra_add="Vagal stimulation (A) slows the pacemaker and sympathetic stimulation (B) speeds it.<br><br>" + IMG("s15", 500)),
 AK(1471224519538, "V-pilar", 16, "β1 ↑contratilidade", "lâmina 16 (inotropismo)", ["L16", "L8"], extra_add="β1 also speeds relaxation (lusitropy), so diastole still fills a faster heart."),
 AK(1470929480095, "A-aula", 16, "simpático ↑condução", "lâmina 16 (dromotropismo)", ["L16"]),
 AK(1470929487277, "A-aula", 16, "parassimpático ↓condução", "lâmina 16", ["L16"]),
 AK(1471224590406, "A-aula", 16, "M2 ↓contratilidade atrial", "lâmina 16", ["L16"]),
 SH(1794791913093, "azul", 17, "barorreceptores", "card PT vivo da sessão da prova UC07 (16/11) com o mesmo AnKing; associado em vez de duplicar", ["L17", "A-BARO"]),
 SH(1794791913241, "azul", 17, "seio carotídeo → NTS pelo IX (PT)", "card PT vivo da prova; o AnKing 1471378716219 tem cópia em inglês na Anatomia 03", ["L17", "A-NTS"]),
 AK(1471378716219, "A-aula", 17, "seio carotídeo → NTS pelo IX", "lâmina 17; apostila p37", ["L17", "A-NTS"]),
 AK(1471378723785, "A-aula", 17, "arco aórtico → NTS pelo X", "lâmina 17; apostila p37", ["L17", "A-NTS"]),
 AK(1471378736900, "V-pilar", 17, "↓disparo → ↑simpático", "apostila p36", ["A-BARO", "L17"]),
 AK(1480875939846, "A-aula", 17, "núcleo solitário: aferência visceral", "lâmina 17; Bear p496", ["A-NTS", "BEAR-NTS"]),
 au("tonus-vagal", 'At rest, tonic <b>vagal</b> activity holds the heart rate near {{c1::70}} bpm, below the intrinsic rate of the sinoatrial node, about {{c2::100}} bpm',
    "A-aula", A_, "ação tônica vagal no coração", 17, "lâmina 17 (ação tônica)", itens=["L17"], lacuna=LAC_VAG,
    extra="Blocking or cutting the vagus raises the resting rate toward the intrinsic rate.<br>A transplanted, denervated heart beats near that rate.<br><br>" + IMG("s17", 600)),
 # ── B7 · Intestino e sistema entérico (lâminas 18–22)
 SH(1794520545076, "azul", 18, "vago estimula motilidade", "nota NEBLI viva da UC08 Motilidade I; prova 2023 q15", ["L18", "P2023Q15"]),
 SH(1790999269107, "azul", 18, "simpático inibe motilidade, contrai esfíncteres", "nota NEBLI viva da UC08 Motilidade I", ["L18"]),
 AK(1477011431858, "A-aula", 18, "α1 contrai esfíncteres", "lâminas 18 e 23", ["L18", "L23"]),
 au("intestino-ach-epi", 'In <b>gut smooth muscle</b>, ACh depolarizes the membrane so more {{c1::spike potentials}} fire and tension rises, while epinephrine hyperpolarizes it and tension falls',
    "A-aula", A_, "efeito de ACh e adrenalina no músculo liso", 19, "lâmina 19 (registro de tensão e potencial)", itens=["L19"], lacuna=LAC_INT,
    extra="Spikes ride on the slow waves, and each burst of spikes produces a contraction.<br><br>" + IMG("s19")),
 AK(1482022183423, "A-aula", 20, "IPAN dispara a peristalse", "lâmina 20 (IPAN)", ["L20"]),
 au("peristaltico", 'In the <b>peristaltic reflex</b>, distension makes the gut contract on the {{c1::oral}} side of the bolus and relax on the {{c1::anal}} side',
    "V-pilar", A_, "reflexo peristáltico", 20, "lâmina 20", itens=["L20"], lacuna=LAC_PER,
    extra="Ascending interneurons drive excitatory motor neurons (ACh, substance P).<br>Descending interneurons drive inhibitory motor neurons (NO, VIP).<br><br>" + IMG("s20")),
 SH(1794520557444, "azul", 20, "motor excitatório ACh, inibitório VIP", "nota NEBLI viva da UC08 Motilidade I", ["L20"]),
 SH(1790999269232, "rosa", 20, "reflexo curto intramural", "nota NEBLI viva da UC08 Motilidade I", ["L20"]),
 SH(1790999268605, "azul", 21, "mioentérico entre as musculares", "nota NEBLI viva da UC08 Motilidade I", ["L21"]),
 SH(1790979864785, "azul", 21, "mioentérico: motilidade", "nota NEBLI viva da UC08 Estrutura do estômago", ["L21"]),
 SH(1790999268731, "azul", 21, "submucoso: posição", "nota NEBLI viva da UC08 Motilidade I", ["L21"]),
 SH(1790979864034, "azul", 21, "submucoso: secreção e fluxo", "nota NEBLI viva da UC08 Estrutura do estômago", ["L21", "L20b"]),
 SH(1790999268481, "azul", 21, "entérico funciona sozinho", "nota NEBLI viva da UC08 Motilidade I; Bear p496", ["BEAR-ENT", "L21"]),
 au("enterico-sensorial", '<b>Sympathetic and parasympathetic</b> ganglia are relays made only of {{c1::postganglionic}} motor neurons, whereas <b>enteric</b> ganglia also contain sensory neurons and interneurons',
    "A-aula", A_, "gânglio entérico tem circuito completo", 21, "apostila p35; Bear p495", itens=["A-ENTERICO", "BEAR-ENT"], lacuna=LAC_ENT,
    extra="Enteric ganglia hold the full reflex circuit, so the gut can run reflexes with no input from the CNS.<br>The enteric system has about as many neurons as the spinal cord.<br><br>"),
 SH(1790999268857, "azul", 22, "simpático e vago fazem sinapse nos plexos", "nota NEBLI viva da UC08 Motilidade I", ["L22"]),
 au("centro-defecacao", 'The <b>distal colon and rectum</b> get parasympathetic input through the pelvic pathway from the lumbosacral {{c1::defecation}} center',
    "A-aula", A_, "via pélvica e centro da defecação", 22, "lâmina 22", itens=["L22"], lacuna=LAC_DEF,
    extra="The vagus supplies the upper gut, so the pelvic nerves take over below the transverse colon.<br>Sympathetic fibers from the thoracolumbar cord inhibit motility and contract the sphincters.<br><br>" + IMG("s22", 500)),
 # ── B8 · Bexiga (lâminas 23–24)
 AK(1582766850369, "V-pilar", 23, "detrusor: M3 e β3", "lâmina 23", ["L23"], extra_add=IMG("s23", 450)),
 AK(1582766763910, "A-aula", 23, "esfíncter interno: α1", "lâmina 23", ["L23"]),
 AK(1582766838962, "A-aula", 23, "esfíncter externo: nicotínico", "lâmina 23", ["L23"]),
 AK(1525227915557, "A-aula", 24, "centro sacral contrai a bexiga", "lâmina 24", ["L24"]),
 SH(1794791912944, "azul", 24, "centro pontino da micção", "card PT vivo da sessão da prova UC07 (16/11) com o mesmo AnKing; associado em vez de duplicar", ["L24"]),
 AK(1525228058802, "A-aula", 24, "córtex regula os centros", "lâmina 24 (córtex inibe)", ["L24"]),
 au("bexiga-fases", ORG('<b>Bladder</b> nerves by phase:<br><br>- <b>filling</b>: the pontine storage center keeps the {{c1::hypogastric}} and pudendal nerves active<br>- <b>voiding</b>: the pontine micturition center drives the {{c2::pelvic}} nerve'),
    "V-pilar", A_, "enchimento × esvaziamento", 24, "lâmina 24; apostila p36", itens=["L24", "L23"], lacuna=LAC_BEX,
    extra="Hypogastric is sympathetic (relaxes the detrusor, closes the outlet); pudendal is somatic (external sphincter); pelvic is parasympathetic (contracts the detrusor).<br>Voiding starts when the periaqueductal gray relays bladder afferents to the micturition center; the cortex allows or blocks it.<br><br>" + IMG("s24", 600)),
 AK(1480550174321, "A-aula", 24, "lesão acima do sacral: bexiga espástica", "apostila p36 (reflexo mantido, controle voluntário perdido)", ["A-MICCAO"],
    extra_add="The sacral reflex survives, but the link to the pontine centre is cut, so voluntary control is lost."),
 # ── B9 · Controle em vários níveis (lâmina 25)
 au("arco-autonomico", 'In <b>autonomic reflexes</b>, the {{c1::hypothalamus}} is the main central regulator of the <u>preganglionic neurons</u>',
    "A-aula", A_, "arco reflexo autonômico e seus níveis", 25, "lâmina 25; apostila p37; Bear p496", itens=["L25", "A-HIPOT", "BEAR-NTS"], lacuna=LAC_ARC,
    extra="Visceral afferents reach the solitary nucleus, which talks to the hypothalamus; the hypothalamus drives the preganglionic neuron, then the ganglion, the postganglionic neuron and the effector.<br>Each relay can be modulated: central interneurons, the ganglionic synapse and the junction with the effector.<br><br>" + IMG("s25", 560)),
 # ── B10 · Disautonomia (lâmina 26)
 au("disautonomia", 'In <b>dysautonomia</b> (failure of autonomic control), standing up causes {{c1::orthostatic hypotension}} because reflex sympathetic vasoconstriction fails',
    "R-detalhe", A_, "disautonomia", 26, "lâmina 26", itens=["L26"], lacuna=LAC_DIS,
    extra="The same failure gives resting tachycardia, gut dysmotility, abnormal sweating and temperature, sleep and bladder problems.<br><br>"),
 AK(1584389618617, "R-detalhe", 26, "disautonomia: hipotensão ortostática", "lâmina 26 (disautonomia); única associação clínica", ["L26"]),
]

from traducao_pt import TRAD as _TRAD  # Davi 16/11: "Tudo em PT" (REGRAS-UC07: frente PT, verso EN)
from traducao_aut_pt import AUT as _AUT
for _c in CARDS:
    if _c["key"] in _TRAD: _c.setdefault("fields_override", {})["Text"] = _TRAD[_c["key"]]
    if _c["key"] in _AUT: _c["text"] = _AUT[_c["key"]]
finalizar(CARDS, HERE, BUSCA)

VERSO = {
"ak1479351952248": "Its cell body sits in the ventral horn or brainstem and its axon reaches the skeletal muscle directly.",
"ak1479351901077": "That is why nicotinic blockers at the ganglion shut down sympathetic and parasympathetic output together.",
"ak1479351905395": "N<sub>N</sub> is a ligand-gated cation channel, so it gives a fast excitatory potential in the postganglionic neuron.",
"ak1479351960541": "The neuromuscular junction (NMJ) receptor is a different nicotinic subtype from the ganglionic N<sub>N</sub>.",
"ak1479351910097": "Parasympathetic ACh acts locally on muscarinic receptors of the target.",
"ak1479351914338": "Muscarinic receptors are G protein-coupled, so the response is slower and can excite or inhibit.",
"ak1479351919381": "Epinephrine from the adrenal medulla also reaches β2 receptors through the blood.",
"ak1479351933870": "The pathway is anatomically sympathetic; only the transmitter at the gland is ACh (muscarinic).",
"ak1689819600891": "Nicotinic receptors are ion channels; muscarinic receptors are G protein-coupled.",
"ak1479351947244": "Sympathetic ganglia lie beside the spine, far from the organs.",
"ak1479351943301": "Parasympathetic ganglia lie on or in the target organ.",
"ak1479351731008": "So the adrenal medulla works like a sympathetic ganglion that releases its product into the blood.",
"ak1479351938750": "Epinephrine travels in the blood, spreading the sympathetic response to the whole body.",
"ak1479351986466": "Preganglionic cell bodies lie in the lateral horn of T1 to L2.",
"ak1479351974903": "Cranial nerves III, VII, IX and X plus the sacral segments S2 to S4.",
"ak1477011377426": "G<sub>i</sub> inhibits adenylyl cyclase and lowers cAMP.",
"ak1477011451449": "On the presynaptic terminal this lowers norepinephrine release (negative feedback).",
"ak1477011505650": "β<sub>1</sub> raises cAMP, which increases the funny current and speeds phase 4 depolarization.",
"ak1477011522197": "Renin starts angiotensin II formation, so sympathetic activity also raises blood pressure through the kidney.",
"ak1477011528602": "β<sub>2</sub> raises cAMP in airway smooth muscle, which relaxes it.",
"ak1477011534590": "That is why skeletal muscle vessels open during the fight-or-flight response.",
"ak1477011456345": "An autoreceptor: norepinephrine released into the synapse limits its own further release.",
"ak1477011463650": "In stress, sympathetic activity keeps glucose high by holding insulin back.",
"ak1555110420404": "Heart rate and blood pressure rise, airways open, digestion is inhibited and glucose is released.",
"ak1481244526955": "Postganglionic fibers then reach the sphincter through the short ciliary nerves.",
"ak1481244568032": "The pathway has three neurons: hypothalamus, ciliospinal center, superior cervical ganglion.",
"ak1481244602969": "A lesion anywhere along this pathway causes Horner syndrome.",
"ak1470929374412": "β<sub>1</sub> speeds phase 4 of the sinoatrial (SA) node.",
"ak1470929422314": "M<sub>2</sub> (G<sub>i</sub>) lowers cAMP and opens K<sup>+</sup> channels in the SA node.",
"ak1608334798642": "So vagal effects fall mainly on rate and conduction; ventricular force depends on sympathetic input.",
"ak1470880383058": "Autonomic nerves change heart rate by changing the slope of phase 4.",
"ak1471378736900": "Heart rate, contractility and arteriolar tone rise, bringing pressure back up.<br>Parasympathetic (vagal) firing falls at the same time, removing the brake on heart rate.",
"ak1471378769962": "Less vagal output removes the brake on the sinoatrial (SA) node, so heart rate rises.",
"ak1477011431858": "This keeps contents in the gut and urine in the bladder during sympathetic activity.",
"ak1582766763910": "Sympathetic (hypogastric) firing closes the bladder outlet during filling.",
"ak1582766838962": "It is skeletal muscle, under voluntary control through the pudendal nerve."
}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br><br>" + c["extra_add"] if c.get("extra_add") else "<br><br>")
DUPLICACAO = {
 "ak1471224519538": "ganho: β1 na contratilidade (inotropismo); o outro é β1 na frequência",
 "ak1471378736900": "ganho: 'increased' do barorreflexo (disparo simpático); o outro é a condução",
 "ak1582766763910": "ganho: α1 no esfíncter interno da uretra; o outro é α1 no dilatador da pupila",
 "ak1482030303363": "ganho: simpático também aumenta a saliva, exceção ao antagonismo (Machado p128); par do parassimpático",
 "ak1480876192896": "ganho: tríade de Horner (exercício q11), resposta 'sympathetic' em outro contexto",
 "ak1470929429000": "ganho: M2 diminui e β1 aumenta a mesma corrente; par simétrico do AnKing",
 "ak1477011522197": "ganho: mesma resposta 'increased', mas efeito diferente do β1 (renina × FC)",
 "ak1477011534590": "ganho: mesma resposta de direção, efeito diferente do β2 (vasos × brônquio)",
 "ak1477011463650": "ganho: mesma direção 'decreased', alvo diferente do α2 (insulina × AMPc)",
}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "uc07f05-s02.jpg": "figura da lâmina 2 (Cem Bilhões de Neurônios) sem a linha de crédito: somático × autônomo, um e dois neurônios, gânglio simpático e parassimpático",
 "uc07f05-s12.jpg": "reflexo fotomotor da lâmina 12, botões Play/Stop cobertos de branco: retina → trato óptico → pré-tectal → Edinger-Westphal → III → gânglio ciliar",
 "uc07f05-s13.jpg": "lâmina 13: via simpática de três neurônios (hipotálamo, Budge, cervical superior) e parassimpática (mesencéfalo, III, ciliar)",
 "uc07f05-s15.jpg": "lâmina 15: potenciais do marca-passo com estimulação vagal (A, mais lento) e simpática (B, mais rápido)",
 "uc07f05-s19.jpg": "lâmina 19: tensão e potencial do músculo liso intestinal com adrenalina (relaxa) e ACh (contrai)",
 "uc07f05-s20.jpg": "lâmina 20 sem o crédito da revista: IPAN, interneurônios ascendente e descendente, motor excitatório (ACh, SP) e inibitório (NO, VIP), oral → anal",
 "uc07f05-s23.jpg": "lâmina 23, painel b: nervo pélvico (M3 +), hipogástrico (β3 −, α1 +) e pudendo (nicotínico +)",
 "uc07f05-s24.jpg": "lâmina 24: enchimento (centro pontino de armazenamento) e esvaziamento (PAG → centro pontino da micção)",
 "uc07f05-s25.jpg": "lâmina 25: níveis de controle do reflexo autonômico (IN, PMN, PrGN, gânglio, PoGN, efetor, aferente)",
}
REVISAO = {}
ESCOPO = {"objetivo": "fisiologia do SNA: organização, transmissores e receptores, e o controle duplo e tônico de pupila, coração, intestino e bexiga",
          "centrais": ["organização de dois neurônios", "transmissores e receptores", "segundos mensageiros", "pupila", "coração", "entérico", "bexiga"],
          "exemplos": ["disautonomia"], "outras_aulas": ["farmacologia autonômica (UC19)", "hipotálamo/hipófise (Anatomia 04)", "sistema límbico (Fisiologia 08)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
