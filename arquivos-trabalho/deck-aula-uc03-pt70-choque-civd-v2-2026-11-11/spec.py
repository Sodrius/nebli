# Especificação curada — 70 Choque e CIVD (UC03 P4, Patologia; Prof. Luiz Fernando Ferraz da Silva; 34 lâminas).
# Ordem = slides. AnKing (seções First Aid de choque, endotoxina, CIVD, SARA, NTA, Waterhouse, decididas nota a nota) → NEBLI vivo → autoral SÓ para lacuna provada.
import json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, acervo

PIPELINE_VERSAO = 17
SECOES_MOTIVO = ""
SECOES_DA_AULA = [l for l in (HERE / "busca" / "secoes-da-aula.txt").read_text(encoding="utf-8").split() if l]
AUTORAL_EXCECAO = "Aula de mecanismo (perfil hemodinâmico, estágios, patogenia do séptico, gatilhos da CIVD): o AnKing tem os fatos soltos e os quadros de perfil só em Step 2; cada autoral prova lacuna nos três caminhos e está no mapa"
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt70-20261111a"
SHORT = "pt70"
LESSON = "2026-uc03-patologia-70-choque-civd"
DECK = "NEBLI::UC03::P4::Patologia::70 Choque e CIVD"
CRITERIOS = "MEMORY.md + FEEDBACKS até F-20261111-CLAUDE-02 + pipeline v17 + GUIA-1 a GUIA-4, 11/11/2026"
_IMGS = ("ciclo-cardio", "tabela", "curva-lps", "robbins-sepse", "lps-dose", "pulmao", "rim", "adrenal", "civd-patogenese", "purpura", "petequias", "capilar", "glomerulo")
MEDIA = {f"pt70-{n}.png": f"img/pt70-{n}.png" for n in _IMGS}
IMG = lambda n: f'<br><br><img src="pt70-{n}.png" style="width:100%;max-width:850px;height:auto">'
BUSCA = ("Três caminhos (11/11): seções First Aid de choque, endotoxina, CIVD, SARA, necrose tubular aguda e Waterhouse (busca/secoes), Bootcamp e B&B de choque lidos como apoio; "
         "palavra-chave em AnKing e Referências Externas (busca/anking.txt); significado em todos os acervos (busca/semantica.jsonl). ")
A_, B_, C_, D_, E_, F_, G_, H_, I_, J_, K_ = ("A-definicao", "B-perfil", "C-estagios", "D-hipovolemico", "E-cardiogenico", "F-septico", "G-lps", "H-orgaos", "I-civd-def", "J-civd-patogenese", "K-civd-morfologia")


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    return acervo(nid, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)


def F(loc, trecho):
    return [{"localizador": loc, "trecho": trecho}]


FORA_DO_RECORTE = []
EXCLUIDOS = [
 (1791746129729, "outro assunto: C5a peptidase é fator de virulência bacteriano (aula 35 de microbiologia), não a patogenia do choque"),
 (1792240375593, "outro assunto: resposta hormonal ao estresse (adrenalina e cortisol), aula 10 de bioquímica; a aula 70 só cita a hiperglicemia da sepse"),
 (1792241155024, "outro assunto: origem clínica da sepse por perfuração intestinal, exemplo da aula 14 (declaração de óbito), fora da patogenia da aula"),
 (1474059964300, "resposta deduzível do nome da doença (coagulação intravascular); a definição entra por 1474059974028"),
 (1585758201995, "repete os cards de Waterhouse 1462390432656 e 1462390449708"),
 (1474060002782, "TP/TTPa longos já estão no organizador de laboratório 1553851782503"),
 (1474060006401, "plaquetas baixas já estão no organizador de laboratório 1553851782503"),
 (1552605404493, "oito limiares numéricos de SIRS que a aula não ensina; a definição de choque séptico entra por k-sirs-sepse"),
 (1473707401320, "a lacuna 'both' não é conceito; o dano alveolar entra por 1473707286558 e pelos AnKing de SARA"),
 (1500571354019, "endotoxina liberada quando a bactéria morre: microbiologia básica, a aula usa só LPS → TLR4 → citocinas"),
 (1500571366378, "exotoxinas: outro assunto (microbiologia de toxinas)"),
 (1500571431321, "lipídio A e antígeno O: estrutura do LPS, microbiologia"),
 (1500571516771, "exotoxina A-B: outro assunto"), (1500571556927, "exotoxina A-B: outro assunto"),
 (1500571948101, "endotoxina termoestável: microbiologia"), (1500571993631, "resposta de anticorpo à endotoxina: microbiologia"),
 (1500572167638, "repete 1500572039288 (CD14/TLR4) e 1500571909097 (citocinas)"),
 (1500572516985, "lipo-oligossacarídeo: microbiologia"), (1500572596358, "LOS da Neisseria: microbiologia; a meningococcemia entra por 1500572728589"),
 (1500573565493, "E. coli por perfuração intestinal: exemplo clínico de origem, fora da patogenia da aula"),
 (1500581215531, "toxoide: vacinação, outro assunto"), (1500581524674, "genes de exotoxina: outro assunto"),
 (1500670402362, "exotoxina e anticorpo: outro assunto"), (1500671142013, "exotoxina termolábil: outro assunto"),
 (1472147055139, "pressão de pulso no cardiogênico: semiologia fora da tabela da aula"),
 (1472161064901, "inotrópico no cardiogênico: farmacologia/conduta"), (1472161069279, "tratamento do obstrutivo: conduta"),
 (1472161140070, "vasopressor no distributivo: conduta"),
 (1472161052097, "PCWP no obstrutivo: o obstrutivo não é tipo da aula; o TEP entra por 1472161046165"),
 (1518570929693, "queimadura causa hipovolêmico: repete 1472161014695 e é só Step 2"),
 (1462390426081, "Waterhouse como causa de insuficiência adrenal primária: endocrinologia; a morfologia entra por 1462390432656"),
 (1474059974027, "mnemônico americano SSSTOP com picada de cascavel: 1474059974028 já cobra que é secundária"),
 (1474060010173, "fibrinogênio baixo: está no organizador 1553851782503"), (1474060014668, "D-dímero alto: está no organizador 1553851782503"),
 (1474060018022, "D-dímero como triagem: conduta diagnóstica"), (1474060020070, "D-dímero da fibrina: já na aula 69"),
 (1474060025715, "D-dímero não vem do fibrinogênio: detalhe de laboratório (sim/não)"),
 (1474060027886, "fatores V e VIII contra deficiência de vitamina K: diagnóstico diferencial fora da aula"),
 (1474060032363, "crioprecipitado: conduta transfusional"),
 (1475353493333, "azotemia intrarrenal: nefrologia"), (1475353497496, "NTA mais comum no hospital: epidemiologia clínica"), (1475353500632, "TFG na NTA: nefrologia"),
 (1475353514062, "BUN:creatinina: nefrologia"), (1475353547607, "isquêmica ou tóxica: a aula só usa a isquêmica, coberta por 1475353550626"),
 (1475353557014, "azotemia pré-renal antes: nefrologia"), (1475353560007, "segmentos lesados: nefrologia"), (1475353563417, "NTA tóxica: outro assunto"),
 (1475353567041, "NTA tóxica no túbulo proximal: outro assunto"), (1475353572575, "chumbo: outro assunto"), (1475353575640, "mioglobinúria: outro assunto"),
 (1475353578336, "etilenoglicol: outro assunto"), (1475353585796, "contraste: outro assunto"), (1475353588313, "ácido úrico: outro assunto"),
 (1475353590850, "cisplatina: outro assunto"), (1475353593195, "alopurinol: outro assunto"), (1475353595370, "cilindros marrons: urinálise, nefrologia"),
 (1475353600577, "fases da NTA: nefrologia"), (1475353603518, "fases da NTA: nefrologia"), (1475353608030, "duração da fase de manutenção: nefrologia"),
 (1475353615732, "hipercalemia: nefrologia"), (1475353630743, "acidose na NTA: nefrologia"), (1475353637083, "recuperação: nefrologia"),
 (1475353639796, "poliúria na recuperação: nefrologia"), (1475353642142, "hipocalemia na recuperação: nefrologia"), (1475353650203, "BUN na recuperação: nefrologia"),
 (1475353652841, "diálise: conduta"), (1573570434783, "NO e endotelina na NTA: nefrologia"), (1573570741696, "arteríola aferente: nefrologia"),
 (1573570947576, "membrana basal rota: detalhe de nefropatologia"), (1573571376576, "fase de início: nefrologia"), (1573572401193, "fase de manutenção: nefrologia"),
 (1573573153055, "creatinina: nefrologia"), (1573573333259, "reepitelização: nefrologia"), (1576023913810, "acidose de ânion gap: nefrologia"),
 (1698803288409, "perda de polaridade: detalhe de nefropatologia"),
 (1475353605696, "oligúria na fase de manutenção: a frente mostra as duas opções (resposta visível); a anúria entra no Extra de 1475353508984"),
 (1473707322300, "clínica da SARA: pneumologia"), (1473707340741, "clínica da SARA: pneumologia"), (1473707356801, "radiografia: outro assunto"),
 (1473707363543, "definição clínica da SARA: pneumologia"), (1473707387439, "critérios de Berlim: pneumologia"), (1473707392350, "mnemônico de causas: pneumologia"),
 (1473707392351, "mnemônico de causas: pneumologia"), (1473707408559, "tratamento: conduta"), (1473707412227, "ventilação: conduta"),
 (1473707419762, "fibrose na recuperação: pneumologia"), (1524325496003, "surfactante: pneumologia"), (1583381849275, "estertores: semiologia"),
 (1583381950228, "BNP: diagnóstico diferencial"), (1583382067220, "B3/B4 e turgência jugular: semiologia"),
]

