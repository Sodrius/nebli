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
 ("orgao-retido", "T4", "eixo (substância retida) visível por linha, lacuna no órgão", "mecanismos de RNA viraram substâncias retidas e seus depuradores"),
 ("definicao", "T1", "causa (massa removida varia com P) explica a definição, lacuna na grandeza", "receptor e tropismo viraram concentração e volume depurado"),
 ("inclinacao", "T3b", "dois órgãos comparados pelo mesmo critério (inclinação)", "brotamento e fissão viraram órgão eficiente e órgão menos eficiente"),
 ("volume-distribuicao", "T1c", "condição (volume maior) e consequência (queda mais lenta)", "O2 baixo na ferida virou soluto diluído num volume maior"),
 ("clearances-tipicos", "T4b", "critério concreto por linha (órgão e soluto), lacuna no valor", "fases da cicatrização viraram clearances por órgão"),
 ("estacionario", "T1", "princípio (entrada = saída) explica a relação recíproca, lacuna na consequência", "receptor e tropismo viraram produção e clearance"),
 ("rim-direto", "T1", "condição (urina coletada) explica por que só o rim se mede", "receptor e tropismo viraram urina e massa removida"),
 ("exemplo-livro", "T5", "número situado pela conta da fonte", "75% da cicatriz virou 100 mL/min"),
 ("renais-tipicos", "T4", "critério tubular por linha, lacuna no soluto", "mecanismos de RNA viraram comportamento tubular de cada soluto"),
 ("nao-regulado", "T3", "contraste regulado × não regulado na mesma frente", "ectotrix e endotrix viraram soluto regulado e não regulado"),
 ("adaptacoes", "T4b", "condição e adaptação por linha, lacuna na resposta", "fases da cicatrização viraram adaptações por órgão"),
 ("diabetes-clearance", "T1", "causa (entrada depende de insulina) explica a leitura como clearance", "receptor restrito virou insulina"),
 ("adaptacao-cruzada", "T1c", "causa (H+ retido) e compensação nomeada", "O2 baixo virou H+ retido compensado pelo pulmão"),
 ("secrecao", "T1", "condição (clearance acima da filtração) e conclusão nomeada", "receptor e tropismo viraram clearance maior que a filtração e secreção"),
 ("diabetes-t2", "T1c", "causa (resistência) e compensação nomeada", "O2 baixo virou glicose retida compensada pelo pâncreas"),
 ("k-intestino", "T1c", "causa (rim falho) e o órgão que compensa na lacuna", "O2 baixo virou K+ retido compensado pelo intestino"),
 ("perda-abrupta", "T1", "condição (tempo) explica quando há adaptação", "receptor e tropismo viraram tempo e adaptação"),
]
L = ["# REVISÃO DOS AUTORAIS — 19 Funções de depuração (UC02 P2)", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL Parte D).", ""]
for key, t, sem, ad in A:
    m, mt, (a, at) = T[t]
    tipo = t[:2]
    L.append(f'- {key} — par: §{tipo} — tipo: {tipo} — MODELO {m} — ANTI {a} — modelo: "{mt}" — anti: "{at}" — semelhança: {sem} — adaptação: {ad}')
(R / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n")
print(len(A))
