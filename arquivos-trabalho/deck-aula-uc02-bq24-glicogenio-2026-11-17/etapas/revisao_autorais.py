# Gera REVISAO-AUTORAIS.md: cada autoral com Modelo e Anti do seu tipo (trechos literais do MODELOS-AUTORAL conferidos).
import pathlib
R = pathlib.Path(__file__).resolve().parents[1]
M = (R.parents[1] / "flashcards/projeto/MODELOS-AUTORAL.md").read_text()
ANTI_T1 = ("1791628675323", "chromoblastomycosis mostly affects the {{c1::lower limbs}}")
ANTI_T2 = ("1792786400257", "silence its target by {{c1::Argonaute-mediated mRNA cleavage}}")
ANTI_T3 = ("1791023819869", "During peristalsis, circular muscle immediately behind the bolus {{c1::contracts}}")
ANTI_T4 = ("1792677734151", "Structural description of a virion: Capsid {{c1::symmetry}}")
ANTI_T5 = ("1792713388840", "O fígado ocupa principalmente o {{c1::hipocôndrio}} direito")
ANTI_T7 = ("1792166988890", "imunodeficiência mais comum num deck de base")
T = {
 "T1": ("1792695019413", "Adsorption binds a receptor that only some cells express, so the receptor largely determines viral {{c1::tropism}}", ANTI_T1),
 "T1b": ("1791557942606", "Azoles inhibit the conversion of {{c1::lanosterol}} to {{c1::ergosterol}}", ANTI_T1),
 "T1c": ("1793984252802", "In a healing wound, oxygen stays low after the inflammatory phase because {{c1::proliferating cells}} building new tissue consume it", ANTI_T1),
 "T2": ("1792786399910", "siRNA silencing / Long dsRNA cut into siRNAs: {{c2::Dicer}}", ANTI_T2),
 "T2b": ("1793889229410", "Na neurulação, as {{c2::pregas neurais}} fundem-se na linha mediana para formar o {{c1::tubo neural}}", ANTI_T2),
 "T3": ("1792175047836", "Dermatophyte spores coating the outside of the hair shaft form an {{c1::ectothrix}} infection, and spores inside it an {{c1::endothrix}} infection", ANTI_T3),
 "T3b": ("1791575690369", "Yeasts reproduce asexually mainly by {{c1::budding}}, which gives unequal cells, whereas {{c1::binary fission}} gives two equal cells", ANTI_T3),
 "T4": ("1792787231967", "<b>Regulatory RNAs</b> act by:<br><br>Folding into a ligand-sensitive shape: {{c1::riboswitch}}", ANTI_T4),
 "T4b": ("1793875228525", "Wound healing phases by time and event: / - platelet plug and fibrin: {{c1::hemostasis}}", ANTI_T4),
 "T5": ("1793875231450", "Scar formation results in {{c1::75%}} of tensile strength regained by {{c2::3}} months", ANTI_T5),
 "T5b": ("1792659604802", "Hepatic sinusoids are {{c1::discontinuous}} capillaries, allowing plasma macromolecules to reach hepatocytes.", ANTI_T5),
 "T7": ("1791000313954", "Vitamin K deficiency may occur in {{c1::newborns}} due to lack of {{c1::colonic bacteria}} that normally synthesize vitamin K", ANTI_T7),
}
for k, (m, mt, (a, at)) in T.items():
    assert mt in M, (k, "modelo"); assert at in M, (k, "anti")
A = [
 ("figado-musculo", "T3", "dois tecidos lado a lado pelo critério (para quem vai a glicose), lacuna no tecido", "ectotrix e endotrix viraram glicogênio hepático e muscular"),
 ("pontas", "T1", "condição (ponta redutora presa) explica onde a cadeia cresce, lacuna no nome", "receptor e tropismo viraram âncora na glicogenina e pontas não redutoras"),
 ("fosforolise", "T1b", "ação química (fosfato no lugar da água) e consequência, lacuna no produto", "ergosterol virou glicose-1-fosfato"),
 ("fosfoglicomutase", "T2", "etapa com o que a enzima faz visível e lacuna no agente", "Dicer virou fosfoglicomutase"),
 ("udp-glicose", "T1", "causa (G1P sem energia) leva à forma ativada, lacuna no nome", "receptor e tropismo viraram ativação com UTP"),
 ("glicogenina", "T1", "condição (sintase só alonga) explica o iniciador, lacuna no agente", "receptor e tropismo viraram iniciador e alongamento"),
 ("ramificadora", "T2", "etapa com o gatilho e o produto visíveis, lacuna na enzima", "Dicer virou enzima ramificadora"),
 ("custo-sintese", "T5", "número com a conta que o produz", "75% virou 2 ATP"),
 ("efeito-oposto", "T1", "causa (fosforilação com efeitos opostos) e consequência nomeada", "receptor e tropismo viraram fosforilação e ciclo fútil"),
 ("alosteria-tecido", "T3", "dois tecidos pelo regulador e pelo porquê, lacuna no efetor hepático", "ectotrix e endotrix viraram fosforilase hepática e muscular"),
 ("cascata", "T4", "passos visíveis por linha, lacuna em cada mensageiro ou quinase", "mecanismos de RNA viraram a cascata do AMPc"),
 ("inibidor-1", "T1b", "ação da PKA e consequência na fosfatase, lacuna no alvo", "ergosterol virou inibidor-1"),
 ("pde", "T1c", "ação (remover AMPc) e consequência (PKA inativa), lacuna na enzima", "O2 baixo virou AMPc removido"),
 ("sensor-glicose", "T1", "mecanismo (glicose expõe o fosfato) leva ao alvo liberado na lacuna", "receptor e tropismo viraram glicose e PP1"),
 ("g6p-pp1", "T1c", "condição (G6P acumulada) e consequência (sintase ligada), lacuna no agente", "O2 baixo virou G6P acumulada"),
 ("hexoquinase-ii", "T1", "efeito da insulina explicado pelo que a enzima faz, lacuna na enzima", "receptor e tropismo viraram indução e aprisionamento da glicose"),
 ("gierke-mecanismo", "T7", "condição visível, achado na lacuna, mecanismo na frente", "vitamina K virou glicose-6-fosfatase"),
 ("glicogenoses", "T4", "enzima que falta e o achado por linha, lacuna na doença", "mecanismos de RNA viraram enzimas das glicogenoses"),
 ("glicogenoses-raras", "T4", "enzima por linha com o tipo, lacuna na enzima", "mecanismos de RNA viraram glicogenoses VII e VIII"),
 ("hers-mcardle", "T3", "duas deficiências contrastadas pelo efeito, lacuna no porquê genético", "brotamento e fissão viraram fosforilase hepática e muscular"),
]
L = ["# REVISÃO DOS AUTORAIS — 29 Metabolismo do glicogênio (UC02 P2)", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL Parte D).", ""]
for key, t, sem, ad in A:
    m, mt, (a, at) = T[t]
    tipo = t[:2]
    L.append(f'- {key} — par: §{tipo} — tipo: {tipo} — MODELO {m} — ANTI {a} — modelo: "{mt}" — anti: "{at}" — semelhança: {sem} — adaptação: {ad}')
(R / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n")
print(len(A))