CARDS = [
 # ---------- Lâmina 2: definição ----------
 K(1472161006747, "V-pilar", A_, "Choque é perfusão inadequada", 2, "lâmina 2; Robbins p.129", extra_add="- Low blood pressure alone is not shock: what defines it is tissue hypoperfusion with cellular hypoxia"),
 au("k-choque-causas", "<b>Shock</b> lowers systemic blood pressure through a fall in either cardiac output or {{c1::effective circulating volume}}",
    "V-pilar", A_, "Hipotensão por débito ou volume efetivo", 2, "lâmina 2; Robbins p.129", motivacao="m2",
    fontes=F("lâmina 2", "Hipotensão sistêmica devido à redução do débito cardíaco"), sem_imagem="lâmina 2 é a definição em texto",
    extra="Pump or volume: the heart may fail to eject (low output), or blood may be lost or pooled in dilated vessels, so the volume that really fills the circulation is smaller (\"effective\").<br>Either way less oxygen reaches the tissues, and the cell turns hypoxic."),
 K(1471375678230, "A-aula", A_, "PAM = DC × RVP", 2, "transcrição p.4; vídeo Armando", sem_imagem="relação algébrica sem figura que ensine mais"),
 # ---------- Lâmina 3: perfil hemodinâmico ----------
 au("k-tipos-componente", ORG("<b>Shock</b> types by the circulation part that fails:<br>- <b>content</b> (blood volume) is lost: {{c1::hypovolemic}}<br>- the <b>pump</b> fails: {{c1::cardiogenic}}<br>- the <b>container</b> dilates: {{c1::distributive}}"),
    "V-pilar", B_, "Conteúdo, bomba e continente", 3, "lâmina 3; transcrição p.4; provas 2019 P4 2.16 e 2018 P4 2.3", motivacao="m4", organizador=True,
    organizacao_fonte="fontes/transcricao.txt", organizacao_trecho="O continente, o conteúdo e a bomba. Ok? Isso aqui é um problema de conteúdo",
    fontes=F("transcrição p.4", "O continente, o conteúdo e a bomba"), imagem="pt70-tabela.png",
    extra="Each part fails in its own way, so each type has its own hemodynamic profile in the table.<br>Septic, anaphylactic and neurogenic shock are all distributive." + IMG("tabela")),
 K(1472161020896, "V-hy", B_, "Hipovolêmico: PCWP e pré-carga muito baixas", 3, "lâmina 3: pressões baixas"),
 K(1472161027631, "V-hy", B_, "Hipovolêmico: débito baixo", 3, "lâmina 3"),
 K(1472161030560, "V-hy", B_, "Hipovolêmico: RVP alta", 3, "lâmina 3: vasoconstrição compensatória"),
 K(1472161054773, "V-hy", B_, "Cardiogênico: débito muito baixo", 3, "lâmina 3"),
 K(1472161058426, "V-hy", B_, "Cardiogênico: RVP alta", 3, "lâmina 3"),
 au("k-cardiogenico-congestao", "In <b>cardiogenic shock</b> the kidney retains salt and water that return to a heart unable to pump them, so {{c1::central venous}} pressure rises",
    "V-prova", B_, "Cardiogênico: PVC alta e congestão", 3, "lâmina 3; transcrição p.4; prova 2019 P4 2.16", motivacao="m9",
    fontes=F("transcrição p.4", "o que acontece com a minha pressão venosa central? Aumenta"), sem_imagem="a tabela da lâmina 3 está no organizador k-tipos-componente",
    extra="Venous congestion raises hydrostatic pressure, giving leg edema and, behind the left heart, pulmonary edema.<br>This is why diuretics help, while hypovolemic shock has a low central venous pressure."),
 K(1472161090368, "V-hy", B_, "Distributivo: débito alto no início", 3, "lâmina 3; prova 2016 P2 4.6"),
 K(1472161128581, "V-hy", B_, "Distributivo: RVP muito baixa", 3, "lâmina 3; prova 2024 P4 2.6"),
 K(1472161087300, "V-hy", B_, "Distributivo: PCWP baixa", 3, "lâmina 3; prova 2024 P4 2.6"),
 au("k-fc-consequencia", "In <b>shock</b>, tachycardia compensates for a falling stroke volume, but it has a limit because a faster heart has a shorter {{c1::diastole}} to fill",
    "A-aula", B_, "FC é sempre consequência", 3, "transcrição p.4", motivacao="m8",
    fontes=F("transcrição p.4", "A frequência cardíaca é sempre consequência. É sempre adaptação"), sem_imagem="regra da fala, sem figura própria",
    extra="Heart rate is an adaptation to low stroke volume, not the cause of shock (except in arrhythmia-driven cardiogenic shock).<br>A faster heart fills less, so stroke volume keeps falling.<br>In heart block the rate may even be low despite sympathetic drive."),
 K(1472161073961, "V-hy", B_, "Causas do distributivo", 3, "lâmina 3; transcrição p.6; prova 2018 P4 2.3"),
 K(1472161094503, "V-hy", B_, "Distributivo por lesão do SNC: débito baixo", 3, "lâmina 3 (choque medular); transcrição p.6"),
 au("k-neurogenico", "<b>Spinal cord injury</b> causes distributive shock by loss of central {{c1::vasomotor tone}}, without inflammatory mediators",
    "A-aula", B_, "Choque neurogênico: perda do tônus central", 3, "lâmina 3 (spinal shock); transcrição p.6; prova 2018 P4 2.3", motivacao="m11",
    fontes=F("transcrição p.6", "Funciona igual, só que sem mediador inflamatório"), sem_imagem="linha da tabela da lâmina 3, mostrada no organizador",
    extra="Without sympathetic tone the vessels dilate everywhere and blood pools, as in sepsis.<br>Spinal shock is often grouped with heart rate and output up, like the other distributive types.<br>With a high cord lesion the lost sympathetic tone usually slows the heart, so output may fall instead."),
 au("k-anafilatico", "<b>Anaphylactic shock</b> is distributive, because an {{c1::IgE}}-mediated reaction releases mediators that dilate vessels and increase permeability",
    "A-aula", B_, "Anafilático: hipersensibilidade tipo I", 3, "transcrição p.4; Robbins p.129; cruzadas 11", motivacao="m12",
    fontes=F("Robbins p.129", "reação de hipersensibilidade mediada por IgE"), sem_imagem="linha da tabela da lâmina 3",
    extra="Same logic as septic shock without a microbe: the container dilates and fluid leaks.<br>Histamine from mast cells is the main mediator (lesson 64)."),
 # ---------- Lâmina 4: estágios ----------
 au("k-estagios", ORG("<b>Shock</b> stages by what happens to perfusion:<br>- reflexes keep <b>vital organs</b> perfused: {{c1::nonprogressive}}<br>- <b>hypoxia</b> spreads with lactic acidosis: {{c1::progressive}}<br>- <b>cell injury</b> no longer reverses: {{c1::irreversible}}"),
    "V-pilar", C_, "Três estágios do choque", 4, "lâmina 4; Robbins p.132; provas 2017 P4 3.1, 2016 P2 4.3, 2025 P4 1.6", motivacao="m13", organizador=True,
    organizacao_fonte="livros/robbins-cap4-choque.txt", organizacao_trecho="Uma fase inicial não progressiva durante a qual os mecanis",
    fontes=F("lâmina 4", "Mecanismos compensatórios ativados – neuro-humorais"), sem_imagem="lâmina 4 é lista em texto",
    extra="Exams ask the phase from the case: compensated, then decompensated with hypotension, lactate and organ failure, then irreversible.<br>Massive bleeding can kill before any compensation."),
 au("k-compensacao", "In early nonprogressive <b>shock</b>, baroreceptors raise heart rate and vasoconstriction, and the kidney retains sodium and water through {{c1::renin-angiotensin-aldosterone}}",
    "V-prova", C_, "Compensação neuro-humoral", 4, "lâmina 4; prova 2017 P4 3.1; cruzadas 6, 7, 10, 21", motivacao="m14",
    fontes=F("lâmina 4", "Baroceptores, liberação catecolaminas, estimulação SNA-S"), sem_imagem="lâmina 4 é texto",
    extra="Catecholamines and the sympathetic system drive the tachycardia and vasoconstriction; ADH also retains water.<br>Skin vasoconstriction explains the cold, pale skin of developed shock."),
 au("k-areas-privilegiadas", "During compensated <b>shock</b>, coronary and cerebral vessels keep their flow because they respond little to {{c1::sympathetic}} vasoconstriction",
    "A-aula", C_, "Coração e cérebro: áreas privilegiadas", 4, "lâmina 4; Robbins p.132", motivacao="m15",
    fontes=F("lâmina 4", "Perfusão mantida – áreas privilegiadas"), sem_imagem="lâmina 4 é texto",
    extra="Blood is redirected from skin, gut and kidney to the heart and brain.<br>This is why the kidney is among the first organs to suffer."),
 au("k-progressiva-acidose", "In progressive <b>shock</b>, hypoxia shifts cells to anaerobic glycolysis, and the resulting {{c1::lactic acidosis}} blunts the vasomotor response, so arterioles dilate and blood pools",
    "V-prova", C_, "Fase progressiva: acidose e represamento", 4, "lâmina 4; Robbins p.132; cruzadas 3, 18", motivacao="m16",
    fontes=F("lâmina 4", "Redução de pH redução da resposta vasomotora"), sem_imagem="lâmina 4 é texto",
    extra="Pooled blood lowers cardiac output further and injures the endothelium, setting up DIC.<br>Generalized hypoxia now reaches vital organs."),
 au("k-irreversivel", "In irreversible <b>shock</b>, death follows even after the hemodynamics are corrected, and acute tubular necrosis with {{c1::anuria}} marks this stage",
    "A-aula", C_, "Fase irreversível", 4, "Robbins p.132; prova 2016 P2 4.3; cruzadas 9", motivacao="m17",
    fontes=F("Robbins p.132", "mesmo se os defeitos hemodinâmicos fossem corrigidos, a sobrevi-"), sem_imagem="estágio sem lâmina própria",
    extra="Cell injury is so extensive that fixing pressure and flow no longer helps: lysosomal enzymes leak, nitric oxide depresses the myocardium and the ischemic gut lets bacteria in.<br>Multiple organ failure follows."),
 K(1472161049375, "A-aula", C_, "Cardiogênico: pele fria", 4, "Robbins p.133: pele fria e pegajosa no cardiogênico"),
 K(1472161017955, "A-aula", C_, "Hipovolêmico: pele fria", 4, "Robbins p.133: pele fria e pegajosa"),
 K(1472161083979, "A-aula", C_, "Distributivo: pele quente", 4, "Robbins p.133: séptico com pele quente"),
 # ---------- Lâmina 5: hipovolêmico ----------
 K(1472161014695, "V-hy", D_, "Causas do hipovolêmico", 5, "lâmina 5; cruzadas 1"),
 au("k-hipovolemico-precarga", "In <b>hypovolemic shock</b>, lost volume lowers venous return, so less ventricular stretch weakens contraction by the {{c1::Frank-Starling}} mechanism and stroke volume falls despite tachycardia",
    "A-aula", D_, "Hipovolêmico: pré-carga baixa", 5, "transcrição p.8", motivacao="m20",
    fontes=F("transcrição p.8", "quanto menos sangue chega, menos eu dilato, menos eu consigo gerar contratilidade"), sem_imagem="lâmina 5 é lista de causas",
    extra="Preload and filling pressures are severely low, which is why only volume corrects it.<br>Sodium retention cannot replace the lost red cells."),
 K(1472161037446, "A-aula", D_, "Hipovolêmico: tratar com volume", 5, "transcrição p.8: só se resolve com volume"),
 # ---------- Lâminas 6–8: cardiogênico ----------
 K(1472161040604, "V-hy", E_, "Causas do cardiogênico", 6, "lâmina 6"),
 K(1472161046165, "V-prova", E_, "Tamponamento e TEP: obstrutivo", 6, "lâmina 6 (compressão extrínseca); prova 2025 P4 1.6"),
 au("k-tamponamento-pvc", "In <b>cardiac tamponade</b>, venous blood returns but cannot fill the compressed heart, so central venous pressure is {{c1::high}}, unlike hypovolemic shock",
    "A-aula", E_, "Tamponamento: PVC alta", 6, "transcrição p.10", motivacao="m22",
    fontes=F("transcrição p.10", "a pressão venosa central está lá na lua"), sem_imagem="lâmina 6 é lista",
    extra="Both fill the ventricle poorly, but hypovolemia lacks blood while tamponade blocks its entry.<br>A ruptured infarct can fill the pericardium with blood (hemopericardium)."),
 au("k-estenose-aortica", "In <b>outflow obstruction</b> such as aortic stenosis, blood cannot leave the heart, so a large {{c1::residual volume}} remains and the ejection fraction is low",
    "A-aula", E_, "Obstrução da via de saída", 6, "lâmina 6; transcrição p.10", motivacao="m58",
    fontes=F("lâmina 6", "obstrução da via de saída"), sem_imagem="lâmina 6 é lista",
    extra="The ventricle dilates; overstretch uncouples actin and myosin and damages the myocardium secondarily.<br>Treatment is to open the valve."),
 au("k-ciclo-cardiogenico", "In <b>cardiogenic shock</b>, hypotension lowers {{c1::coronary perfusion}}, and the resulting ischemia worsens the failing myocardium",
    "A-aula", E_, "Ciclo vicioso do cardiogênico", 7, "lâminas 7–8; transcrição p.12", motivacao="m23",
    fontes=F("transcrição p.12", "Se diminuir a perfusão coronariana, gera isquemia no meu coração"), imagem="pt70-ciclo-cardio.png",
    extra="Meanwhile renin, angiotensin and aldosterone raise afterload and volume, adding cardiac work.<br>Treatment must fix the pump (revascularize, open the valve, transplant)." + IMG("ciclo-cardio")),
 # ---------- Lâminas 9–10: séptico ----------
 au("k-septico-uti", "<b>Septic shock</b> is the leading cause of death in {{c1::intensive care}} units, with mortality of 25 to 50%",
    "A-aula", F_, "Séptico mata mais em UTI", 9, "lâmina 9; Robbins p.129", motivacao="m25",
    fontes=F("lâmina 9", "Frequente em unidades de terapia intensiva"), sem_imagem="lâmina 9 é texto",
    extra="Incidence rises with invasive procedures and more immunosuppressed patients.<br>DIC raises the mortality further."),
 au("k-septico-disseminada", "<b>Septic shock</b> needs a {{c1::disseminated}} infection by gram-positive bacteria, gram-negative bacteria or fungi",
    "A-aula", F_, "Séptico exige infecção disseminada", 10, "lâmina 10; transcrição p.14", motivacao="m26",
    fontes=F("transcrição p.14", "tem que ser um quadro sistêmico"), sem_imagem="lâmina 10 é texto",
    extra="Local infection causes local vasodilation that the body can compensate.<br>Robbins notes gram-positive bacteria are now the most frequent cause, so 'endotoxic shock' is a poor name."),
 au("k-endotelio-septico", ORG("<b>Activated endothelium</b> in sepsis, by mechanism:<br>- <b>tissue factor</b> up, thrombomodulin down: {{c1::thrombosis}}<br>- increased <b>permeability</b>: {{c1::edema}}<br>- inducible <b>nitric oxide</b>: {{c1::vasodilation}}"),
    "V-pilar", F_, "Endotélio ativado na sepse", 10, "lâmina 10; Robbins p.130–131; cruzadas 28", motivacao="m27", organizador=True,
    organizacao_fonte="fontes/slides.txt", organizacao_trecho="Ativação endotelial\n• Trombose\n• Aumento permeabilidade",
    fontes=F("lâmina 10", "Vasodilatação / produção de NO"), imagem="pt70-robbins-sepse.png",
    extra="Microbial products and cytokines trigger all three, which explains clots, edema and hypotension together." + IMG("robbins-sepse")),
 au("k-sirs-sepse", "<b>Septic shock</b> is sepsis with persistent {{c1::hypotension}} despite fluid resuscitation",
    "A-aula", F_, "Choque séptico: hipotensão apesar de volume", 10, "lâmina 9; Bibliografia I tabela 1", motivacao="m31",
    fontes=F("Bibliografia I tabela 1", "septic shock: sepsis with hypotension despite adequate fluid resuscitation"), sem_imagem="definição em texto",
    extra="Sepsis is a systemic inflammatory response caused by infection.<br>When volume no longer restores pressure, the vasodilation is the problem, not the volume."),
 sh(1791667097913, "azul", F_, "Anafilatoxinas: vasodilatação e permeabilidade", 10, "F-20261110-CLAUDE-03: suspenso em outra aula (31 Complemento), vem dessuspenso para Davi reavaliar; C3a/C5a do complemento na sepse", reavaliar=True),
 au("k-complemento", "Microbial products in <b>sepsis</b> activate {{c1::complement}}, and its fragments C3a and C5a help activate the endothelium",
    "A-aula", F_, "Complemento na sepse", 10, "lâmina 10; prova 2017 P4 3.2", motivacao="m60",
    fontes=F("lâmina 10", "ativação do complemento"), sem_imagem="lâmina 10 é texto",
    extra="C5a also recruits neutrophils and raises vascular permeability.<br>Complement joins TLR signaling and cytokines in the same inflammatory storm."),
 au("k-hiperglicemia", "In <b>sepsis</b>, gluconeogenesis and insulin resistance cause hyperglycemia, which impairs {{c1::neutrophil}} function",
    "A-aula", F_, "Hiperglicemia da sepse", 10, "lâmina 10; Robbins p.131", motivacao="m28",
    fontes=F("lâmina 10", "Hiperglicemia – resistência à insulina e gliconeogênese"), sem_imagem="lâmina 10 é texto",
    extra="TNF, IL-1, catecholamines and cortisol drive glucose production and block insulin release.<br>High glucose also raises endothelial adhesion molecules."),
 au("k-adrenal-insuf", "After an early burst of cortisol, <b>sepsis</b> often leads to relative {{c1::adrenal insufficiency}}",
    "A-aula", F_, "Insuficiência adrenal relativa", 10, "lâmina 10; Robbins p.131", motivacao="m29",
    fontes=F("lâmina 10", "Insuficiência adrenal e redução de glicocorticóides"), sem_imagem="lâmina 10 é texto",
    extra="Synthesis is depressed, or DIC necroses the glands (Waterhouse-Friderichsen).<br>This is why physiologic doses of corticosteroids are given."),
 au("k-corticoide", "In <b>septic shock</b>, a physiologic dose of corticosteroids corrects relative adrenal insufficiency, but a high dose deepens {{c1::immunosuppression}}",
    "A-aula", F_, "Corticoide no choque séptico: prós e contras", 10, "objetivo e-Disciplinas 6; lâmina 10; Robbins p.131", motivacao="m59",
    fontes=F("objetivo e-Disciplinas 6", "pontos positivos e negativos do uso de corticosteróides no choque séptico"), sem_imagem="lâmina 10 é texto",
    extra="Replacing cortisol restores the vessel response to catecholamines when adrenal output falls.<br>A high dose, however, suppresses immunity in a patient already prone to new infections."),
 au("k-imunossupressao", "In <b>sepsis</b>, counter-regulatory mediators such as IL-10 and soluble TNF receptors produce {{c1::immunosuppression}}, with lymphocyte apoptosis and anergy",
    "V-prova", F_, "Imunossupressão contra-regulatória", 10, "lâmina 10; apostila Aula 13; cruzadas 29; prova 2017 P4 3.2", motivacao="m30",
    fontes=F("apostila Aula 13", "monócitos secreto-"), sem_imagem="lâmina 10 é texto",
    extra="The immune system tries to shut down an overwhelming response.<br>Too little control keeps the shock; too much leaves the patient open to new infections."),
 # ---------- Lâminas 11–16: LPS ----------
 K(1500571132898, "A-aula", G_, "Endotoxina na parede Gram-negativa", 11, "lâmina 11"),
 K(1500571400832, "A-aula", G_, "Endotoxina é LPS", 11, "lâmina 11"),
 K(1500572039288, "V-hy", G_, "LPS liga CD14/TLR4 do macrófago", 11, "lâmina 11; Bibliografia II"),
 K(1500571909097, "V-hy", G_, "Endotoxina libera TNF, IL-1, IL-6", 11, "lâmina 11"),
 K(1500572318680, "A-aula", G_, "LPS ativa complemento (C3a, C5a)", 11, "lâmina 10: fatores do complemento"),
 au("k-citocinas-ordem", "After <b>LPS</b> enters the blood, TNF and IL-1 peak first and {{c1::IL-6}} rises later",
    "A-aula", G_, "Ordem das citocinas", 12, "lâmina 12 (curva)", motivacao="m33",
    fontes=F("lâmina 12", "LPS"), imagem="pt70-curva-lps.png",
    extra="TNF and IL-1 induce IL-6, which drives the acute phase response in the liver." + IMG("curva-lps")),
 au("k-lps-dose", ORG("Effect of <b>LPS</b> by the amount reaching the body:<br>- <b>low</b>: monocyte and endothelial activation, {{c1::local inflammation}}<br>- <b>moderate</b>: TNF and IL-1 cause {{c1::fever}}, neutrophilia and acute phase proteins<br>- <b>high</b>: {{c1::vasodilation}}, low myocardial contractility, ARDS and DIC, which is septic shock"),
    "V-pilar", G_, "Efeito do LPS pela dose", 14, "lâminas 14–15; apostila Aula 13", motivacao="m34", organizador=True,
    organizacao_fonte="fontes/slides.txt", organizacao_trecho="LPS em quantidade moderada\n– Liberação NO e PAF",
    fontes=F("lâmina 14", "LPS em grande quantidade – choque séptico"), imagem="pt70-lps-dose.png",
    extra="The same mediators protect in small amounts and kill in large ones." + IMG("lps-dose")),
 K(1500572412428, "V-hy", G_, "LPS ativa fator tecidual: CIVD", 14, "lâmina 14: ativação do sistema de coagulação"),
 au("k-autoperpetuacao", "<b>Septic shock</b> perpetuates itself because hypoperfusion causes {{c1::necrosis}}, which releases more inflammatory mediators",
    "V-prova", G_, "Autoperpetuação do séptico", 16, "lâmina 16; transcrição p.16; prova 2024 P4 2.5", motivacao="m36",
    fontes=F("transcrição p.16", "Necrose. Quando acontece a necrose? Mais inflamação"), sem_imagem="a figura da lâmina 16 tem letras pequenas",
    extra="DAMPs from dead cells keep inflammation going even after the bacteria are gone.<br>Ischemia, edema and microthrombi reach every organ, and the patient dies of multiple organ failure (kidney, lung, liver, heart).<br>Massive necrosis alone, as after high-dose chemotherapy, can cause distributive shock."),
 # ---------- Lâminas 17–21: órgãos ----------
 K(1473707286558, "V-hy", H_, "SARA: dano alveolar difuso", 17, "lâmina 17; cruzadas 8"),
 K(1473707295145, "A-aula", H_, "Permeabilidade alvéolo-capilar", 18, "lâmina 18: alvéolo inflamado"),
 K(1473707313998, "V-hy", H_, "Membranas hialinas", 19, "lâmina 19", extra_add=IMG("pulmao")),
 K(1473707300427, "V-prova", H_, "Edema não cardiogênico na SARA", 19, "transcrição p.20; prova 2024 P4 2.6"),
 K(1475353508984, "V-hy", H_, "NTA: perda de núcleos", 20, "lâmina 20; transcrição p.24", extra_add=IMG("rim")),
 K(1475353550626, "A-aula", H_, "NTA isquêmica: fluxo renal baixo", 20, "lâmina 17; cruzadas 15", sem_imagem="a histologia da NTA está em 1475353508984"),
 au("k-esplenite", "In septic <b>shock</b>, the spleen shows splenitis because excess {{c1::neutrophils}} release enzymes that destroy its fragile framework and soften it",
    "A-aula", H_, "Esplenite séptica", 17, "lâmina 17; transcrição p.20", motivacao="m41",
    fontes=F("transcrição p.20", "Isso pode gerar uma esplenite, um quadro que é reacional na sepse"), sem_imagem="sem figura de baço nas lâminas",
    extra="The spleen also shows congestion, edema and sometimes infarcts.<br>Neutrophils pass in large numbers through a fragile framework, so the organ becomes soft."),
 au("k-adrenal-morfo", "In <b>shock</b>, the adrenal cortex thins because its cells use stored {{c1::lipids}} to make corticosteroids",
    "A-aula", H_, "Adrenal: depleção de lipídios corticais", 21, "lâminas 17 e 21; transcrição p.20; Robbins p.132", motivacao="m42",
    fontes=F("Robbins p.132", "há depleção de células lipídicas corticais"), sem_imagem="a foto da lâmina 21 mostra hemorragia, não a depleção de lipídios",
    extra="This is stress activity, not exhaustion: the cortex spends its lipid stores on corticosteroid synthesis.<br>In severe cases the gland turns hemorrhagic (Waterhouse-Friderichsen, see the DIC cards)."),
 K(1462390432656, "A-aula", H_, "Waterhouse: hemorragia adrenal bilateral", 21, "lâmina 21; transcrição p.26"),
 K(1462390449708, "V-hy", H_, "Waterhouse após CIVD por meningococo", 21, "lâmina 21; prova 2016 P2 4.4", sem_imagem="a foto da adrenal hemorrágica fica no card irmão 1462390432656"),
 # ---------- Lâminas 22–24: CIVD ----------
 K(1474059974028, "V-prova", I_, "CIVD é sempre secundária", 22, "lâmina 22; cruzadas 17"),
 K(1474059969452, "V-pilar", I_, "Consumo causa sangramento", 22, "lâmina 22; prova 2016 P2 4.5; cruzadas 23"),
 K(1581706710885, "A-aula", I_, "CIVD consome pró e anticoagulantes", 22, "Bibliografia II"),
 au("k-fatores-figado", "Coagulation factors are made in the liver and the {{c1::mononuclear phagocyte}} system, so production cannot keep pace with consumption in <b>DIC</b>",
    "A-aula", I_, "Onde se produzem os fatores", 24, "lâmina 24", motivacao="m61",
    fontes=F("lâmina 24", "fígado e sistema fagocítico mononuclear"), sem_imagem="lâmina 24 é esquema de revisão da coagulação",
    extra="Replacement has a ceiling, while consumption in DIC is massive and continuous.<br>A sick liver makes the deficit even worse."),
 # ---------- Lâminas 25–28: patogênese ----------
 au("k-civd-gatilhos", ORG("<b>DIC</b> triggers by how they start clotting:<br>- adenocarcinoma <b>mucin</b>, placenta, leukemic granules, endotoxin: {{c1::thromboplastic}} substances<br>- <b>lupus</b> immune complexes, burns, meningococci: {{c1::endothelial injury}}"),
    "V-pilar", J_, "Dois gatilhos da CIVD", 25, "lâmina 25; transcrição p.34–36; prova 2016 P2 4.4; cruzadas 13, 19", motivacao="m47", organizador=True,
    organizacao_fonte="fontes/slides.txt", organizacao_trecho="Liberação de Fatores Tromboplásticos\n– Muco de alguns adenocarcinomas",
    fontes=F("lâmina 25", "Lesão Endotelial Difusa"), imagem="pt70-civd-patogenese.png",
    extra="Either way tissue factor reaches the blood in thousands of capillaries at once." + IMG("civd-patogenese")),
 K(1474059992945, "A-aula", J_, "Adenocarcinoma: mucina", 25, "lâmina 25"),
 K(1474059977107, "A-aula", J_, "Obstétrica: líquido amniótico", 25, "lâmina 25: produtos placentários"),
 K(1474059996043, "A-aula", J_, "LPA: grânulos primários", 25, "lâmina 25: grânulos leucêmicos"),
 K(1474059980809, "V-hy", J_, "Sepse Gram-negativa", 25, "lâmina 25"),
 K(1500572728589, "V-prova", J_, "Meningococcemia", 25, "lâmina 25; prova 2016 P2 4.4; cruzadas 13"),
 au("k-civd-endotoxina", "In <b>endotoxemia</b>, IL-1 and TNF raise tissue factor and lower endothelial {{c1::thrombomodulin}}, switching off the <b>protein C</b> brake",
    "V-pilar", J_, "Citocinas tiram o freio anticoagulante", 27, "lâmina 27; transcrição p.40; Bibliografia II", motivacao="m48",
    fontes=F("transcrição p.40", "diminuir os mecanismos anticoagulantes do endotélio, como a trombomodulina"), sem_imagem="lâmina 27 é esquema em texto",
    extra="Monocytes are the main source of tissue factor, and PAI-1 also blocks fibrinolysis.<br>So coagulation is accelerated and its brakes fail at the same time."),
 K(1474059967657, "V-hy", J_, "Microtrombos: isquemia", 28, "lâmina 28; cruzadas 12"),
 K(1474059971725, "V-hy", J_, "Sangramento em punção e mucosas", 28, "lâmina 28: eventos hemorrágicos"),
 au("k-civd-fibrinolise", "In <b>DIC</b>, plasmin activated by the clots produces {{c1::fibrin degradation}} products that also block clotting",
    "A-aula", J_, "Fibrinólise favorece sangramento", 26, "lâmina 26; Bibliografia II; cruzadas 27", motivacao="m51",
    fontes=F("lâmina 26", "PDF"), sem_imagem="a lâmina 26 está no organizador dos gatilhos",
    extra="Bleeding comes from consumption plus fibrinolysis, so D-dimer is high.<br>Fibrin strands in capillaries also cut red cells into schistocytes."),
 K(1474060012250, "V-hy", J_, "Esquizócitos", 26, "lâmina 26: anemia hemolítica microangiopática"),
 au("k-civd-nao-sela", "In <b>DIC</b> the endothelial injury continues, but new vascular lesions cannot be sealed because platelets and factors have been {{c1::consumed}}",
    "V-prova", J_, "Lesão nova não coagula", 28, "lâmina 28; prova 2016 P2 4.5", motivacao="m62",
    fontes=F("lâmina 28", "hemorragia"), sem_imagem="lâmina 28 é texto",
    extra="This is why a DIC patient can bleed into the brain: the lesion is new, the clotting supply is gone."),
 K(1553851782503, "V-hy", J_, "Laboratório da CIVD", 28, "Bibliografia II"),
 K(1474060008420, "V-hy", J_, "Tempo de sangramento longo", 28, "Bibliografia II; deixado pela 69"),
 K(1474060029957, "V-hy", J_, "Tratar a causa de base", 28, "transcrição p.44"),
 # ---------- Lâminas 29–33: morfologia ----------
 au("k-civd-peteq", "Consumed platelets and factors in <b>DIC</b> cause diffuse bleeding, where pinpoint hemorrhages are {{c1::petechiae}} and larger ones {{c1::ecchymoses}}",
    "A-aula", K_, "Petéquias e equimoses", 29, "lâminas 29–30; transcrição p.46", motivacao="m57",
    fontes=F("transcrição p.46", "O coração fica cheio de petéquia"), imagem="pt70-purpura.png",
    extra="The skin shows purpura (first photo) and the heart surface is dotted with petechiae (second photo)." + IMG("purpura") + IMG("petequias")),
 au("k-civd-microtrombos", "The microscopic hallmark of <b>DIC</b> is fibrin thrombi in the {{c1::capillaries}} of lung, brain, kidney and heart",
    "A-aula", K_, "Microtrombos de fibrina", 31, "lâminas 31–33; transcrição p.48–50; prova 2016 P2 4.4", motivacao="m55",
    fontes=F("transcrição p.48", "Um trombinho dentro do capilar"), imagem="pt70-capilar.png",
    extra="Thousands of capillary microthrombi consume far more platelets and factors than one clot in a large vessel.<br>The photo shows a fibrin thrombus in a pulmonary capillary." + IMG("capilar")),
 au("k-civd-rim", "Fibrin thrombi in the {{c1::glomerular}} capillaries during <b>DIC</b> cause renal failure",
    "A-aula", K_, "Trombos glomerulares", 33, "lâmina 33; transcrição p.52", motivacao="m56",
    fontes=F("transcrição p.52", "Trombinho em vaso renal é uma encrenca"), imagem="pt70-glomerulo.png",
    extra="The trichrome shows red fibrin filling glomerular loops; the myocardium has thrombi too." + IMG("glomerulo")),
]
# Lacunas do AnKing: sem negrito/itálico/sublinhado dentro do cloze; lacunas longas reescritas no mínimo (F-20261108-CODEX-01)
from nebli.spec_lib import _call as _ac
_TXT = {
 1552605404493: 'Systemic inflammatory response syndrome (<b>SIRS</b>) is defined by ≥ 2 of the following:<br><br><div><b>Temp</b>: &lt; {{c1::36°C (96.8°F)}} <u>or</u> &gt; {{c1::38°C (100.4°F)}}</div><div><b>HR</b>: &gt; {{c1::90}} bpm</div><div><b>WBC</b>: &lt; {{c1::4,000}} <u>or</u>  &gt; {{c1::12,000}} <u>or</u> immature forms &gt; {{c1::10}}%</div><div><b>RR</b>: &gt; {{c1::20}} breaths/min <u>or</u> P<sub>a</sub>CO<sub>2</sub> &lt; {{c1::32}} mmHg</div>',
 1471375678230: "<b>Mean arterial pressure</b> equals {{c1::cardiac output}} times {{c1::systemic vascular resistance}}",
 1500571909097: "<u>Endotoxin</u> triggers the release of three <b>cytokines</b>: {{c1::TNF}}, {{c1::IL-1}} and {{c1::IL-6}}",
 1500572412428: "<b>Endotoxin</b> of <u>gram negative bacteria</u> can activate {{c1::tissue factor}} (factor III), resulting in coagulation and possible {{c2::DIC}}",
 1473707286558: "<b>Acute respiratory distress syndrome</b> (ARDS) is caused by {{c2::diffuse alveolar damage}} with impairment of the {{c1::alveolar-capillary}} <b>interface</b>",
 1473707401320: "In <b>ARDS</b>, activation of {{c2::neutrophils}} by proinflammatory <b>cytokines</b> induces {{c3::free radical}} and {{c3::protease}}-mediated damage of {{c1::both}} type I and II pneumocytes",
 1474059964300: "<b>Disseminated intravascular coagulation</b> (DIC) occurs due to <u>pathologic</u> activation of the {{c1::coagulation cascade}}",
 1474059974028: "<b>Disseminated intravascular coagulation</b> (DIC) is almost always {{c1::secondary}} to another disease",
 1474059996043: "<b>Disseminated intravascular coagulation</b> (DIC) may occur secondary to <u>malignancy</u>, such as {{c1::acute promyelocytic leukemia}} (APL), due to activation of the coagulation cascade by <b>primary granules</b>",
 1474060012250: "What type of <u>red blood cell</u> is associated with <b>disseminated intravascular coagulation</b> (DIC)?<br><br>{{c1::Schistocytes}}",
}
_EXT = {1474060012250: "- They come from microangiopathic hemolytic anemia: fibrin strands in small vessels cut red cells"}
_FMT = _re.compile(r"(\{\{c\d+::)(.*?)(\}\})", _re.S)
def _limpa(t):
    t = _FMT.sub(lambda m: m.group(1) + _re.sub(r"</?(b|i|u)>", "", m.group(2)) + m.group(3), t)
    return _re.sub(r"(\}\})<(b|i|u)>\s*</\2>", r"\1", t)
