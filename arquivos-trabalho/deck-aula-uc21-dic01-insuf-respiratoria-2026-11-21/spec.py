# Especificação — UC21 DIC I · Caso 01 Insuficiência respiratória (texto oficial do caso com 12 páginas = "lâminas").
# Deck-guia (F-20261120-CLAUDE-15) com visão geral do mecanismo e comparações em cada eixo (F-20261121-CLAUDE-01); AnKing primeiro.
import importlib.util as _ilu, json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

_s = _ilu.spec_from_file_location("varredura", HERE / "varredura.py"); V = _ilu.module_from_spec(_s); _s.loader.exec_module(V)
COPIA = _json.loads((HERE / "busca" / "copias-nebli.json").read_text())

PIPELINE_VERSAO = 20
SECOES_MOTIVO = "seções First Aid de pneumonia, pneumococo, pneumócitos, surfactante, árvore respiratória, difusão, V/Q, hipóxia, curva da hemoglobina e ácido-base respiratório"
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc21-dic01-20261121a"
SHORT = "dic01"
LESSON = "2026-uc21-dic-01-insuficiencia-respiratoria"
DECK = "NEBLI::UC21::Grandes insuficiências::01 Insuficiência respiratória"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 + PLANO-UC21-DIC (visão geral e comparações), 21/11/2026"
FIGS = ["dic01-rx.png", "dic01-histologia.png", "dic01-lavado.png", "dic01-vq.png", "dic01-gasometria-tabela.png"]
MEDIA = {n: f"img/{n}" for n in FIGS}
BUSCA = ("Três caminhos (21/11/2026): 31 seções do AnKing do tema (238 HY decididos em busca/varredura-anking.json; tratamento e detalhe laboratorial fora pelo pedido de Davi); "
         "palavra e significado para os itens sem HY (busca/semantica.jsonl); cópias NEBLI vivas entram associadas. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'
FIG = lambda n, w=760: f'<img src="{n}" style="width:100%;max-width:{w}px;height:auto"><br>'
PT = lambda *pares: "<br><br><b>Em português</b><br>" + "<br>".join(f"{a} = {b}" for a, b in pares)
L = lambda t: "busquei nas 31 seções do tema, por palavra e por significado em AnKing, externos e NEBLI vivo: " + t
COR_DE = {"V": "verde", "A": "azul", "R": "rosa"}

CARDS = []
for nid, (cod, bloco, slide, alvo, itens) in V.AK.items():
    if nid in COPIA:
        CARDS.append(sh(COPIA[nid], COR_DE[cod[0]], bloco, alvo, slide, f"cópia NEBLI viva da mesma nota AnKing HY ({nid}): {alvo}", itens=itens))
    else:
        CARDS.append(ak(f"ak-{nid}", int(nid), cod, bloco, alvo, slide, f"AnKing HY da seção do tema: {alvo}", itens=itens))

def A(key, text, cod, bloco, alvo, slide, motivo, extra, itens, lac):
    return au(key, text, cod, bloco, alvo, slide, motivo, extra=extra, itens=itens, lacuna=L(lac))

CARDS += [
 A("organizador-caso", ORG("<b>Pneumonia</b> from cause to treatment:<br><br><u>Cause</u>, bacteria reach alveoli past weak defenses: {{c1::pneumococcus}}<br><u>Mechanism</u>, pus-filled alveoli get blood but no air: {{c1::intrapulmonary shunt}}<br><u>Outcome</u>, low oxygen, then retained carbon dioxide: {{c1::respiratory failure}}<br><u>Treatment</u>, full-dose antibiotic plus {{c2::ventilatory support}}"),
   "V-pilar", "B6", "o caso inteiro em uma linha por etapa", 1, "objetivos do caso e pergunta 1; pedido de Davi (F-20261121-CLAUDE-02)",
   "This patient: sent home with low-dose amoxicillin, back in 48 hours needing intensive care, better after 10 days" + PT(("intrapulmonary shunt", "shunt intrapulmonar"), ("ventilatory support", "suporte ventilatório")),
   ["L1a", "L2a", "L8b"], "o AnKing tem cada elo solto; nenhum organizador do caso"),
 A("tipo1-x-tipo2", ORG("<b>Respiratory failure</b> by the gas that fails:<br><br><u>Low oxygen</u>, carbon dioxide normal or low: {{c1::hypoxemic}} (type 1)<br><u>High carbon dioxide</u> from too little ventilation: {{c1::hypercapnic}} (type 2)"),
   "V-pilar", "B6", "insuficiência hipoxêmica × hipercápnica", 5, "gasometrias do caso e apostila p. 14",
   "Oxygen fails first because carbon dioxide diffuses about 20 times faster<br>This patient moved from the first to the second as she tired" + PT(("hypoxemic", "hipoxêmica"), ("hypercapnic", "hipercápnica")),
   ["F4p14", "L5c"], "o AnKing não separa os dois tipos"),
 A("tres-gasometrias", ORG("<b>Pneumonia patient</b>, three blood gases:<br><br><u>Day 16</u>, fast breathing washes out carbon dioxide: respiratory {{c1::alkalosis}}<br><u>Day 18 ward</u>, pH 7.35 but carbon dioxide climbing: lost {{c1::compensation}}<br><u>Day 18 ICU</u>, retained carbon dioxide plus lactate: {{c1::mixed acidosis}}"),
   "V-pilar", "B5", "a evolução das três gasometrias", 5, "tabela 1 e pergunta 2 do caso; prova, questão 21",
   "A normal pH in the middle meant reserve spent, not stability<br>ICU = intensive care unit" + PT(("mixed acidosis", "acidose mista")),
   ["L5a", "L5b", "L5c", "F4p25", "PRp11"], "o AnKing define cada distúrbio, não a sequência"),
 A("primario", ORG("<b>Acid-base</b>: which value moves first<br><br><u>Respiratory</u> disorders: {{c1::carbon dioxide}} changes, kidneys compensate in days<br><u>Metabolic</u> disorders: {{c1::bicarbonate}} changes, lungs compensate in minutes"),
   "V-pilar", "B5", "respiratório × metabólico", 8, "pergunta 2 do caso",
   "Acidosis when pH falls, alkalosis when it rises" + IMG("dic01-gasometria-tabela.png") + PT(("bicarbonate", "bicarbonato")),
   ["L8c", "F3p5"], "o AnKing tem os quatro distúrbios soltos"),
 A("h-concentracao", "pH is a <b>logarithm</b>, so its fall from 7.50 to 7.14 raised the hydrogen ion concentration by about {{c1::130}}%",
   "R-detalhe", "B5", "o cálculo do H⁺", 9, "pergunta 3 do caso",
   "31.6 nmol/L on day 16, 72.4 nmol/L in intensive care<br>A small change in pH is a large change in acid", ["L9a"], "nenhum card no acervo"),
 A("membrana", "Inflamed <b>alveolar-capillary membrane</b> leaks protein and neutrophils into the interstitium and then the alveolus, so the barrier oxygen must cross grows in {{c1::thickness}}",
   "A-aula", "B3", "a membrana na pneumonia", 9, "pergunta 4 do caso",
   "Day 16: one lobe, day 18: both lungs<br>On X-ray the black air turns white" + PT(("thickness", "espessura")),
   ["L9b", "L4e"], "o AnKing dá a espessura na fórmula, não o processo"),
 A("shunt-x-espaco-morto", ORG("<b>Ventilation-perfusion mismatch</b>:<br><br><u>Blood without air</u>, alveolus filled by pus: {{c1::shunt}}<br><u>Air without blood</u>, vessel blocked by a clot: {{c1::dead space}}"),
   "V-pilar", "B3", "shunt × espaço morto", 9, "pergunta 5 do caso e slides do grupo p. 13",
   "Extra oxygen helps dead space but not shunt" + IMG("dic01-vq.png") + PT(("dead space", "espaço morto")),
   ["L9c", "F3p13", "F4p17"], "o AnKing define cada lado em cards separados"),
 A("fick", "<b>Pneumonia</b> lowers gas transfer by Fick's law three ways: less alveolar {{c1::area}}, a lower oxygen gradient and a thicker barrier",
   "A-aula", "B3", "Fick na pneumonia", 9, "pergunta 5 do caso e apostila p. 13-14",
   "Transfer = area × gradient × diffusion constant ÷ thickness" + PT(("area", "área")),
   ["L9d"], "o AnKing dá a fórmula sem a pneumonia"),
 A("laplace", "By Laplace's law, a small alveolus needs higher {{c1::pressure}} to stay open, so when inflammation destroys <b>surfactant</b> small alveoli collapse",
   "A-aula", "B3", "La Place e surfactante", 10, "pergunta 9 do caso",
   "Formula: pressure = 2 × surface tension ÷ radius<br>Collapsed alveoli receive blood but no air" + PT(("pressure", "pressão")),
   ["L10e", "F4p15"], "o AnKing diz que alvéolo pequeno colapsa, sem a lei"),
 A("pneumocitos", "Flat type I pneumocytes form the thin {{c1::barrier}} for gas exchange, while cuboidal <b>type II</b> cells make surfactant and replace them after injury",
   "A-aula", "B2", "pneumócito I × II", 7, "apostila p. 7-9",
   "Type II cells are few but are the reserve that repairs the alveolus" + PT(("barrier", "barreira")),
   ["F4p7"], "o AnKing tem cada tipo separado"),
 A("tabagismo", "<b>Smoking</b> slows cilia within hours and, over years, replaces ciliated cells by flat ones, a squamous {{c1::metaplasia}}, so mucus stagnates",
   "A-aula", "B2", "cigarro e elevador mucociliar", 9, "pergunta 6 do caso e apostila p. 10-12",
   "Gel layer traps particles, sol layer lets cilia beat<br>Recovery after quitting takes years" + PT(("metaplasia", "metaplasia")),
   ["F4p10", "L3b"], "o AnKing descreve o elevador, não o efeito do cigarro"),
 A("defesas", ORG("<b>Lung defenses</b> from airway to alveolus:<br><br><u>Expels</u> large particles and mucus: {{c1::cough}}<br><u>Carries</u> mucus up to the pharynx: mucociliary {{c1::escalator}}<br><u>Eats</u> what reaches the alveolus: alveolar {{c1::macrophage}}"),
   "V-pilar", "B2", "as defesas do pulmão", 9, "pergunta 6 do caso e Robbins p. 719",
   "This patient: past smoking slowed the escalator and diabetes weakened phagocytosis" + PT(("cough", "tosse"), ("escalator", "elevador")),
   ["L9e", "LV3"], "o AnKing tem cada defesa solta"),
 A("tampoes", ORG("<b>Buffers</b> by compartment:<br><br><u>Plasma</u>: {{c1::bicarbonate}}, plus proteins<br><u>Red cell</u>: {{c1::hemoglobin}}<br><u>Inside cells</u>: proteins and {{c1::phosphate}}"),
   "V-pilar", "B5", "tampões por compartimento", 10, "pergunta 7 do caso",
   "Bicarbonate is the most effective because the lungs remove its acid" + PT(("phosphate", "fosfato")),
   ["L10a"], "o AnKing lista tampões sem o compartimento"),
 A("aberto", "<b>Bicarbonate</b> buffers well despite a pKa of 6.1 because the lungs keep removing its acid as carbon dioxide, making it an {{c1::open}} system",
   "A-aula", "B5", "sistema aberto × fechado", 10, "pergunta 7 do caso e apostila p. 18",
   "When the lungs fail, carbon dioxide piles up and the buffer saturates: acidosis explodes" + PT(("open system", "sistema aberto")),
   ["L10b", "F4p18"], "o AnKing dá o pKa, não o porquê"),
 A("atp", "Without oxygen, glycolysis yields only 2 <b>ATP</b> per glucose, so the {{c1::sodium-potassium pump}} fails, cells swell and lactate builds up",
   "A-aula", "B6", "hipóxia e falência celular", 10, "pergunta 8 do caso e slides do grupo p. 20",
   "Swollen brain cells: confusion and drowsiness<br>Lactate consumes bicarbonate: metabolic acidosis<br>ATP = adenosine triphosphate" + PT(("sodium-potassium pump", "bomba de sódio e potássio")),
   ["L10c", "F3p20", "PRp10"], "o AnKing define hipóxia, não as consequências na célula"),
 A("proteinas", "Proteins buffer through side chains whose <b>pKa</b> is near blood pH, mainly {{c1::histidine}}, and acidosis changes their charge and function",
   "A-aula", "B5", "proteínas como tampão", 10, "pergunta 8 do caso",
   "Enzymes and channels work worse in acidosis" + PT(("histidine", "histidina")),
   ["L10d"], "nenhum card no acervo"),
 A("potassio", "In acidosis, hydrogen ions enter cells and push out {{c1::potassium}}, raising its <b>serum</b> level",
   "A-aula", "B5", "acidose e potássio", 10, "apostila p. 19",
   "Risk of arrhythmia" + PT(("potassium", "potássio")),
   ["F4p19"], "o AnKing liga potássio ao rim, não à troca celular"),
 A("saturacao", "A saturation of 88% means a PaO₂ near 55, on the <b>steep part</b> of the hemoglobin curve, where small drops in PaO₂ cause large {{c1::desaturation}}",
   "A-aula", "B6", "ler a saturação", 5, "apostila p. 21 e 26",
   "Above 60 mmHg the curve is flat, so 95% on day 16 hid a lung already failing" + PT(("desaturation", "dessaturação")),
   ["F4p26", "F4p21"], "o AnKing dá a curva plana, não a leitura do caso"),
 A("fadiga", "Respiratory rate falling to 17 with carbon dioxide at 62 and <b>cyanosis</b> is not improvement but respiratory muscle {{c1::fatigue}}",
   "A-aula", "B6", "FR caindo = fadiga", 5, "tabela 1 do caso; prova, questão 25",
   "Exhausted muscles stop responding, and ventilation falls before arrest" + PT(("fatigue", "fadiga")),
   ["L5d", "PRp13"], "nenhum card no acervo"),
 A("alarme", ORG("<b>Warning signs</b> of respiratory failure:<br><br><u>Work of breathing</u>: tachypnea, nasal flaring, {{c1::intercostal retraction}}<br><u>Brain short of oxygen</u>: {{c1::confusion}}, drowsiness<br><u>Blood short of oxygen</u>: {{c1::cyanosis}}"),
   "V-pilar", "B6", "sinais de alarme (prova, questão 1)", 4, "2ª fase do caso; prova, questão 1",
   "This patient on day 18 had all three" + PT(("intercostal retraction", "tiragem intercostal")),
   ["L4c", "PRp6"], "o AnKing tem sinais soltos"),
 A("rx-figura", FIG("dic01-rx.png") + "In 48 hours the white area replacing black air spread from the <b>right upper lobe</b> to both lungs: alveolar {{c1::consolidation}}",
   "A-aula", "B4", "ler o RX", 6, "figura 1 do caso",
   "White = alveoli filled by exudate instead of air" + PT(("consolidation", "consolidação")),
   ["L6b", "L4e"], "o AnKing não traz o RX do caso"),
 A("lavado-figura", FIG("dic01-lavado.png") + "Bronchoalveolar lavage with <b>neutrophils</b> and gram-positive cocci in chains points to the {{c1::pneumococcus}}",
   "A-aula", "B4", "ler o lavado", 7, "figura 2 do caso",
   "Most common cause of community pneumonia" + PT(("pneumococcus", "pneumococo")),
   ["L7a", "L5e"], "o AnKing não traz a imagem"),
 A("histologia-figura", FIG("dic01-histologia.png") + "<b>Normal alveoli</b> hold air; in the patient they are packed with neutrophils, edema and {{c1::fibrin}}",
   "A-aula", "B4", "ler a histologia", 8, "figura 3 do caso",
   "This filled alveolus is what is heard as crackles and seen as white on X-ray" + PT(("fibrin", "fibrina")),
   ["L7b", "L8a", "L10f"], "o AnKing descreve o exsudato sem a lâmina"),
 A("exsudato-x-transudato", ORG("<b>Fluid in the alveolus</b>:<br><br><u>Inflamed, leaky wall</u>, protein and cells: {{c1::exudate}}, as in pneumonia<br><u>High pressure</u>, intact wall, little protein: {{c1::transudate}}, as in heart failure"),
   "V-pilar", "B3", "exsudato × transudato (prova, questão 2)", 9, "prova, questão 2",
   "Pneumonia fills alveoli with pus; congestion fills them with water" + PT(("exudate", "exsudato"), ("transudate", "transudato")),
   ["PRp6b"], "nenhum card no acervo"),
 A("bronco-x-lobar", ORG("<b>Bacterial pneumonia</b> patterns:<br><br><u>Patchy</u>, around bronchioles, often bilateral: {{c1::bronchopneumonia}}<br><u>Whole lobe</u> uniformly filled: {{c1::lobar}} pneumonia"),
   "V-pilar", "B4", "broncopneumonia × lobar", 4, "Robbins p. 720",
   "The same germ can cause either, depending on the patient's defenses" + PT(("bronchopneumonia", "broncopneumonia")),
   ["LV1"], "o AnKing define cada padrão separado"),
 A("estagios", ORG("<b>Lobar pneumonia</b> in order:<br><br><u>Vessels engorged</u>, fluid and bacteria: {{c1::congestion}}<br><u>Red cells</u>, neutrophils and fibrin: {{c1::red}} hepatization<br><u>Red cells broken down</u>, fibrin remains: {{c1::gray}} hepatization"),
   "A-aula", "B4", "estágios da pneumonia lobar", 8, "Robbins p. 720-721",
   "Then resolution, with type II pneumocytes rebuilding the lining" + PT(("hepatization", "hepatização"), ("gray", "cinza")),
   ["LV2"], "o AnKing tem cada estágio separado"),
 A("amoxicilina", "<b>Amoxicillin</b> taken once a day instead of every 8 hours keeps blood levels below the {{c1::minimum inhibitory concentration}} most of the day",
   "A-aula", "B4", "por que a dose falhou", 4, "2ª fase do caso",
   "The bacteria kept multiplying between doses" + PT(("minimum inhibitory concentration", "concentração inibitória mínima")),
   ["L4d"], "nenhum card no acervo"),
 A("nivel-atencao", "This pneumonia needed <b>secondary care</b> on day 16, given comorbidity, social risk and a patient feeling unwell, and {{c1::tertiary}} care with intensive care on day 18",
   "A-aula", "B7", "nível de atenção", 10, "pergunta 11 do caso",
   "Primary care with return in a week underestimated the risk" + PT(("tertiary", "terciária")),
   ["L10g"], "nenhum card no acervo"),
 A("escuta", "A patient saying she is <b>not well enough</b> to go home gives clinical {{c1::information}} to explore, not an opinion to dismiss",
   "A-aula", "B8", "escutar é semiologia", 4, "1ª fase do caso e apostila p. 28",
   "Ignoring it was a clinical error before an ethical one" + PT(("information", "informação")),
   ["L4a"], "nenhum card no acervo"),
 A("atestado", "Any physician, not only the occupational one, may issue a <b>sick note</b> certifying temporary {{c1::incapacity}} for work",
   "R-detalhe", "B8", "o atestado", 4, "pergunta 12 do caso; prova, questão 4",
   "The request belongs to the patient; a relative may ask when she agrees<br>The daughter's complaint to the ombudsman was a legitimate channel" + PT(("incapacity", "incapacidade")),
   ["L4b", "PRp7", "L10h"], "nenhum card no acervo"),
 A("mcp", ORG("<b>Person-centered care</b> at discharge:<br><br><u>Explore</u> the illness {{c1::experience}}<br><u>Understand</u> the social context<br><u>Find</u> {{c1::common ground}} in decisions<br><u>Teach</u> warning signs"),
   "A-aula", "B8", "medicina centrada na pessoa", 4, "apostila p. 28",
   "The day 16 discharge skipped all four" + PT(("common ground", "terreno comum")),
   ["F4p28"], "nenhum card no acervo"),
 A("aspiracao", "After a stroke with <b>dysphagia</b>, lost airway protection lets mouth and stomach contents reach the lung: {{c1::aspiration}} pneumonia",
   "V-prova", "B4", "pneumonia aspirativa (prova, questão 9)", 8, "prova, questões 8 e 9",
   "The right lower lobe is the usual site in an upright patient" + PT(("aspiration", "aspiração")),
   ["PRp8b"], "o AnKing dá o lado, não a causa"),
]

_RA = _json.loads((HERE / "revisor-aplicado.json").read_text())
for c in CARDS:
    if c["key"] in _RA["fix"]:
        c["text"], c["extra"] = _RA["fix"][c["key"]]["text"], _RA["fix"][c["key"]]["extra"]
for n in _RA["new"]:
    CARDS.append(au(n["key"], n["text"], n["cod"], n["bloco"], n["alvo"], n["slide"], "falta apontada pelo revisor único: " + n["alvo"],
                    extra=n["extra"], itens=n["itens"], lacuna=L("o revisor achou o item sem card que explique; o acervo só nomeia")))

finalizar(CARDS, HERE, BUSCA)
REESCRITA_MOTIVOS = _json.loads((HERE / "reescrita-motivos.json").read_text()) if (HERE / "reescrita-motivos.json").exists() else {}
OV = _json.loads((HERE / "extra-override.json").read_text()) if (HERE / "extra-override.json").exists() else {}
for c in CARDS:
    if c["key"] in OV:
        c["fields_override"] = OV[c["key"]]
VERSO = {}
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "dic01-rx.png": "RX normal, 16/02 e 18/02 lado a lado (figura 1 do caso)",
 "dic01-histologia.png": "pulmão normal e da paciente (figura 3 do caso)",
 "dic01-lavado.png": "lavado broncoalveolar com cocos e neutrófilos (figura 2 do caso)",
 "dic01-vq.png": "espectro de V/Q de 0 a infinito (slides do grupo p. 14)",
 "dic01-gasometria-tabela.png": "tabela dos quatro distúrbios ácido-base (slides do grupo p. 5)",
}
REVISAO = {}
ESCOPO = {"objetivo": "pneumonia pneumocócica que evolui para insuficiência respiratória", "centrais": [["núcleo do caso", "__VERDES__"]],
          "exemplos": ["B1"], "outras_aulas": ["UC01/UC02 Fisiologia respiratória e ácido-base", "UC03 Inflamação"]}
_verdes = [c["key"] for c in CARDS if _re.match(r"\s*V-(pilar|prova)", str(c.get("motivo", "")))]
ESCOPO["centrais"] = [["núcleo do caso: pulmão normal, física da troca, pneumonia, ácido-base e insuficiência respiratória"] + _verdes]
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
# ordem pela compreensão do mecanismo (revisão geral, F-20261121-CLAUDE-02): ordem.json lista as chaves; as que faltarem vão ao fim na ordem dos slides
if (HERE / "ordem.json").exists():
    _ORD = {k: i for i, k in enumerate(_json.loads((HERE / "ordem.json").read_text()))}
    CARDS.sort(key=lambda c: (_ORD.get(c["key"], 10**6), int(_re.search(r"\d+", c["evid"]).group())))
