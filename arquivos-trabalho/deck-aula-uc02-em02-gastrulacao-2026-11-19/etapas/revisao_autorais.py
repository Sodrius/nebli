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
 ('decidua', 'T1', 'causa (progesterona) leva às células na lacuna', 'receptor e tropismo viraram decidualização'),
 ('fases-implantacao', 'T4', 'fase por linha com o que acontece, lacuna no nome', 'mecanismos de RNA viraram fases da implantação'),
 ('trofoblasto', 'T1', 'condição (após adesão) leva à camada invasiva na lacuna', 'receptor e tropismo viraram sinciciotrofoblasto'),
  ('bilaminar', 'T4', 'posição por linha, lacuna na cavidade ou membrana', 'mecanismos de RNA viraram cavidades do disco'),
 ('interviloso', 'T1', 'mecanismo (erosão dos capilares) leva ao espaço na lacuna', 'receptor e tropismo viraram espaço interviloso'),
 ('intersticial', 'T1', 'mecanismo (invasão até ficar coberto) leva ao tipo na lacuna', 'receptor e tropismo viraram implantação intersticial'),
 ('citotrofoblasto', 'T1', 'função (dividir e alimentar o sincício) leva ao nome', 'receptor e tropismo viraram citotrofoblasto'),
 ('epiblasto-folhetos', 'T1', 'causa (só ele passa pela linha) explica a origem dos folhetos', 'receptor e tropismo viraram epiblasto'),
 ('vilosidades', 'T4', 'critério (o que preenche) por linha, lacuna no tipo', 'mecanismos de RNA viraram vilosidades'),
 ('wolpert', 'T1', 'causa (plano do corpo) explica a importância', 'receptor e tropismo viraram folhetos e eixos'),
 ('dentro-fora', 'T3', 'dois destinos por posição, lacuna na superfície', 'ectotrix e endotrix viraram dentro e fora'),
 ('eventos', 'T4', 'evento por linha com o papel, lacuna no nome', 'mecanismos de RNA viraram eventos da gastrulação'),
 ('epiblasto', 'T3', 'dois tecidos pelo destino, lacuna no que forma o embrião', 'ectotrix e endotrix viraram epiblasto e hipoblasto'),
 ('linha-primitiva', 'T1', 'mecanismo (entrada das células) leva ao nome', 'receptor e tropismo viraram linha primitiva'),
 ('folhetos-posicao', 'T4', 'posição final por linha, lacuna no folheto', 'mecanismos de RNA viraram folhetos'),
 ('movimentos', 'T5b', 'fato com os movimentos que mudam forma e posição', 'capilar descontínuo virou extensão convergente'),
 ('derivados', 'T4', 'derivados por linha, lacuna no folheto', 'mecanismos de RNA viraram derivados'),
 ('mesoderma-faixas', 'T4', 'faixa por destino, lacuna na subdivisão', 'mecanismos de RNA viraram faixas do mesoderma'),
]
L = ["# REVISÃO DOS AUTORAIS — 26 Implantação e gastrulação (UC02 P3)", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL Parte D).", ""]
for key, t, sem, ad in A:
    m, mt, (a, at) = T[t]
    tipo = t[:2]
    L.append(f'- {key} — par: §{tipo} — tipo: {tipo} — MODELO {m} — ANTI {a} — modelo: "{mt}" — anti: "{at}" — semelhança: {sem} — adaptação: {ad}')
(R / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n")
print(len(A))