_ak = [c for c in CARDS if c["kind"] == "text"]
_live = {n["noteId"]: n["fields"].get("Text", {}).get("value", "") for n in _ac("notesInfo", notes=[c["src"] for c in _ak])}
for c in _ak:
    novo = _TXT.get(c["src"]) or _limpa(_live.get(c["src"], ""))
    if novo and novo != _live.get(c["src"]):
        c.setdefault("fields_override", {})["Text"] = novo
    if c["src"] in _EXT:
        c["extra_add"] = _EXT[c["src"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")

VERSO = {
 "ak1471375678230": "- Shock lowers either term: cardiac output (hypovolemic, cardiogenic) or resistance (distributive)",
 "ak1472161020896": "- Little blood returns, so filling pressures are low",
 "ak1472161027631": "- Low preload lowers stroke volume despite tachycardia",
 "ak1472161030560": "- Compensatory vasoconstriction tries to hold the pressure",
 "ak1472161054773": "- The pump itself fails, so stroke volume drops",
 "ak1472161058426": "- Renin–angiotensin and sympathetic tone constrict, raising afterload",
 "ak1472161090368": "- Tachycardia with low resistance makes more blood leave the heart, but it is badly distributed",
 "ak1472161128581": "- Vasodilation is the cause of distributive shock, not a consequence",
 "ak1472161087300": "- The dilated container holds the same volume at lower pressure",
 "ak1472161073961": "- All three dilate the container; only the mediator differs",
 "ak1472161094503": "- Sympathetic loss lowers both resistance and heart rate<br>- The lesson table shows spinal shock with output up, like other distributive types; with a high cord lesion the slow heart can make output fall",
 "ak1472161049375": "- The pump fails and vessels constrict, as in hypovolemic shock",
 "ak1472161017955": "- Peripheral vasoconstriction redirects blood to vital organs",
 "ak1472161083979": "- Early septic vasodilation keeps the skin warm and flushed",
 "ak1472161014695": "- All lose content: blood or plasma",
 "ak1472161037446": "- The problem is content, so only volume corrects it",
 "ak1472161040604": "- All fail the pump: muscle, rhythm or valves",
 "ak1472161046165": "- A massive embolus makes the right ventricle fail: obstructive shock",
 "ak1552605404493": "- Sepsis is SIRS caused by infection; septic shock adds hypotension despite fluids",
 "ak1500571132898": "- Gram-positive bacteria and fungi cause septic shock through other components",
 "ak1500571400832": "- LPS is what TLR4 recognizes",
 "ak1500572039288": "- This switches on innate immunity systemically",
 "ak1500571909097": "- These cytokines act on the endothelium",
 "ak1500572318680": "- Anaphylatoxins add vasodilation and permeability",
 "ak1500572412428": "- Monocytes and endothelium expose tissue factor in many vessels at once",
 "ak1473707286558": "- In septic shock this is called shock lung",
 "ak1473707295145": "- Protein and cells pour into the alveoli",
 "ak1473707313998": "- The membranes thicken the diffusion barrier",
 "ak1473707300427": "- Cardiogenic edema is hydrostatic; septic edema is from permeability",
 "ak1473707401320": "- This is inflammation, not congestion",
 "ak1475353508984": "- Without tubular cells there is no ion reabsorption, so no osmotic gradient: oliguria or anuria",
 "ak1475353550626": "- Shock diverts blood away from the kidney",
  "ak1462390432656": "- DIC and sepsis make the adrenal hemorrhagic",
 "ak1462390449708": "- Meningococci injure endothelium directly as well",
  "ak1474059964300": "- It always starts from another disease that activates clotting",
 "ak1474059974028": "- Treat the underlying disease, not only the clotting",
 "ak1474059969452": "- Production cannot keep pace, so bleeding follows clotting",
 "ak1581706710885": "- Antithrombin and protein C are consumed too",
 "ak1474059992945": "- Mucin acts as a thromboplastic substance",
 "ak1474059977107": "- Placental products in fetal distress start the cascade",
 "ak1474059996043": "- Leukemic granules are thromboplastic",
 "ak1474059980809": "- Endotoxin raises tissue factor on monocytes",
 "ak1500572728589": "- Meningococci also injure the endothelium directly",
 "ak1474059967657": "- These are the thrombotic events of DIC",
 "ak1474059971725": "- Bleeding comes after factors and platelets are used up",
  "ak1553851782503": "- Consumption explains each result",
 "ak1474060002782": "- Factors are consumed, so both pathways are slow",
 "ak1474060006401": "- Platelets are trapped in microthrombi",
 "ak1474060008420": "- Few platelets prolong primary hemostasis",
 "ak1474060029957": "- Supportive replacement fails if the trigger persists",
 "ak1472161006747": None,
}
for c in CARDS:
    v = VERSO.get(c["key"])
    if v and c["kind"] != "autoral":
        c["extra_add"] = v + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
finalizar(CARDS, HERE, BUSCA)
DUPLICACAO = {"k-imunossupressao": "ganho: imunossupressão contra-regulatória da própria sepse (IL-10, receptores solúveis de TNF); k-corticoide cobra o efeito adverso do corticoide em dose alta, outro mecanismo com a mesma palavra", "k-corticoide": "ganho: o contra do corticoide em dose alta (objetivo 6); k-imunossupressao ensina a imunossupressão contra-regulatória da própria sepse, outro mecanismo com a mesma palavra", "ak1472161017955": "ganho: pele do hipovolêmico; 1472161049375 é a do cardiogênico (mesma resposta fria e pegajosa, tipos diferentes, contraste com o distributivo quente)", "ak1472161049375": "ganho: pele do cardiogênico; 1472161017955 é a do hipovolêmico (mesma resposta, tipos diferentes, contraste com o distributivo quente)", "k-choque-causas": "ganho: as duas causas da hipotensão (débito e volume efetivo); 1472161006747 define choque por perfusão", "k-tipos-componente": "ganho: o eixo conteúdo/bomba/continente; os AnKing listam causas por tipo", "k-endotelio-septico": "ganho: as três consequências do endotélio ativado juntas; os AnKing de LPS cobram receptores e citocinas", "ak1472161020896": "ganho: perfil hemodinâmico/laboratorial de hipovolêmico (pré-carga); a resposta (aumenta/diminui) só faz sentido com o tipo e a variável da frente, que mudam em cada card", "ak1472161054773": "ganho: perfil hemodinâmico/laboratorial de cardiogênico (débito); a resposta (aumenta/diminui) só faz sentido com o tipo e a variável da frente, que mudam em cada card", "ak1472161128581": "ganho: perfil hemodinâmico/laboratorial de distributivo (RVP); a resposta (aumenta/diminui) só faz sentido com o tipo e a variável da frente, que mudam em cada card", "ak1472161027631": "ganho: perfil hemodinâmico/laboratorial de hipovolêmico (débito); a resposta (aumenta/diminui) só faz sentido com o tipo e a variável da frente, que mudam em cada card", "ak1472161087300": "ganho: perfil hemodinâmico/laboratorial de distributivo (PCWP); a resposta (aumenta/diminui) só faz sentido com o tipo e a variável da frente, que mudam em cada card", "ak1472161094503": "ganho: perfil hemodinâmico/laboratorial de distributivo do SNC (débito); a resposta (aumenta/diminui) só faz sentido com o tipo e a variável da frente, que mudam em cada card", "ak1472161030560": "ganho: perfil hemodinâmico/laboratorial de hipovolêmico (RVP); a resposta (aumenta/diminui) só faz sentido com o tipo e a variável da frente, que mudam em cada card", "ak1472161058426": "ganho: perfil hemodinâmico/laboratorial de cardiogênico (RVP); a resposta (aumenta/diminui) só faz sentido com o tipo e a variável da frente, que mudam em cada card", "ak1472161090368": "ganho: perfil hemodinâmico/laboratorial de séptico inicial (débito); a resposta (aumenta/diminui) só faz sentido com o tipo e a variável da frente, que mudam em cada card", "ak1474060008420": "ganho: perfil hemodinâmico/laboratorial de CIVD (tempo de sangramento); a resposta (aumenta/diminui) só faz sentido com o tipo e a variável da frente, que mudam em cada card", "k-civd-nao-sela": "ganho: por que uma lesão nova sangra (prova 2016 P2 4.5); 1474059969452 diz só que o consumo causa sangramento", "k-civd-microtrombos": "ganho: morfologia em capilares de vários órgãos e o porquê do consumo; ak1474059967657 liga microtrombos a isquemia e infarto"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"pt70-ciclo-cardio.png": "lâminas 7–8: ciclo vicioso do cardiogênico, isquemia miocárdica → disfunção do VE → hipoperfusão sistêmica, com a alça do SRAA; legível em largura útil", "pt70-tabela.png": "lâmina 3: tabela FC, VS, PVC, PCP, DC e RVP por tipo de choque, legível",
 "pt70-curva-lps.png": "lâmina 12: curvas de LPS, TNF, IL-1 e IL-6 no tempo", "pt70-robbins-sepse.png": "lâmina 13: Robbins fig. 4-20, endotoxina → endotélio → trombose, vasodilatação, imunossupressão",
 "pt70-lps-dose.png": "lâmina 15: efeitos do LPS em baixa, moderada e alta quantidade", "pt70-pulmao.png": "lâmina 19: alvéolo inflamado e pulmão de choque com membranas hialinas",
 "pt70-rim.png": "lâmina 20: glomérulo e túbulos sem núcleo (necrose tubular aguda)", "pt70-adrenal.png": "lâmina 21: adrenais hemorrágicas cortadas",
 "pt70-civd-patogenese.png": "lâmina 26: fluxograma da patogênese da CIVD até o sangramento", "pt70-purpura.png": "lâmina 29: púrpura e equimoses na pele",
 "pt70-petequias.png": "lâmina 30: petéquias no epicárdio", "pt70-capilar.png": "lâmina 31: trombo de fibrina em capilar pulmonar", "pt70-glomerulo.png": "lâmina 33: trombos glomerulares (tricrômico) e miocárdio"}
REVISAO = {}
ESCOPO = {"objetivo": "Choque: definição, tipos por componente, perfil hemodinâmico, estágios, patogenia do séptico e órgãos; CIVD: definição, gatilhos, consumo e morfologia",
          "centrais": [("pilares", *[c["key"] for c in CARDS if str(c.get("motivo", "")).startswith("V-")])],
          "exemplos": ["ak1500572728589", "ak1462390449708"], "outras_aulas": ["69 hemostasia", "64 hipersensibilidade", "38 inflamação aguda"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
