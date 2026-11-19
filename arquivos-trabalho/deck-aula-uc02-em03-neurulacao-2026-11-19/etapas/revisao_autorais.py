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
 ('notocorda-processo', 'T2b', 'processo (bastão que cresce do nó) leva ao nome na lacuna', 'fusão das pregas virou processo notocordal'),
 ('espessamento', 'T1', 'condição (ectoderma sobre a notocorda) leva ao evento na lacuna, contra a gastrulação', 'receptor e tropismo viraram espessamento'),
 ('placa-tubo', 'T4', 'o que acontece por linha, lacuna na estrutura', 'mecanismos de RNA viraram pregas, sulco e tubo'),
 ('neuroporos', 'T1', 'mecanismo (zíper do meio para as pontas) explica quais aberturas fecham por último', 'receptor e tropismo viraram neuroporos'),
 ('folato', 'T1', 'mecanismo (proteína que liga folato) explica o risco', 'receptor e tropismo viraram ácido fólico'),
 ('dtn-tipos', 'T4', 'neuroporo por linha, lacuna no defeito', 'mecanismos de RNA viraram defeitos do tubo neural'),
 ('linhagem-neural', 'T2b', 'passo a passo do destino, lacuna no passo do meio', 'fusão das pregas virou neuroectoderma'),
 ('crista-emt', 'T1', 'mecanismo (perda de junções) permite migrar', 'receptor e tropismo viraram junções da crista'),
 ('crista-divisoes', 'T1', 'causa (destino pela posição no eixo) explica as divisões', 'receptor e tropismo viraram divisões da crista'),
 ('crista-multipotente', 'T1', 'causa (multipotência e migração) explica derivados espalhados', 'receptor e tropismo viraram multipotência'),
 ('crista-regioes', 'T4', 'derivados por linha, lacuna na região', 'mecanismos de RNA viraram regiões da crista'),
 ('somitos', 'T1', 'causa (blocos pareados) explica a segmentação', 'receptor e tropismo viraram segmentação'),
 ('intermediario', 'T1', 'posição (faixa entre paraxial e lateral) leva aos destinos na lacuna', 'receptor e tropismo viraram rins e gônadas'),
 ('linha-some', 'T5', 'fato situado no tempo (dia 25) com o porquê no verso', '75% virou dia 25'),
 ('somito-partes', 'T4', 'destino por linha, lacuna na parte do somito', 'mecanismos de RNA viraram partes do somito'),
 ('dobra-cc', 'T1', 'mecanismo (pregas cranial e caudal) leva à direção da curva', 'receptor e tropismo viraram dobramento céfalo-caudal'),
 ('dobra-lateral', 'T1', 'mecanismo (bordas se encontram) leva ao tubo', 'receptor e tropismo viraram tubo digestório'),
 ('lateral-folhas', 'T4', 'direção e destino por linha, lacuna na folha', 'mecanismos de RNA viraram folhas do mesoderma lateral'),
 ('saco-vitelino', 'T1', 'consequência (o tubo se fecha) leva à separação', 'receptor e tropismo viraram saco vitelino'),
 ('membranas', 'T3', 'duas extremidades pela mesma causa, lacunas nas membranas', 'ectotrix e endotrix viraram membranas bucofaríngea e cloacal'),
 ('estomodeu', 'T1', 'estrutura (membrana) separa o espaço na lacuna', 'receptor e tropismo viraram estomodeu'),
 ('amnio', 'T1', 'consequência (âmnio se expande) leva ao meio na lacuna', 'receptor e tropismo viraram líquido amniótico'),
]
L = ["# REVISÃO DOS AUTORAIS — 27 Neurulação e dobramento do corpo (UC02 P3)", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL Parte D).", ""]
for key, t, sem, ad in A:
    m, mt, (a, at) = T[t]
    tipo = t[:2]
    L.append(f'- {key} — par: §{tipo} — tipo: {tipo} — MODELO {m} — ANTI {a} — modelo: "{mt}" — anti: "{at}" — semelhança: {sem} — adaptação: {ad}')
(R / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n")
print(len(A))
